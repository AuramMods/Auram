# Auram Chronos

## Keep gameplay responsive under load

**Give factory simulation more cores while keeping digging and mob decisions
responsive.** A port can use more total CPU and still succeed. Judge it by
which expensive decisions workers actually complete, how much work still runs
on the server thread and what happens to gameplay when demand exceeds capacity.
Aggregate TPS and CPU efficiency are secondary. This section is the plan.
[1.0.3 behavior](#current-engine) is documented separately below.

### Change the shared execution model first

In 1.0.3 [`Machines.Port.transition`](https://github.com/AuramMods/AuramChronos/blob/v1.0.3/src/main/java/art/arcane/auramchronos/api/Machines.java#L66-L75)
reads, computes and commits on the caller. For production batches,
[`EventOrder`](https://github.com/AuramMods/AuramChronos/blob/v1.0.3/src/main/java/art/arcane/auramchronos/EventOrder.java#L276-L298)
requests the last quiet span one eligible turn before its deadline.
[A missing answer runs inline](https://github.com/AuramMods/AuramChronos/blob/v1.0.3/src/main/java/art/arcane/auramchronos/EventOrder.java#L162-L173).
Adding workers alone leaves the main decision synchronous and can return work
to the server precisely when it is busiest.

1. **Separate decisions from effects in the existing API.** Let a family
   declare the data its decision needs, what invalidates it, when the answer
   is due and whether it may arrive later. Feed workers immutable changes as
   inputs change. Share terrain, recipe and network indexes across consumers.
   Avoid scanning a factory or copying a whole chunk every turn.
2. **Give workers sustained work.** Extend `PredictionLane` to run batches of
   independent decisions across turns. Partition by the state each job needs.
   A chunk is useful for locality. A connected network may cross dimensions.
   Record the last applied input sequence and the eligible time processed per
   dependency. A missing dependency suspends its consumer without holding a
   worker. Unrelated tasks continue. Never wait for all chunks to finish.
3. **Protect interactive work at both ends.** Reserve worker capacity and
   server time for player requests and nearby AI. Limit factory batch length,
   input capture and result application per turn. Propagate urgent demand
   across links. Age queued background work so distant factories progress.
   Bound outstanding work and combine superseded requests only when doing so
   preserves every required effect.
4. **Apply validated results once.** Check object lifetime, input versions,
   topology, eligibility and order. Reject obsolete results before mutation.
   The server applies changes to the live world, resolves competing transfers
   and runs ordered callbacks. A worker never calls arbitrary Forge tickers.

### Decide what a missed deadline means

| Operation | Behavior under pressure |
| --- | --- |
| Player breaks a machine | Settle only the affected state through the earned turn, invalidate that lifetime and produce drops once. A late result cannot change its replacement. Avoid draining the network or waiting for a worker. |
| Nearby mob requests a route | Reserve capacity for search. Follow an existing path only while valid, or use a bounded safe action while replanning where the behavior allows it. Recheck collision, target and terrain before applying a route. |
| Independent factory planning | Keep pending work on workers. Affected consumers see committed output only. A delayed plan cannot spend future deliveries or replay a backlog of effects in one tick. |
| Exact same-turn interaction | Use an exact bounded projection or a previously validated answer. If neither is possible, keep that operation synchronous and account for it. Never silently change transfer timing, redstone order or recipe outcomes. |

The existing inline fallback remains appropriate for cheap exact work.
Converting a heavy operation requires defining its overload behavior. Moving
an expensive search back to the server on every miss defeats isolation.

### First implementation block

Use two consumers of the same execution model in one loaded world.

- **Factory processing and automation.** Start with the shared Thermal
  processor family and AE2 item and fluid automation. Move compatible recipe
  candidate search, capacity planning and transfer selection to workers.
  Preserve the live mod's transaction checks, permissions, energy and RNG.
  Count the searches displaced, including any search repeated during commit.
- **Mob navigation.** Run actual route expansion and candidate scoring over
  shared terrain snapshots for compatible ground mobs. Consume the route
  in gameplay. Terrain preparation alone leaves the search on the server.
  Report custom navigation and live mod callbacks separately.

Exercise both together. Saturate the factory queue, deliberately delay a
worker, cut a network link, break and replace a working machine and obstruct
a nearby mob's path. Record server receipt to block acknowledgement, time from
AI request to a valid movement decision, queue depth and oldest job age,
worker results used, expensive inline retries and server time spent capturing
and applying changes. Compare the same actions with the factory quiet and
busy. Include slow responses and missed decisions so averages cannot hide
stalls. Check progress, item and energy balance, unload and restart.

Move on once both families consume real worker decisions, unrelated actions
continue during the delay, queues remain bounded and the factory recovers
correctly. Show how adding workers changes completed background work under
demand. Investigate a failed interaction or a shared bottleneck directly.
Skip per-block timing contests and worker-count sweeps. A lower average tick
time is not required. Report any synchronous work that can still stall play.

## Current engine

AuramChronos 1.0.3 starts off by default. Run **`/chronos on`** once per
world or **`/chronos off`** to restore normal ticking. The optional
`/chronos workers 4` sets the pool size. Both settings persist.

The current [AuramChronos source](https://github.com/AuramMods/AuramChronos)
owns server block entity dispatch in opt-in games. Start with the
[paired demo](CHRONOS_LAB.md#run-the-engine-demo),
open the [recorded example](chronos-engine-example.html) locally, or
[write a machine](CHRONOS_PORTING.md#author-a-machine). The runtime's
[progress matrix](https://github.com/AuramMods/AuramChronos/blob/main/ENGINE.md)
lists the checks and limits for each family.

`EventOrder` keeps the order of ordinary tickers but visits only ready entries.
An empty subscribed machine has no deadline. A producing machine can represent
an entire run with one anchor and the next boundary. Only chunks with active
clocks need eligibility checks. Reading the machine before its slot and reading
it after the slot can give different answers. Input changes settle the old run
first. Neither a teleport nor the passage of wall time earns simulation turns.

The same API drives ovens, brewing, campfires, hopper chains, daylight signals,
shulker lids, Thermal processing and Farmer's Delight cooking. Buttons, carried
inventory and dropped-item merges use host-selected events. Entangled links
resolve remote inventories. AE2 owns its grid and transactions. Chronos follows
the actual manager and formed quantum connections across dimensions to route
demand and invalidate work when links change.

Workers advance detached batches, order candidates for two villager sensors
and build terrain tables used in pathfinding. Deadlines come first. Inherited
demand, distance and missed opportunities guide admission. A blocked consumer
subscribes to the resource. A stale or late result falls back inline. The host
still performs observable callbacks, energy exchange, movement, path selection
and changes to the world. A reduction in visits is not a measured TPS gain.

Coverage is per operation. It separates engine, hybrid, topology, legacy and
unobserved rows. The [linked factory](CHRONOS_LAB.md#inspect-the-linked-factory)
exercises all 14 metered Thermal processors, an AE2 charger and item and
fluid routes in both directions. Chronos reuses the import filter's key types
and the occupied export slots. AE2 chooses when to act and checks live
permissions, storage, power and transfer results. Registration alone does not
count as a conversion. Other machines and unrecognized subclasses retain
host behavior.

## Earlier design and experiments

The remainder records the original design and pre-engine results. Old phase
gates, Core paths, and idle, range and run dispatch switches do not describe
the current build. Use runtime revision `1a73b90` for those retired probes.

**December 19, 2026: Phase 4 closed partial.** The source scheduler can
skip some idle visits. We have no evidence that enabling it improves
ordinary play. The [Phase 5 autosave trial](CHRONOS_TAILS.md#confirmation)
was inconclusive. We removed the experimental cache. See the
[decisions and reopening conditions](CHRONOS_DECISIONS.md) before starting
another experiment. Earlier next steps are historical.

**Runtime as of December 18, 2026.** [AuramChronos](https://github.com/AuramMods/AuramChronos)
owns the runtime, operation API, mixins, `/chronos` commands, tests and replay
fixtures. Install 1.0.0 with AuramCore 1.0.426 or newer. Earlier Core releases
already contain Chronos hooks. Keep the smoke jar out of player instances.
Chronos remains off by default. [Run the lab and inspect the real trace](CHRONOS_LAB.md) or
review the [first-pass checklist](CHRONOS_FIRST_PASS.md). The examples here
describe the intended model, not a configuration loader. Pack build 2057
shipped the first pass in Core 1.0.421. Pack build 2077 includes the
[ground navigation experiment](CHRONOS_GROUND.md) and POI index in Core
1.0.424. The lab measured earlier, separately built jars, not that release.
The [Phase 3 measurements](CHRONOS_BURSTS.md) compare the cost of real
villager searches with and without workers. [Inspect a slow tick](chronos-burst-example.html)
offline or [repeat the trials](CHRONOS_LAB.md#same-tick-demand).
The [villager job search experiment](CHRONOS_LAB.md#villager-points-of-interest)
skips known-empty columns on the server thread. It requires explicit opt-in.
The [Phase 4 workshop](CHRONOS_WORKSHOP.md) measures hopper and brewing
stand work separately from whole tickers. The [explorer preview trial](CHRONOS_WORKSHOP.md#explorer-map-previews)
compares a shared-row calculation with one, two and four workers. The
[held map survey](CHRONOS_WORKSHOP.md#held-map-survey) tests a different
operation while a player carries a map. It requires a source build newer
than the 1.0.0 release. All of these experiments require explicit opt-in.

## What runs today?

This section describes the December 19 build. See the
[current engine](#current-engine) for the shipped behavior.

**The pack and the lab are different.** Auram 2133's bundled Chronos 1.0.0
has the worker pool, but it lacks `TickOrder`, the `sleep` and `dispatch`
sites, chunk range grouping and priority before admission. The table describes newer **source**
builds. A local build can still report version 1.0.0. Check the jar hash
and [run the mixed replay](CHRONOS_LAB.md#mixed-scheduler-trial) before
attributing a change in server time to the scheduler.

| Decision | What Chronos does in the opt-in source build | What stays on the server thread |
|---|---|---|
| Can this ticker sleep? | `TickOrder` jumps over quiet runs of empty lit campfires and settled uncolored shulker boxes. A write or lid event wakes the affected slot. | Minecraft visits awake tickers in their original order. A hopper can still insert into a sleeping box. |
| Can it wake on time? | The same iterator skips [daylight detectors between updates](CHRONOS_WORKSHOP.md#clocked-wakeups). It checks live game time again after intervening work. | On every multiple of 20 the original ticker reads the sky and updates redstone. A changed block loses its ticket immediately. |
| Does this chunk tick now? | After Minecraft and Sable deny a turn, [range grouping](CHRONOS_WORKSHOP.md#sharing-a-chunk-decision) skips repeated checks for consecutive vanilla hoppers, furnaces and smokers in the same chunk. The [membership cache](CHRONOS_WORKSHOP.md#remembering-group-membership) can skip the walk over those bindings. Without sleep it [returns to normal iteration](CHRONOS_WORKSHOP.md#when-to-stop-grouping) after a pass with no eligible denials. | The server always checks the first entry again. It never caches a denial across ticks or callbacks. An active chunk still gets every turn. |
| When does a job need preparation? | `DeadlineQueue` groups villager item scans and experimental route searches by their next use tick. Only the next bucket needs preparation. | A notice schedules a calculation, not a mob tick. The server still runs the original decision on time. |
| Which work goes first? | `PredictionLane` gives [live predictions priority over comparisons](CHRONOS_WORKSHOP.md#live-work-versus-forecasts) before copying. At equal deadline, chunk turn and inherited priority, nearby requests win unless a live chunk has [lost at least three turns](CHRONOS_WORKSHOP.md#repeated-budget-losses). A live request due now can [reclaim a finished forecast's slot](CHRONOS_WORKSHOP.md#when-comparisons-fill-the-pool). | Due gameplay never waits behind a nearby player's work. Distant farms keep their normal turns. |
| What can run in parallel? | Workers can sort copied item positions or prepare map data. | The server validates the result at the original call or runs the synchronous calculation immediately. No worker ticks a live machine or mob. |

These mechanisms are separate. **A sleeping machine needs no worker.** A
busy machine does not become parallel just because it has a sleep rule.
There is no general fast-forward or independent chunk clock. A daylight
detector does nothing between deadlines. A furnace, by contrast, can change
visible counters on every eligible call. Its [interval calculation](#a-furnace-at-170-of-200)
does not license skipping those calls.

**What would count as the next step?** Take a working furnace at 170/200.
With enough fuel and no changes, the target is to skip 29 turns and run
the real completion on turn 30. Open a menu before turn 12 and it must
already show 181. If a hopper changes the input there, the old prediction
ends there. This is a [proposed test](#a-furnace-at-170-of-200), not live
behavior. The current forecast can calculate the answer, but the server
still visits the furnace and runs recipe and mod hooks on each turn.
If any reader or callback can bypass the interruption rules, that case
must stay native. Moving the arithmetic to a worker would not fix that.

The [combined replay](CHRONOS_WORKSHOP.md#scheduling-and-worker-overlap)
checks sleep and worker answers in the same server ticks. Grouping jobs
now preserves turns across chunks. Cancelling queued work frees capacity
before a busy worker returns. The [one-slot replay](CHRONOS_LAB.md#one-slot-replay)
shows which chunk won, how far each request was from a player and whether
the server used the answer. This changes who gets optional work, not how
often Minecraft ticks each chunk. In new source builds, adding workers
no longer lets [a navigation cache](CHRONOS_WORKSHOP.md#one-table-and-one-slot)
reserve the only slot unless you explicitly enable the table experiment.
When comparisons are enabled, a live request can reclaim a slot from a
finished [route comparison](CHRONOS_WORKSHOP.md#sharing-slots-with-villager-routes)
as well as a cooking comparison. Neither rule changes when a villager moves.

In the [mixed village run](CHRONOS_WORKSHOP.md#mixed-village-tick-costs),
the server spent about three times as much CPU searching for routes to
overhead barrels as it spent ticking **all** block entities. The searches
did not explain the worst stalls. The [stage report](CHRONOS_LAB.md#where-a-slow-tick-went)
shows both costs on the same tick, alongside elapsed time and GC.
The [retry probe](CHRONOS_WORKSHOP.md#advance-notice-for-villager-searches)
predicted 747 of 913 requests in the two indexed windows with fixed gates.
That measures advance notice only. The server still computed every route.
In the [whole-route comparison](CHRONOS_WORKSHOP.md#whole-route-comparison),
workers matched 1,584 native paths and the server rejected nine answers
after terrain changes. No predicted path controlled a villager. In the
[mixed terrain replay](CHRONOS_WORKSHOP.md#mixed-terrain-within-a-search),
every search matching a retry notice encountered both clear floor and
irregular terrain. A flat-only solver would miss them all.

### What the replays proved

The [sleep comparison](CHRONOS_WORKSHOP.md#what-does-sleep-alone-save)
holds machine reads and dispatch fixed. It separates the time saved by
skipping visits from the time saved by making each visit cheaper. Use
[per-family controls](CHRONOS_LAB.md#isolate-sleep-by-family) to reproduce it.

A hopper can reuse its pickup shape and
a brewing stand can reuse bottle flags. Both still receive their normal calls.
The [idle body experiment](CHRONOS_WORKSHOP.md#idle-body-replay) checks
campfires and fully fueled stands at each visit. It avoided 9,808 native
bodies in 13,440 fixture visits, but removed zero visits. It requires a
source build and separate opt-in. No worker runs these machines.
The furnace forecast can calculate a quiet interval, but live cooking advances
one eligible call at a time. The [standalone workshop](CHRONOS_WORKSHOP.md#standalone-workshop-switchbacks)
did not show a repeatable server CPU win. The smoke-only [campfire replay](CHRONOS_WORKSHOP.md#bound-campfire-replay)
predicted 876 quiet calls and caught four early wakes, including writes
that undid each other within one tick. It still checked every visit.

The newer [bound dispatch experiment](CHRONOS_WORKSHOP.md#bound-dispatch-replay)
skipped 7,570 of 13,440 bound calls in a separate replay. Minecraft still
visited all 13,440 wrappers. A slot write wakes a lit campfire immediately.
A brewing stand still needs a live check. Neither machine runs on a worker.

The opt-in [sleep replay](CHRONOS_WORKSHOP.md#sleep-and-wake-replay) removed
868 of 3,360 actual campfire list visits. A write from an earlier ticker
woke the fire in time for its normal turn. A later write did not rewind the
loop. The [storage replay](CHRONOS_WORKSHOP.md#storage-rack-replay) uses
the same scheduler for settled, uncolored vanilla shulker boxes. It removed
3,816 of 4,032 visits while hoppers made all 64 transfers on time. After
[isolating ticker removals](CHRONOS_WORKSHOP.md#removing-a-ticker), it
skipped 3,904 with the same transfers. Both bindings require a source
build and explicit switches.

The [mixed workshop](CHRONOS_WORKSHOP.md#mixed-scheduler-trial) ran both
sleep rules alongside active automation. It skipped 6,576 of 7,040 campfire
and box visits while matching every recorded station state. In [three dense
runs](CHRONOS_WORKSHOP.md#dense-results), the combined settings saved a
median .236 ms/tick of server CPU against .102 ms/tick of control drift.
At [144 stations](CHRONOS_WORKSHOP.md#small-workshop-control), the difference
was inside the noise. No worker ran. The [factory profiles](CHRONOS_WORKSHOP.md#how-much-of-a-factory-tick-can-this-reach)
put that workload in context.

**What would make the scheduler pay?** Measure server time removed, not
jobs dispatched. Skipping 242,688 box visits in each rack trial did not
reliably reduce server CPU. [Whole path searches](CHRONOS_WORKSHOP.md#whole-path-searches)
cost 18 to 43 ms on a scripted gate closure, but ordinary villager AI did
not give the same warning. No worker replaces those searches. Across 384
[working unloading lines](CHRONOS_WORKSHOP.md#double-chest-unloading),
all failed pulls together took less than 0.09 ms/tick after Forge resolved
the handler. Removing that scan alone would not justify a wake index.
Start with the largest costs on actual slow ticks before adding a binding.

The goal is to keep player interactions responsive as more bases stay loaded.
Independent calculations for distant bases can use different cores. A base with thousands of idle
machines should need little work in the first place. A hopper must still see
the same item, on the same tick, whether its owner is standing beside it or
exploring another dimension.

**Use chunks to find and prioritize work. Use dependencies to decide what can
run independently. Keep the server thread in charge of observable changes.**

Start with the [registration API](#one-api-for-a-family-of-operations),
[tick accounting](#time-visibility-and-interruption), [bridge model](#bridges-and-shared-resources)
or [worker protocol](#scheduling-and-failure). For a new machine, use the
[porting checklist](#how-to-port-another-family-later).

## What can run in parallel?

Imagine a villager looking for a dropped carrot, a furnace cooking iron and a
hopper pulling from that furnace. A worker can sort copied positions while
another calculates a furnace's next boundary. Neither can pick up the carrot,
consume coal or answer the hopper. The server uses a result only at the point
where the original code needed it. If a result is missing, it does the original
work immediately. There is no end-of-tick wait for the slowest chunk.

| Design | What happens when the hopper crosses a chunk border? | Decision |
|---|---|---|
| Run live tickers under chunk locks | Each side can call back into the other. Locks must also cover shared inventories, event listeners, random streams and remote proxies. | Reject. A thread blocked on another chunk also occupies a worker. |
| Give a connected region its own simulation clock and owner | The hopper and furnace need one owner or a transfer protocol. Every untracked cross-region call violates ownership. | Possible later, with a separate compatibility design. |
| Keep native order and parallelize pure calculations | The hopper runs normally. Its access makes any elapsed furnace progress visible and invalidates work that depended on the old inventory. | First pass. Costs include copying, validation and missed predictions. |

This last choice does not make a slow, arbitrary mod callback nonblocking.
It reduces the amount of work that must happen inside such callbacks. A
36-core machine helps only when there is enough independent work to finish
before the server needs it. Measure that fraction before increasing the pool.

## One API for a family of operations

A contributor describes **one operation in one state**, not an entire Java
class as safe. A furnace may be safe to skip while empty, safe to advance
between two events and unsafe to optimize while refueling. A bridge can
describe dependencies without replacing any of its own ticks.

These are proposed declarations, not working configuration. The names refer
to reviewed bindings and algorithms in a versioned registry. A port that fits
an existing family only needs a declaration, parameter mappings and tests.

```yaml
api: chronos/v1
id: vanilla/furnace_progress
target: {kind: block_entity, ids: [minecraft:furnace], operation: cook}
binding: vanilla/furnace_fields
behavior: {family: fuelled_recipe, progress_per_step: 1, burn_per_step: 1}
clock: eligible_invocation
reads: [input, fuel, output, burn, progress, duration, recipe, environment]
writes: [burn, progress]
wake_on: [slot_change, recipe_reload, neighbor_change, external_access, extra_tick]
native_at: [fuel_transition, recipe_complete, output_blocked, cooling, lit_change]
```

The binding maps `progress` to the real counter and identifies all ways to
read or change it. The family supplies the arithmetic and required boundaries.
The runtime supplies object lifetime, reload, save and shutdown handling for
every declaration. A port cannot opt out of those rules. Here `writes` covers
only the quiet interval. The native code still owns everything in `native_at`.

For example, if the same binding can read a smoker's fields and resolve its
actual smoking recipe, a port declares only the differences:

```yaml
api: chronos/v1
id: vanilla/smoker_progress
extends: vanilla/furnace_progress
target: {kind: block_entity, ids: [minecraft:smoker], operation: cook}
parameters: {recipe_type: minecraft:smoking}
```

Resolve the parent before matching the target. Reject cycles and unknown
parameters. The smoker inherits the boundary rules, not an assumption that
its tick hooks or duration match the furnace. Test the new binding in place.

```yaml
api: chronos/v1
id: vanilla/villager_item_order
target: {kind: entity, ids: [minecraft:villager], operation: nearest_item_sort}
binding: vanilla/nearest_item_candidates
behavior: {family: stable_distance_order, tie_break: encounter_order}
clock: native_call
reads: [observer_position, ordered_item_positions, candidate_lifetimes]
writes: [local_candidate_order]
wake_on: [sensor_due, candidate_change]
native_at: [world_query, pickup_test, visibility_test, brain_write]
```

The second family returns a permutation of a local list, never a target or a
brain update. A second sensor can reuse the exact sorter with a different
candidate binding. Neither declaration names a queue, a thread or a priority.

### Contract and ownership

| Part | Responsibility |
|---|---|
| `Target` | Exact registry ID, runtime type, operation and enclosing owner. Distinguish a stack in a slot, a dropped item, a scheduled block call, a block entity and a mob. |
| `Traits` | Clock, local fields, directional resource ports, read/write sets, wake events, possible observers, effects, random sources and dependency scope. Include negative reads such as an empty output slot or absent neighbor. |
| `Binding` | Owner-thread code that matches a live state, captures values, installs invalidation and access hooks, validates dependencies and publishes a result. It owns all Minecraft and Forge references. |
| `Behavior` | Reusable pure algorithm over a specific value type. Examples are periodic no-op, bounded countdown, fuelled recipe and stable distance order. It states the fields, boundaries and hooks it requires. |
| `Topology` | Owner-thread resolver for local neighbors, aliases, shared networks, bridges or global services. Returns versioned resource keys, never remote objects. |
| `Runtime` | Chooses a legal execution mode, accounts for elapsed steps, schedules work, retires stale results and records why a site stayed native. Only this layer knows the pool. |

Use typed Java registrations inside AuramChronos first. Treat the examples as
the data shape for a future loader, not a reason to build a scripting language.
Expose the same registration contract to other mods only after two vanilla
bindings use it. A sketch of the calls at the boundary:

```text
register(Target, Traits, Binding<Snapshot, Result>, Behavior<Snapshot, Result>)
registerBridge(Target, BridgeTraits, TopologyResolver)

owner.inspect(subject, operation, slot) -> Native(reason) | Eligible(plan, stamp)
behavior.quietSpan(snapshot, limit) -> NoOp(steps) | Advance(steps, delta) | Boundary
behavior.compute(snapshot) -> Proposal(result) | Unsupported(reason)
owner.tryUse(proposal, slot) -> Accepted | Rejected(reason)
```

Provide separate interfaces for sleep, advancement and worker computation.
A family implements only the operations it supports. A topology-only entry
has no computation interface. A proposal contains no callback that can reach
the server. A custom algorithm needs the same typed inputs, bounds and tests
as a built-in family. A field mapping cannot supply unknown game semantics.

Resolve declarations once per registry generation. Index by target and
operation, then check the instance at use. Reject conflicting bindings,
incompatible value types, missing required hooks, unknown schema versions and
undeclared effects for that operation. Keep unrelated operations running.
Family requirements and runtime rules are a minimum. A variant may add a
boundary or narrow its eligible states, never silently remove a requirement.
Report the matched descriptor, effective traits, mode and specific rejection
reason. No `threadSafe: true` switch and no wildcard enablement.

### How the runtime decides

1. Let the installed game decide whether the call exists. An unregistered,
   unsupported or ambiguous operation runs natively.
2. Skip only a proven no-op with a known wake condition. If an idle test is
   cheaper than maintaining a wake list, keep the test at the original call.
3. For a quiet run with known inputs, calculate the exact elapsed change.
   Keep cheap arithmetic on the server. Run the first boundary natively.
4. For expensive pure work with enough lead time, prepare a candidate on a
   worker. The server may use it even if the enclosing operation never sleeps.
   Without lead time, use the synchronous path.

These are independent capabilities. A new family does not need to implement
time skipping to use the worker pool, or use workers to skip time.

## Time, visibility and interruption

The database analogy works for two different questions. **How far has this
object progressed?** **Are the inputs I read still valid?** One chunk clock
cannot answer both. Two hoppers can write in the same game tick, and the
[Watch of Flowing Time](../minecraft/config/ProjectE/server.toml) can request
extra calls inside that tick. [Does It Tick?](../minecraft/config/does_it_tick-common.toml)
can withhold a living entity's normal call.

| Record | Meaning |
|---|---|
| Native slot | Server session, dimension, monotonic tick sequence, phase and actual call ordinal, including repeated or nested calls. This describes order, it does not reorder the game. |
| `eligibleThrough` | Last logical step authorized for this operation by the installed game. Only count real eligible calls or an exactly derived run of them. |
| `appliedThrough` | Last authorized step represented by the live fields. Never greater than `eligibleThrough`. The gap may contain only proven quiet steps. |
| Read stamp | Subject lifetime, input revisions, relevant resource and topology generations, recipe/config generation and target slot. Equal game times do not imply equal stamps. |

Use a new lifetime on unload/reload, removal/replacement or transfer to a new
owner. A position, entity ID or UUID alone cannot distinguish old work from a
replacement. A chunk can index its pending work and earliest deadline. It
cannot certify everything in it with a single high-water mark. Never infer
elapsed work from wall time, daylight time, an unloaded interval or a player's
absence. A genuinely force-loaded, ticking base keeps progressing.

### A furnace at 170 of 200

Suppose the recipe stays valid, the output fits, burn time exceeds 30 and the
only changes are one unit of burn and one unit of progress per eligible call.
The next 29 calls can be represented by subtracting 29 from burn and adding
29 to progress. Call 30 is the smelt, so execute it normally. A prediction
made at call zero does **not** put an ingot in the output or charge fuel.

For each segment take the smaller of elapsed authorized steps, the segment
cap and the number of steps **strictly before** the first boundary. Stop
before fuel expiry or refuel, input or recipe changes, a full output, cooling,
state transitions, container remainders, callbacks, random draws or any other
observable effect. Reinspect after a native boundary. An empty input stops
cooking but does not necessarily stop burning. Never multiply the number of
input items by one fixed recipe time and call that the final state.

If a menu reads before call 12 it sees progress 181. After call 12 it sees
182. An access hook first brings the fields up to the correct point under
the **old** inputs. The original read or write
then runs, and any write invalidates affected predictions. This applies to
menu data, automation, simulated transfers, cached capability handles,
comparators, direct setters, packets, serialization and other tick callers.
Do not use a chunk scan on player arrival to repair stale state.

If a reader can bypass the hook, keep fields current at each native call or
keep the operation native. Missing a write and noticing a different value
later cannot reconstruct the time of the write. In particular, comparing
item ID, count and NBT can [miss in-place capability changes](SERVER_PERFORMANCE_2026-11-28.md#toms-simple-storage).
Preserve shared RNG consumption, listener order, cancellation and reentrant
calls. A callback that might have effects belongs on the original path.

### A future energy port

A machine holds 100 of 100 FE and uses 10 FE per eligible step. A cable offers
40 FE just before step 4. The machine has used 30, so it accepts 30. Just
after step 4 it would accept 40 instead. A stale full buffer would reject
both. Waiting only for the buffer to empty breaks the cable on step 4.

The `buffered_consumer` family can spend only energy already in the machine.
It stops before the next externally visible boundary, including any offer,
query or extraction. A simulated offer gets the same answer as a real one
but transfers nothing. Only the native transfer can supply more energy.
If the machine stalls, do not retroactively spend the next delivery on ticks
when it had no power. This example is a test model, not an RF or FE port.

## Bridges and shared resources

Chunks are spatial bins, not isolation boundaries. A pipe can cross an edge,
a capability can point to another dimension and several blocks can expose
the same inventory. Model a resource once and point every access path at it.

| Relationship | What a future binding declares |
|---|---|
| Local port | Side, resource kind, read/write direction, owner key and invalidation source. Include adjacent chunks if the operation reads them. |
| Remote alias | Two handles resolve to the same canonical resource and revision. [Entangled](../minecraft/config/entangled-common.toml) is the pack example. |
| Shared network | Many endpoints depend on one versioned service, such as a storage grid. Track membership once, not every pair of devices. |
| Bridge | A live link joins endpoint groups, possibly across dimensions. A link has its own lifetime. It need not make two inventories identical. |
| Global or unknown service | Name the shared dependency if possible. Otherwise keep work that can touch it native. |

For example, a later port of the [AE2 Quantum Network Bridge](progression/appliedenergistics2.md)
could register the following topology contract. The first pass tests this
shape with fake endpoints only.

```yaml
api: chronos/v1
id: future/ae2_quantum_bridge
target: {kind: multiblock, ids: [ae2:quantum_link], operation: topology}
binding: ae2/formed_quantum_cluster
behavior: {family: bridge, relation: shared_network, service: ae2/grid}
endpoints: [local_grid_node, paired_grid_node]
scope: cross_dimension
wake_on: [formation, pairing, power_change, grid_change, unload, removal]
```

AE2 owns the connection. Its binding would observe the actual formed, active
connection and both loaded endpoints, not guess from two matching items.
If AE2 already exposes one grid, use that grid's identity. Never tick the grid
once per ring or create a second channel, energy or transfer simulation.
An unloaded endpoint does not give Chronos permission to load a chunk.

1. Resolve endpoints on the server. Key a location by server session,
   dimension, address and lifetime. Key a network by provider, stable service
   identity and generation. Record the port direction separately.
2. Before a topology change, settle affected elapsed state under the old
   connection. Invalidate both ends and affected services. Publish the new
   membership with a fresh generation even if the same endpoints reconnect.
3. Follow dependencies transitively. A player near one end can raise the
   priority of work at the other. Direction matters for transfers. Treat
   possible read/write conflicts as undirected when grouping owners.
4. Collapse cycles into one dependency group, never a chain of waiting
   threads. Keep live interactions serialized. If discovery is incomplete or
   exceeds its budget, discard affected speculation and run natively until
   the graph is known. A partial graph is not proof of independence.

The graph is useful before it can establish safe region ownership. It tells us
which calculations depend on the same resources, what to invalidate and how
much of a base one bridge connects. Independent pure reads can still run in
parallel. A connected component is not a lock on every block it contains.

## Scheduling and failure

Each running server owns its registry generation, chunk index, resource
revisions, ready queue and worker budget. Keep this state out of world saves.

1. **Capture.** At an earlier safe point, reserve capacity and copy only the
   values needed for a likely operation. No extra world queries with side
   effects. Stamp every dependency, including missing entries and range
   membership, or require an exact check of the current input at use.
2. **Compute.** Workers see immutable values and private scratch space. No
   live levels, entities, stacks, capabilities, event buses, shared RNG,
   chunk loads or calls back to the owner. Publish a value or a failure.
3. **Use once.** At the original operation, the owner checks the slot,
   lifetime, revisions and complete input contract. Consume at most one
   matching proposal. Apply the accepted value in native order. Retire the
   slot even when the original path wins. Later completions cannot write.
4. **Miss.** Late, stale, unsupported, failed and rejected work falls back
   before effects. Never join a future or rerun a partially applied tick.
   After a live mutation fails, report the original failure with context and
   disable the faulty optimization. Do not retry its effects.

Schedule ready jobs by deadline, player proximity, dependency priority and
age. Give distant work a share of capacity. A job missing an input yields a
dependency record, not a parked thread. Expire it at the native deadline.
Only optional computation can lose priority. A distant player, machine or
force-loaded farm never loses required ticks to keep a nearby base smooth.

Bound worker count, queued and running jobs, retained bytes including results,
copy time, job size and outstanding work per owner. Coalesce duplicates.
Batch small independent inputs, but validate each result separately. Under
pressure drop speculation first. Limit how much quiet state may accumulate
across the server as well as per object. Settle early if a save, teleport or
mass wake could otherwise produce a catch-up spike. No unbounded replay loop.

Before save, unload, replacement, reload or disabling a mode, stop admission
for affected owners, settle authorized work while old inputs are valid and
retire their proposals. Serialize normal current fields. On restart build a
fresh index from live state. Shut down without waiting for game-thread work
from workers. No persistent debt, worker output or save-format migration.

## How to port another family later

The deliverable for a human or AI contributor is one reviewed registration
and the evidence that it behaves like the installed code. Do not edit the
scheduler for a new machine ID.

1. Trace the real call and its mixins, callers, observers and shared services.
   Identify quiet states and the first action that must stay native.
2. Choose an existing behavior and binding. Map fields, ports, clocks,
   topology and parameters. When only the wiring differs, add a binding.
   Introduce a new pure behavior only for genuinely different rules.
3. Supply native-versus-proposed traces for interruption at every boundary,
   resource conservation, removal, save/reload and changed dependencies.
   Test an unsupported state and demonstrate the native fallback.
4. Run in shadow, then opt in by operation on a copied save. Record benefit,
   rejection reasons, supported versions and the disable switch. A changed
   mod or hook needs new evidence before its affected operations return.

After the vanilla pass, prioritize families by measured server time and
reuse. Add a local buffered machine before a remote alias, then one real
network service and its bridges. Integrate with the mod's own wake and tick
manager where it has one. Consider parallel **live** region owners only in a
later proposal that proves ownership, cross-owner transfers, migration,
global event ordering and save consistency. That decision is independent of
shipping useful worker calculations.
