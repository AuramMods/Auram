# Chronos first pass: vanilla through parallel workers

Build 2057 shipped this first experiment off by default in Core 1.0.421.
The [second pass](CHRONOS_GROUND.md) measures a separate ground-navigation operation.

**Implementation checklist.** The opt-in vanilla experiment now reaches parallel
worker consumption. See [tested coverage, commands and limitations](CHRONOS_LAB.md)
and the [offline inspector example](chronos-example.html). A checklist item is
not proof of coverage. Read the [simulation contract](CHRONOS.md)
first. Build the runtime and its tests in AuramCore. Use this pack for copied
saves, interference tests, benchmarks and the eventual rollout. This is a
[phase 2 performance proposal](../performance/README.md#scope). The stages
below describe Chronos only.

Finish with at least two workers computing independent vanilla jobs at the
same time and the server using verified results at real call sites. Show this
in the installed pack, not just in an isolated benchmark. Publish a coverage
report for items, blocks, block entities and entities. A working prototype and
a recommendation to enable it by default are separate decisions.

| Stage | Reviewable changes | Evidence to bring back |
|---|---|---|
| [0. Reference](#stage-0-establish-the-reference) | 01–02 | Native traces, operation costs, shared contract and replay runner |
| [1. Sleep](#stage-1-skip-work-that-cannot-matter) | 03 | Identical wake timing and measured work avoided |
| [2. Advance](#stage-2-advance-elapsed-quiet-steps-exactly) | 04–05 | Exact furnace deltas and interruption coverage |
| [3. Workers](#stage-3-run-independent-calculations-in-parallel) | 06–08 | Overlapping calculations, live accepted results and rollback test |

## Scope

Target [Minecraft 1.20.1 and Forge 47.4.10](../mmc-pack.json). Vanilla-only
means exact vanilla subjects, inputs and operations on an allowlist, with the
pack's actual code and rules still in effect. It does not mean running a
vanilla-only server for acceptance. Use a minimal Forge instance to isolate
failures, then repeat the test in Auram. Do not disable interfering mods to
make a result pass.

| Subject | First experiment | Leave on the server |
|---|---|---|
| Vanilla item stacks and dropped items | Use ordinary dropped carrots in a villager's `NearestItemSensor` candidate list. Copy identity and position values for ordering only. | Stack and capability access, `inventoryTick`, item motion, pickup, merge, despawn and all item mutations. |
| Vanilla blocks | Trace scheduled and random calls with paired redstone and crop fixtures. Use the daylight detector's periodic block-entity callback as the first no-op test. | Block selection, scheduled queues, RNG, neighbor updates, redstone output and every nonempty detector call. Do not add tickers to inert blocks. |
| Vanilla block entities | Model a regular furnace with iron ore, coal and an empty output. Exercise the same contract on a smoker or blast furnace with its own recipe and duration. | Fuel and recipe transitions, events, inventory changes, cooling, lit state and any unverified call. |
| Vanilla mobs | Try stable distance ordering for one villager sensor, then `NearestLivingEntitySensor` with vanilla candidates. | Eligibility, world queries, sensor cadence, visibility, brain writes, movement, combat, passengers and player logic. |

Run mixed lists, modded stacks, recipes, subclasses, unknown capability
providers and changed callbacks as negative cases. Keep the affected operation
native if it falls outside the declared contract. No third-party simulation
registrations, AE2 integration, energy networks, new chunk tickets, offline
progress, changes to simulation distance or parallel calls to live tickers.
Bridge fixtures use synthetic handles, not real AE2 nodes.

### Pack constraints to reproduce

- `VaporFurnaceMixin` in AuramCore, `FurnaceEvents` in AuramAdapt and Botania's
  bellows are examples of code that can affect furnace behavior or counters.
  Trace the transformed call path. An ID or a list of installed jars cannot
  prove a particular call is safe or unsafe.
- ProjectE's `TimeWatch.speedUpBlockEntities` and Adapt's `ModTimePort.runOnce`
  can invoke a block entity ticker directly. Test an ordinary call plus the
  [configured 18 bonus calls](../minecraft/config/ProjectE/server.toml), in
  their real order. Do not optimize those mods in this pass.
- Respect [Does It Tick?](../minecraft/config/does_it_tick-common.toml) and
  its raid and entity exceptions. Count eligibility after existing decisions.
  A skipped call earns no work. A direct extra call must see current state.
- AuramCore 1.0.418 ships `art.arcane.auram.compute.ServerSnapshotWorker`.
  Its `offerV1` path has one worker, a 16-job limit and a 2 MiB byte budget.
  Inspect its users and lifecycle before extending it. Preserve their limits,
  behavior and capacity. Account for [parallel worldgen](../minecraft/config/auram-common.toml)
  and other pools when sizing the server budget.

## Delivery order

Each numbered change can be reviewed separately. Start with observation and
the reference tests. Once the registration contract works, build the furnace
and sensor experiments independently. A blocked furnace hook must not block
the worker experiment or justify weakening the hook requirement.

### Stage 0. Establish the reference

**01. Capture the native trace and cost.** Instrument the original call sites
behind a disabled-by-default switch. Give each server session, subject
lifetime, operation and invocation a stable trace key. Record phase, ordinal,
input revisions, observed values, ordered effects, duration and reason for
eligibility or rejection. Trace actual reads and writes without extra queries,
random draws or event posts. Use bounded, sampled diagnostics in the pack and
lossless traces in small deterministic fixtures.

Capture `idle`, `base`, `combat` and `spread` first. Include one dense village
with item drops, separated active bases and a force-loaded farm with no player
nearby. Record versions, configs, seed, routes, entity counts and completed
work. Compare uninstrumented and tracing-only runs. Identify where the server
spends time, the length of quiet runs and the interval between a safe snapshot
and the consumer. Do not pick a pool size from core count alone.

**Exit:** replay a copied save and locate the first difference between two
traces by subject and native slot. Show normal, withheld, repeated and nested
calls. Separate irrelevant run-to-run differences from gameplay differences.
Produce a ranked list of operations with cost, frequency, observers and lead
time. This is the first review point, before changing any behavior.

**02. Build the registry and differential runner.** Implement the
[typed contract](CHRONOS.md#contract-and-ownership) as internal Java types.
Keep value types and pure algorithms free of Minecraft references. Put live
field access and mixins in owner bindings. Give the scheduler no block IDs or
mod-specific branches. Support `off`, `observe`, `shadow` and `apply` per
operation, with a global off switch. In shadow, compare predictions with one
native execution. Never run a second live tick to obtain a control result.

Register the detector, furnace and sensor examples. Test a second family
member without editing the scheduler. Add a fake bridge provider with two
dimensions, a remote alias, a shared service, a three-node cycle and a missing
endpoint. Change a link while a proposal is in flight. Destroy and recreate
the same address. Verify stale rejection, bounded traversal, priority
propagation and zero chunk loads or duplicate transfers.

**Exit:** every fixture reports its binding, effective requirements, decision
and reason. Unknown or conflicting entries affect only their own operations.
The runner catches a deliberately wrong boundary and a wrong tie order.

### Stage 1. Skip work that cannot matter

**03. Implement exact sleep and wake.** Keep the native call order. Begin
with a cheap guard at the original callback. Test the daylight detector's
game-time cadence, including extra calls when the time is divisible by 20.
Do not replace that test with a count of invocations. The detector is a
correctness control, not a promised speedup. Then test an unlit, empty
furnace with no residual progress or active external behavior.

Compare a guard against event-driven wakeup. Remove an operation from active
work only if every wake source is covered and the original slot can be
preserved. Index deadlines by chunk, coalesce repeated wakes and invalidate
on replacement. Retain the native path when the existing guard wins.

**Exit:** demonstrate identical output, event and RNG traces on idle, wake,
remove, reload and border cases. Show how many expensive calls disappeared
and what bookkeeping cost. A detector that costs more to schedule stays
native. Do not count an observed no-op as a saved call.

### Stage 2. Advance elapsed quiet steps exactly

**04. Build the bounded furnace model.** Start with an owner-thread pure
function over copied burn, progress, duration and a verified recipe/output
state. Return the number of quiet steps consumed, a counter delta and the
first stop reason. Derive duration from the actual recipe. For a steady
one-unit burn and cook rate, use these limits only while all preconditions
hold:

```text
quiet = max(0, min(elapsedEligible, segmentCap, burn - 1, duration - progress - 1))
nextBurn = burn - quiet
nextProgress = progress + quiet
```

Zero quiet steps does not mean that the next call is free. Hand an eligible
boundary to the original code exactly once. Compare the model with individual
native calls for every interruption point, including expiry and completion on
the same call. Run randomized traces with recorded seeds. Check recipe uses,
XP, fuel remainders, dirty notifications, packets and canceled events as well
as the three slots and counters.

**05. Connect access and lifecycle hooks.** First keep fields current on
every call. Only then test deferring counter writes between observations.
Settle prior eligible steps before external reads, writes, direct calls,
serialization, removal, unload, recipe reload and opt-out. Keep the old
inputs until settlement finishes. Test a cached handler and an in-place
mutation that does not call the expected setter. If hooks cannot cover a
state, forbid deferred writes there from the start. Continue testing an
eager counter update or retain native execution.

**Exit:** show a run of 100 eligible quiet calls represented by one exact
delta in the reference fixture. In the pack, report separately which states
can skip, advance lazily, advance eagerly or only run natively. Require zero
differences at every observation. A synthetic success alone does not qualify
a live furnace. Bound the total pending work and test a simultaneous wake of
all machines without replaying the missed ticks one by one.

### Stage 3. Run independent calculations in parallel

**06. Add a bounded worker lane.** Reuse the existing snapshot worker's
lifecycle and accounting where possible. If its single-worker ordering is
part of another caller's contract, keep that lane intact. Give Chronos a
separate bounded lane under the same server budget. Do not widen unrelated
queues. Expose a worker count with `0` for synchronous operation and limits
for jobs, bytes, snapshot time per tick and batch size. Reserve before copying.
Release capacity on every path, including cancellation and unused results,
only when the memory is no longer owned by a job.

Use a ready queue ordered by native deadline, inherited player priority,
distance and age. Give each active area a fair share. Schedule at most one
prediction per operation and slot. A missing dependency parks the record,
not a worker. A missed deadline retires the record. The owner never waits
and the worker never asks for synchronous world access. Count duplicate,
late, stale, failed and over-budget jobs separately.

**Exit:** force two independent jobs to overlap in a test executor. Reverse
completion order, withhold a result, throw in a kernel, fill the queue,
exhaust the byte budget and stop the server with work in flight. Prove
bounded memory, no blocked server tick, no abandoned reservations and one
authoritative result per slot. Repeat on integrated-server world switches.

Use the stage 2 furnace model as a second workload. In shadow, batch eligible
furnaces from separate chunks and predict each quiet span from copied inputs.
Open a menu, insert fuel or remove one furnace mid-job. Only the affected
predictions should expire. Compare the cost with inline arithmetic. Keep
the inline path if batching costs more, even when the worker answers match.

**07. Use a real vanilla result.** Start with the distance sort inside
`NearestItemSensor` on a vanilla villager. Use `NearestLivingEntitySensor`
to check reuse. Both vanilla paths obtain a list, sort it by distance and
then use the ordered list. Confirm that the installed transformations still
leave a pure sort to replace. Keep both world queries and all downstream
predicates on the server.

1. At a verified earlier owner phase, take copied positions and lifetime keys
   for likely candidates from an existing observation or a maintained index.
   Predict the due sensor call without changing its timer. Do not run the
   sensor early, issue a second live query or retain live references.
2. Batch independent lists by area. Workers return permutations of input
   indices ordered by squared distance with original encounter order for
   ties. Use the native numerical comparison. Never use entity ID as the
   tie-breaker.
3. At the original sort, use the actual query's list. Validate the slot,
   observer, candidate membership, lifetimes, order and position inputs.
   Reject a changed list, a late answer or an unsupported candidate. Check
   the permutation before mutating the list. On rejection, run the original
   sort on that list, not the whole sensor again.
4. In shadow compare the full ordered ID sequence and selected memory with
   native results. In apply mode prove that two workers overlap across areas
   and that both results replace real sorts. Trace accepted and discarded
   work separately. Do not issue one task per dropped item or furnace.

**Exit:** compare native sorting, a synchronous cached or optimized sort and
the worker path including capture, validation and fallback costs. Moving mobs
may invalidate most predictions. If the sort is too cheap or lacks lead time,
keep it native and choose the next measured pure operation. A possible next
candidate is a bounded ground-path search on a copied vanilla navigation
region. Require exact costs, tie order, visit limits and coverage of every
read. Unknown terrain, modded behavior or an out-of-bounds read rejects the
proposal. Never move a live path evaluator to a worker. A queue demo alone
does not finish stage 3.

**08. Roll out by operation.** Run `off` against `observe`, then `shadow`,
then one `apply` family at a time on cloned worlds. On a shadow mismatch,
retain the native outcome, stop using that operation and record a replay
with the first differing slot and input values. Compare with synchronous
mode before adding workers. Exercise global and per-family disable during
load. Stop new work, settle quiet state, retire slots and discard late
results. Save, restart with Chronos off and verify normal play. Keep the
feature opt-in until the evidence below supports a default.

## Acceptance record

Keep these examples as initial replay vectors. Values describe isolated test
inputs, not measurements. The furnace vectors assume a valid steady recipe,
an open output and a segment cap of at least 100. A boundary call is **not**
included in `quiet`.

| Burn | Progress | Duration | Eligible | Quiet | Burn after quiet | Progress after quiet | Next action |
|---:|---:|---:|---:|---:|---:|---:|---|
| 180 | 0 | 200 | 100 | 100 | 80 | 100 | No more elapsed steps |
| 80 | 170 | 200 | 30 | 29 | 51 | 199 | Native smelt |
| 5 | 170 | 200 | 30 | 4 | 1 | 174 | Native fuel transition, then reinspect |
| 1 | 199 | 200 | 1 | 0 | 1 | 199 | Native simultaneous boundary |
| 80 | 170 | 200 | 0 | 0 | 80 | 170 | No authorized call |

| Disturbance | Required result |
|---|---|
| Extra call or withheld call, two writes in one tick | Match real order and authorized progress, not world-time subtraction. |
| Hopper before and after completion, output fills, last input consumed | Same transfer replies, items, burn, comparator output and event order. |
| Fake 100 FE buffer consuming 10 per step, 40 offered around step 4 | Accept 30 before or 40 after. Simulation returns the same amount without transfer. |
| Equidistant candidates, moved item, despawn, crossing a chunk, changed dimension | Preserve ties and the exact selected target. Old results cannot attach to replacements. |
| Remote alias, unlink and relink, cycle, unloaded endpoint | Share one resource revision. Reject old topology. Do not force-load or wait. |
| Save, restart, teleport into a dense base, reload or global disable | No lost or duplicated work, future state, new save data or catch-up burst. |

Follow the [campaign scenarios](../performance/README.md#scenario-matrix) and
[perfkit rules](../performance/AGENTS.md). Use identical copied saves, routes,
simulation distances, warm-up and completed workloads. Include travel,
generation contention, dimensions and soak before recommending defaults.
Report run-to-run noise and the capture, command, thread and unit for each
measurement. Use separate CPU and allocation captures.

- Test the campaign's 4-logical-CPU server and the intended 36-core host.
  Start with native, synchronous and one worker. Test two, four and eight
  workers where there is headroom. Increase only while useful work improves.
- Record p50, p95, p99, p99.9 and maximum MSPT, ticks over 50 and 100 ms,
  player interaction latency, owner and all-thread CPU ms/tick, bytes/tick,
  GC pauses, retained heap, queue age, reserved bytes and wake bursts.
- Report completed work per tick and per second, including smelts, sensor
  results and serviced areas. Track capture and validation time, quiet steps,
  accepted results, misses by cause and wasted worker CPU. A [smoother tick
  with lower throughput](SERVER_PERFORMANCE_2026-11-28.md#fixed-batch-foreground-replay-at-view-10-and-simulation-10)
  is not enough.
- Preserve the [dedicated-server targets](../performance/README.md#dedicated-server):
  steady p95 at most 25 ms, no ticks over 100 ms outside new generation and
  lower total CPU per tick at each checkpoint. Report baseline misses honestly.
  Require repeatable tail improvement beyond noise, unchanged gameplay and
  no lost throughput. If a mode fails, leave it off and record why.

The handoff is a per-operation table of tested states, native exceptions,
trace results, measured cost, worker count and recommended mode for each
host. Distinguish cases exercised only in fixtures from live accepted work.
Use that table to choose the first mod family in a separate pass.
