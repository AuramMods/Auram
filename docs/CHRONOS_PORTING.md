# Build a Chronos family

## Author a machine

Use the current [AuramChronos](https://github.com/AuramMods/AuramChronos) source
build. The public package is `art.arcane.auramchronos.api`. `Operations.SCHEMA`
is the registration version. Start with [Press.java](https://github.com/AuramMods/AuramChronos/blob/main/examples/Press.java).
Run it from the runtime root with Java 17 after building:

```sh
jar="build/libs/AuramChronos-$(sed -n 's/^mod_version=//p' gradle.properties).jar"
java -cp "$jar" examples/Press.java
java -cp "$jar" examples/Relay.java
java -cp "$jar" examples/Bus.java
```

`Press` registers two variants, consumes local energy and produces one
item on step ten. It has no Forge dependency or game tick method. To bind
the same pattern to a block, make the live type in `Fields` your exact block
entity class. Subscribe on the Forge event bus, not the mod bus:

```java
@SubscribeEvent
public static void register(RegisterMachines event) {
    var machines = event.machines();
    var key = Machines.block("example:press");
    machines.register(Operations.SCHEMA, key, Machines.Source.AUTHORED, PRESS, new Fields());
    machines.variant(Operations.SCHEMA, Machines.block("example:steel_press"), key,
            Machines.Source.AUTHORED, PRESS, STEEL_TRAITS, new SteelFields());
}
```

Return no server ticker for an authored block. The engine supplies its slot.
If disabled, the same transition runs inline once per authorized visit. For
an existing block, use `ADAPTED` and return `Inputs.adapt(original)` from the
server ticker factory. Keep the original available for handoff. Leave other
wrappers alone. Registry ID, operation, source and exact live class must match.

For identical variants, pass a stable, nonempty list of exact keys to
`machines.variants(SCHEMA, keys, source, family, fields)`. The first key is the
parent. Use a separate group for each live class, as `Editors` does for signs
and hanging signs. Use `variant` for a child with extra constraints.

1. Put the common rule in `Operations.Family<State, Action>`. Use immutable
   inputs, a deterministic function and typed output. Declare the clock,
   directional ports, observation paths, effects, wake conditions and stops in
   `Operations.Traits`. A child uses the same family object and can only add
   constraints. `Fields.hooks()` lists what the integration actually covers.
   Check the server log and Coverage for per-key rejections, including missing
   hooks, cycles, conflicts and schema mismatches.
2. Read live fields on the owner in `Fields.read`. Apply this turn once in
   `commit`. Stop before a visible effect, a callback, a random draw or the
   first unowned resource. A machine with 100 FE at 10 FE per step can authorize
   at most ten steps. Its first commit spends 10. Schedule the boundary nine
   steps ahead. Before step four a simulated offer of 40 fits 30. After step
   four it fits 40. A real delivery closes that interval before changing the
   buffer. Never multiply the new rate back across the old interval.
3. Return `Interval.Rest.UNTIL_INPUT` when blocked, `NEXT_TURN` for the next
   eligible slot, `new Interval.AtTime(gameTime)` for a calendar event or
   `Interval.after(turns, advance)` for a local delta. `advance` covers only
   quiet turns before the boundary. Use `handle.eachTurn` if an interval also
   has an unavoidable recurring effect. For a host-only situation return a
   reason in `Fields.reject` **before** mutating an adapted target.
4. For a detached run, return `new Evolution<>(anchor, Fields::advance,
   Result.class, bytes, live::restore).until(turns)`. Bound the combined input
   and result size. Compute from the immutable anchor through `through`, or
   return a delta for `(from, through]`. Only `restore` may touch live state.
   The runtime batches eligible jobs, validates each member and uses that
   same model inline on a miss. Do not enqueue work from the binding.
5. Call `Inputs.observe(machine)` before reading deferred fields, including
   menus, simulated transactions and direct access. Call `Inputs.change(machine)`
   before mutation. Use `Fields.subscribe` with `Inputs.watch` for stacks,
   fluids, block entities and positions, including an absent neighbor. Use
   `Inputs.Changes` for another event source and `handle.onRelease` for cleanup.
   Wire cached handlers, in-place edits, comparator and packet paths too.
   Save and restore normal fields, never a pending job or an elapsed debt.

Use `new Interval.Earlier(new Interval.Running(turns, advance), gameTime)`
when either an eligible deadline or a calendar change can interrupt a run.
For example, a brew needs 119 eligible turns and the fire below it can add
fuel at game time 120. The calendar alarm wakes the stand even if its chunk
missed turns. Only prior eligible turns count toward the brew. The owner
checks heat again at the actual slot. Either deadline or an input edit removes
both registrations. If both are due, the owner runs once. With no brew in
progress use `AtTime` for the fire alone. At fuel capacity drop the alarm.

Use `new Interval.Ordered(turns, effect)` when only the effect is due between
decisions. For example, a piston pushes now, pushes again next turn and places
the block two turns from now. Return `new Interval.Ordered(2, secondPush)`
after the first push. The effect runs at the original slot, never during a read
or a frozen turn. Invalidate before an interruption. At the deadline the model
decides again. Use `NEXT_TURN` if there is no intervening slot.

`new Interval.AtTime(gameTime, orderedEffect)` preserves a direct public field
or another visible side effect between calendar decisions. A conduit increments
`tickCount` even while inactive. Its service makes one write in the original
eligible slot. It does not advance when the chunk freezes or on observation.
The decision at `gameTime` owns that turn's write, not the service.

For geometry that depends only on known block states in one loaded section,
compare two non-null `Inputs.Section.sample(level, center, radius)` values.
The stamp includes the section lifetime and write count. Never compare two
missing stamps as a hit. Confirm the first scan did not cross a write and
validate any other inputs separately. Conduits reuse only a complete vanilla
frame with source water. Mixed frames and section edges use Forge's live scan.

For counters with no next deadline use `Interval.untilChange(delta -> age += delta)`.
Commit the current turn first. The delta counts only later eligible turns since
the last observation. A stopped jukebox with a disc still installed has this
contract: its saved clock keeps advancing, but no sound is due. `Playback`
settles it before a restart, edit, save or handoff. Use `UNTIL_INPUT` instead
when there is no clock to save. Do not defer a publicly read field unless all
read paths can settle it before use.

An occupied hive might still need an ordered sound draw while its exit is
blocked. `handle.eachTurn(effect)` also works with `untilChange`. Subscribe to
the exit position for a fixed obstruction or `Inputs.watchClearDay(world,
handle)` while night or rain prevents release. The world shares sky checks
across waiting objects. A clear sky wakes them before their eligible slots,
not on the next save. An empty hive needs neither the service nor the clock.

For a stable set of known entities, `Inputs.watchPosition(entity, handle)`
wakes the interval on movement, identity or level changes, removal and loss of
tracking. The handle drops its subscriptions when released. `Editors` watches
only the assigned player. `Bells` watches the cached raid listeners only while
they could start resonance. This does not detect a new arrival in a volume.
For arrivals, subscribe **after a live query proves absence**:

```java
Inputs.watch(world, above, handle);
Inputs.watchArea(world, new AABB(above), Container.class, handle);
Inputs.watchArea(world, Hopper.SUCK.bounds().move(pos), ItemEntity.class, handle);
```

`Transfers` uses these three inputs only when the actual pull reached an empty
intake, the space above is plain air and the output cannot move. The bounds
are a conservative wake zone, not a selection rule. On arrival, rerun the real
query at the next eligible slot. Tracking starts and bounding-box changes
notify only intersecting subscriptions of the right type in that level. They
do not tell you when a stationary occupant's inventory or cooldown changes.
Keep live checks or subscribe to those properties while occupied. Release
removes every section entry. A watch spanning more than 16 sections on any
axis invalidates the handle instead of allocating a large index. Inspect
`area.subscriptions`, `area.indexed`, `area.sections`, `area.updates`,
`area.lookups`, `area.tests` and `area.wakes` alongside saved queries.

For dense sections the runtime can index the bounds off-thread. It waits for
16 movement queries against 64–2,048 unchanged subscriptions. A worker receives
only six coordinates per entry and a section origin. It returns candidate bits
for each axis, not a wake decision. The owner checks exact intersections and
types in insertion order. Adding or removing a watch discards the index and
any pending result. A missing answer means a normal scan, never a delayed wake.
`area.maskBounds` counts copied boxes, `area.maskConsumed` counts indexes used
by a real arrival, and `area.maskPruned` counts exact tests avoided. Include
missed and interrupted jobs when judging how often this pays off.

Use `Inputs.PlayerRange(center, radius)` for a strict, spherical activation
range centered on a block. `first(world)` selects a live non-spectator.
`watch(world, handle)` watches for arrivals when empty or the loss of one
qualifying player otherwise. Reevaluate on loss: another player may still
qualify. This proves presence, not a count or a nearest-player identity.
`Spawners` also watches redstone and attachments. A paid activation such as
Botania's life imbuer must run before the power check, even when unpowered.
Never replace it with a cached boolean or a projected mana debit.

`Inputs.watchColumn(world, pos, handle)` invalidates on a block edit at that
X/Z, at any height. `Beacons` uses it after completing a short stable scan.
Keep the 80-tick effect boundary and any in-progress scan. A redirect into
another column or a dynamic color callback is not a stable vertical beam.
`columns.live`, `columns.subscriptions` and `columns.wakes` account for the
index separately from beam height queries.

Use `Inputs.watchChunk(world, chunkKey, handle)` when existing work cannot
finish until a loaded neighbor starts ticking. Subscribe only while blocked,
then ask the host again after a ticket or full-chunk status change. Never
request a chunk to test readiness. `Vibrations` keeps an arrived signal in
the ordinary save data while waiting. `readiness.live`, `readiness.wakes`
and `readiness.subscriptions` count this index, not selector activity.

`Inputs.ObservedList` publishes changes through a retained list reference,
including iterator edits. Wrap before exposing a list, not just when the
machine parks. `Catalysts` also instruments the host's internal cursor list.
Retire subscriptions when the list is replaced. This observes structural
changes and replacements, not mutations inside a list element.

## Connect a resource or a game event

`Networks.alias` maps a proxy to a `GlobalPos`, or null when unbound. It must
not load chunks. `Networks.shared` maps a member to a `Networks.Attachment`
with its actual manager object and optional bridge peer. Neither adds a second
clock to the supply. Detach before losing the old identity, `refresh` after a
change, `watch` affected intervals and send `demand` from the actual use site.
Unknown, cyclic proxy or incomplete routes cannot prove a transfer safe.
Use the real transaction at its ordered slot. See `Entangled`, `Quantum`,
`MachineNetwork` and `Transfers` in the runtime.

Use `Machines.Event` and `Inputs.dispatch` at a host-selected boundary such
as a scheduled button release. Only run the old path when dispatch returns
false. `Machines.Product` and `EntityModels` show how typed candidates and
terrain results integrate with live AI. The host decides whether an entity
ticks and which scheduled or random event was selected. Do not synthesize a
second selection, run a live mob on a worker or consume shared RNG there.

[Relay.java](https://github.com/AuramMods/AuramChronos/blob/main/examples/Relay.java)
shows a typed `Machines.Event.of` with a live input, detached sample and owner
effect. Two identical notifications in a row produce only one edge. A handled
no-op still returns true from `Inputs.dispatch`: doing the old work as well
would publish a second signal. Use a separate key for an independently selected
operation. For example, a command chain checks its predecessor without granting
itself permission to execute a command.

## Bind a buffered processor

Start with the live transition, not the worker. In `Thermal`, the owner checks
the exact machine, redstone mode, output space, recipe, augments and local FE.
It starts the recipe and pays the current turn. Only then can it describe a
quiet interval with the **remaining** work and buffer:

```java
var run = new Buffered(workLeft, costPerTurn, storedFE);
return run.untilBoundary(spent -> {
    cell.debit(spent);
    machine.advance(spent);
});
```

The callback is an owner-side commit. Use internal field updates there, not a
capability call that recursively invalidates its own interval. The detached
calculation sees three integers. For 100 work left, a rate of 10 and 35 FE,
the third future turn is the boundary. Only the first two can be coalesced.
The owner pays the third and handles exhaustion. Do not include promised FE,
spend the last 5 FE as a full turn, or use an old interval after a refill.

Bind the energy cell, slots, tanks and their current mutable stacks in
`subscribe`. Observe before simulation, packet reads and saving. Invalidate
on real changes, including an in-place count edit, a rate change, a recipe
reload or a control change. A rejected recipe need not be retried on every
CoFH pulse. After a change, wait for the next eligible start check (10 turns
per cycle). Configured auto-transfer still needs its own 40-turn opportunity.
Keep charge callbacks, active-state updates, chance rolls, remainders and
completion transfers in native order. Non-metered supplies need a different
model. See `EngineThermalReplay`, `EngineThermalMatrix` and `EngineThermalLine`.

## Cache a multipart service plan

`Networks.shared` says who is connected. It does not run a bus. Follow
[Bus.java](https://github.com/AuramMods/AuramChronos/blob/main/examples/Bus.java)
and `BusPlans` for a device invoked by the host's own service clock:

Register `filter-types` and `export-slots` separately with the same family
and planner. `Machines.variants` requires the same operation name for every
sibling. Check both keys in the resolved catalog: a rejected export can
still move items through AE2, but that does not exercise the planner.

1. Keep one `Networks.PartPlan` per part. At the existing request, confirm
   that the live host still has this part on this side. Construct a
   `Networks.Seat` from host, side, part, node, controller, configuration,
   session, controller generation and config revision. The first six compare
   by reference. Position or grid name alone cannot identify a replacement.
2. Reuse `plans.lookup(seat)` only on a match. On a miss, dispatch the
   registered `Kind.SERVICE` event. Read the live configuration on the owner,
   compile the selection and install it for that seat. Bump the revision on
   edits, the generation on membership changes and the session on handoff.
   Invalidate on removal, upgrade, neighbor or settings changes. Never cache
   the neighbor's offer, an item balance or a capability across requests.
3. For default export order, `Networks.Slots.next(cursor)` returns the next
   configured slot or the limit. It does not wrap. Leave wider-than-64 or
   non-default ordering to the host before changing the cursor. For import,
   cache only the immutable set of allowed key **types**. AE2 still matches
   the actual keys, tags and inverted/fuzzy filters and chooses the provider.
4. Return control to the original transaction. Preserve its simulated and
   committed operations, energy cost, permission check, elapsed units and
   modulation. A missing endpoint is not permission to load a chunk. A
   sleeping node gets no extra Chronos poll. `EngineBusReplay` tests both
   directions, including two parts on one host and a replaced endpoint.

## Choose the next port

Use the mod filter in **Coverage** to find a native or unobserved operation.
Thermal's crafter has its own loop, not the metered processor contract. For a
new AE2 device, follow one actual service call through a disconnect before
adding a plan. For mobs, extend one nearest-item sensor with a known candidate
order. Keep eligibility, visibility and target changes on the owner and test a
moving target, a removed target and a cancelled decision.

## Check a port

Run the [paired lab](CHRONOS_LAB.md#run-the-engine-demo). Add observations
before and after the boundary, extra and withheld calls, failed transfers,
replacement, reload and disable. Compare visible state and the order of effects.
Count visits separately. Test productive and idle variants separately. Search
Coverage by class or base to find compatible siblings. An idle observation is
not evidence for every productive recipe.

Compatibility lives at the affected calls. For example, `ChronosFurnaceUsers`
projects or invalidates direct Foxhound, Malum, Botania and temperature access.
`FurnaceServices` preserves shared recipe and Vapor work. Direct calls like
ProjectE and Adapt acceleration must see current fields before the extra turn.
Does It Tick? can withhold entity work. Sable plots do not use the stationary
machine path. A newly introduced direct field writer still needs a hook.

To repeat the transformed-class audit, add `--jvm=-Dmixin.debug.export=true`
and `--jvm='-Dmixin.debug.export.filter=net.minecraft.world.**'` to the lab
command. Inspect the actual calls with `javap -c -p` on the relevant class
under `.mixin.out/class`. On pack `579c85d4`, `AbstractFurnaceBlockEntity`
called Forge burn time, Adapt fuel and smelt hooks, Psychedelicraft fuel
consumption and AuramAtmos vapor. Preserve the transformed fuel and completion
steps. Quiet spans still need the active vapor service. For `CraftingMenu`
and `ResultSlot`, Polymorph selects recipes, Adapt prepares and reports crafts,
and Imperium checks removal and changes remainder handling. Leave these calls
in the host menu. Exercise both pickup and quick move. A vanilla sticks recipe
proves the ordinary route, not every permission or alternate recipe.

Distinguish a host effect from a rejected operation. `Fields.reject` returns a
short stable reason, not coordinates or stack contents. The capture records
counts by operation and reason before mutation. `Port.transition(live, sink)`
reports the same rejection without a second call to the guard. A planned fuel
or completion callback is a model decision. In the paired lab, `MIXED` rows
require fewer bound visits and original bodies **and** the same nonzero count
of a separately probed effect. That count need not equal the number of bodies:
a denied fuel attempt does not produce a smelt.

## Historical operation examples

The following notes describe the older site experiments, not current authoring
requirements. Idle, range and run dispatch code was removed. For those files
use runtime revision `1a73b90`. The shared family API and real mod integrations
above supersede the original internal-only scope.

Start with a slow tick or a recurring cost in the target workload. How much
of it could disappear if the proposed operation took **zero** time? Count
only the work the server could actually avoid. If the entire saving would
fit inside control drift and the operation does not explain a slow tick,
choose a different target. A high call count is not a reason to port it.

For example, `NearestItemSensor` still asks the world for items and the
villager still decides what it wants. Chronos can supply an order for that
one list. Only the sort belongs in the estimate. If the answer is wrong
or missing, the original sort runs exactly once.

First try skipping quiet visits or sharing the result inline. For remaining
work, measure the gap from the last required input to first use. Separate
work inside the tick from [work between ticks](CHRONOS_WORKSHOP.md#player-distance-during-flight).
Compare a worker with the best reduced inline version, including the cost
of late answers. A faster algorithm is not evidence that dispatch helped.

These early operations used an internal Java API. They did not register
third-party machines.

## Find the working examples

Paths below are relative to `src/main/java/art/arcane/auramchronos/` in AuramChronos.

| File | What to copy |
|---|---|
| `api/Operations.java` | Schema 1 keys, family minimums, typed behaviors, owner bindings, progress and rejection reasons. |
| `api/Quiet.java`, `BlockBindings.java` | One cooking family with different furnace and smoker recipes, slot guards and durations. Detector sleep and hopper countdown use the same registration contract. |
| `MachineReads.java`, `mixin/minecraft/ChronosHopper.java`, `ChronosBottles.java` | Two local read checks at different native call sites. Neither schedules a job or owns a future tick. |
| `IdleTickers.java`, `ChronosCampfireTicker.java`, `ChronosStandTicker.java`, `ChronosShulkerTicker.java` | `Sleep<State>` guards for cooking, cooldown, standby and lid animation. A quiet body alone does not permit skipping the next visit. |
| `MachineDispatch.java`, `TickOrder.java`, `ChronosCampfire.java`, `ChronosShulker.java` | Two audited sources of wake events. Both park in the original list and reuse its cursor, invalidation and timing rules. |
| `api/DistanceOrder.java`, `SensorBinding.java` | A detached input, stable permutation with private storage and validation against the actual comparator. |
| `ForageOrders.java` | Refresh the moving observer one tick before expected use. Reuse an unchanged order before considering a worker. |
| `ExplorerCorners.java`, `ExplorerBands.java`, `ExplorerPreview.java`, `mixin/minecraft/ChronosExplorer.java` | Split one synchronous request into independent pure bands. Poll at the first use of each band. Never copy a biome source. |
| `api/GroundHazards.java`, `GroundBinding.java` | A many-use product. A worker derives one table from an immutable patch. The owner checks each requested answer against the live region. |
| `GroundProducts.java`, `GroundEngine.java`, `mixin/minecraft/ChronosWalk.java` | Demand admission, retirement, per-use checks, cursor effect, native fallback and trace receipts. |
| `PoiColumns.java`, `mixin/minecraft/ChronosAcquirePoi.java`, `ChronosPoiQuery.java`, `ChronosPoiStorage.java` | Owner-only negative index. Prove absence before skipping a read, not after a callback. |
| `Chronos.java`, `mixin/minecraft/ChronosSensors.java` | Owner entry, fallback and one commit. Look at `ChronosFurnace` for reentrant frame handling. |
| `api/PredictionLane.java`, `CookingForecast.java` | Admission, result lifetime, area priority and a shadow-only machine batch. |
| `api/Topology.java` | Owner-side dependency graph. The graph is tested independently; the current vanilla operations need no network. |

For a [single-call idle guard](CHRONOS_LAB.md#idle-body-replay), wrap the
server ticker argument, not the level's ticker list. Check the live type,
block, level, position and state before reading fields. Return `QUIET` only
when the entire transformed body, including other mods' hooks, has no effect.
For example, a stand with no ingredient still needs to refuel or update
bottle flags. An unlit campfire can still have progress to clear. Audit the
installed hooks again after a pack change. If a callback can run, delegate
to the original once. Count native entries separately from guard decisions.
`Sleep` here says nothing about the next call. Recheck even in the same tick.

For [bound dispatch](CHRONOS_LAB.md#bound-dispatch-replay), first audit
the installed wrapper and everything between the wrapper and the guard.
`MachineDispatch` accepts only an installed `IdleTickers.Guard` with matching
site modes, a valid current block and inactive timing observers. Keep the
wrapper in its original slot. The regular lit campfire can reuse an empty
proof because each slot contains the canonical empty stack and every list
write revokes the proof, even a write that restores the old value. A new
session or binding needs a new proof. Exposed mutable progress arrays and
in-place bottle changes cannot use that rule. Unlit fires retain the bound
call and stands recheck live fields. Do not infer these guarantees from a
type registration, a dirty flag or a chunk timestamp.

For [sleep across visits](CHRONOS_LAB.md#sleep-and-wake-replay), also audit
every operation between the level iterator and the wrapper. `TickOrder`
keeps the public list intact. Only the server pass jumps over runs of
sleeping slots. A binding can park only its current wrapper. Its `Wake`
ticket identifies its slot by object identity and holds no world or machine.
Clear the bit on **every** relevant write, rebind and lifecycle transition.
An earlier write makes the original slot eligible now. A later write must
not rewind the cursor.

Use `Chronos.recordPark` after a successful park when tracing. Each
`sleepActivity` entry indexes its `SLEEP` span in the original `spans` array.
Bind it before filtering by tick or chunk. The span carries dimension,
position, lifetime and slot. Never merge two intervals by position alone.
`TickOrder` counts actual cursor jumps, clock visits and how the park ended.
An `INPUT` can mean a lid event or a slot write. `LIFECYCLE` includes rebinds.
`RESET` counts affected parks, not reset operations. `PARKED` means still
armed at export. Check [capture coverage](CHRONOS_LAB.md#sleep-and-wake-replay)
and compare against an independent wrapper probe before claiming saved visits.

Keep parking permission separate from the idle guard. `Chronos.SLEEPERS`
lists the audited sites that the sleep commands can select. `MachineDispatch`
checks the session's `sleepSites()` at admission. Changing that set creates
a new session, so a removed family cannot keep an old ticket. Test a new
rule [with every other guard held fixed](CHRONOS_LAB.md#isolate-sleep-by-family).
Registration alone cannot supply a wake source or make a ticker safe to skip.

The server iterator removes a ticker from the public list immediately.
For the rest of the pass it counts holes so a wake still finds the right
slot. Before the next pass it shifts each affected sleeping ticket once,
even after a batch of removals. `sleep.shifted` counts those moves, not
wakes. A stale ticket cannot clear a new occupant's bit. This rule covers
only the server's forward iterator. Other removals, replacements and
reorders discard the layout. An exposed sublist disables further parking
because edits can bypass `set`. Session changes and timing observers
restore visits. If a mutable field can change silently or a skipped hook
has effects, keep the visit. A future
adapter must prove these rules with real before/after tickers, not just a
pair of identical final saves. No wake grants a worker access to live state.

For a second example, compare the [storage replay](CHRONOS_LAB.md#storage-rack-replay)
with the campfire. `MachineDispatch.Sleeper` exposes the same `TickOrder.Wake`
ticket to dispatch and lifecycle hooks. A campfire stores it on the watched
list. A box stores it on the block entity and calls `inputChanged()` at the
start of its open-count event, before neighbor callbacks. The ticket does
not decide eligibility. The installed guard first checks the exact class,
block and operation. Both animation fields must already equal the endpoint.
Inventory changes do not wake the lid because the ticker never reads the
inventory. If a mod adds inventory work to that ticker, this proof no
longer holds. Leave the site off until the transformed code is audited.
Use [the player menu replay](CHRONOS_LAB.md#open-a-sleeping-box) to test
both directions. The lid must wake on open and close. The hopper across
the chunk boundary must keep feeding the box while the lid sleeps. Count
visits independently of the scheduler and check the old and new animation
fields on each turn. Final inventory counts alone miss a late wake.

The [daylight detector](CHRONOS_LAB.md#clocked-wakeups) has a different
contract. Its first native operation tests game time. With the exact ticker
installed, `Quiet.DAYLIGHT` can prove a quiet call without reading the sky.
`TickOrder.Wake.onClock()` marks that slot for the same clock test on later
passes. Between deadlines the iterator jumps over both kinds of sleepers.
On a deadline it jumps only over event sleepers. It samples again after an
awake ticker because that ticker can change the clock. A state write or
rebind invalidates the ticket even if a second write restores the old value.
`sleep.clockParks` counts admissions, not omitted visits or signal changes.

There is **one** clock rule here, not a per-machine timer service. Do not use
it for a local countdown, a different period or a recipe that changes fields
on every call. A jump in game time never authorizes catching up missed work.

### Range membership

[Range grouping](CHRONOS_LAB.md#share-an-inactive-chunk-decision) has no
ticket. `ChronosTickOrder` reads the result of the transformed range check
in `Level.tickBlockEntities`. Only a denial can advance `TickOrder.Cursor`.
`MachineDispatch.group` returns the same live `LevelChunk` object for
adjacent eligible wrappers or `null` to stop. The next ordinary entry
always gets the original check. Removed entries go through the original
iterator removal. Rebinding changes the next inspection, even within a tick.

With `auramchronos.runs` as well as `auramchronos.range`, apply can
remember **which entries belong together**, never whether a chunk ticks.
After inspecting at least eight consecutive eligible bindings, the owner
puts the same `TickOrder.Run` on each machine. It contains list indices and
an identity token, no world or chunk reference. Reuse needs a fresh denial
at the same start index, the same list generation and the same session.
An append can extend a run. Removal, reordering or replacement in the list
invalidates the generation. Exposing a sublist disables grouping.

When cached grouping runs without sleep, each level starts with the grouping
cursor. If no eligible machine was denied, the next pass uses the ordinary
list iterator. A denied wrapper requests the cursor for the **next** pass
only if it passes the same chunk classifier. This is a hint, not permission to skip.
The native pass finishes all checks, including removals. The cursor must
still observe a fresh denial and validate the exact binding. An unrelated
denial cannot keep a level on the cursor. A `TickOrder.Member` alone does
not establish eligibility. The list retains no classifier or level reference
between passes. Shadow and the uncached scan keep their cursor.

The cache needs a stronger proof than the per-entry scan. Every change to
membership must invalidate the shared token **before** the next inspection.
`ChronosDispatch` wakes the old binding on rebind. `ChronosWake` covers
level and state writes, removal, clearing removal and chunk unload. Two
writes that restore the old value still invalidate the run. A mod that
moves a machine by writing its position directly can bypass these hooks.
Do not enable the cache for that pack. A new family without `TickOrder.Member`
can use the scan but cannot form a cached run.

Before adding a type, inspect the installed wrapper, `isRemoved`, position,
level and state reads for callbacks. Check the exact class and vanilla block.
The range predicate itself must depend only on the chunk during that
uninterrupted run. A per-position exception, an observable side effect in
the check or a plot override after the Chronos hook invalidates that proof.
Leave `auramchronos.range` off on an unaudited pack. No rule here permits
delaying a transfer, sleeping a productive machine or running a ticker on
a worker.

### Villager item scans

The optional `forage` path takes precedence over `items` at the same call.
Only exact vanilla villagers with 256–2,048 exact untagged carrot drops in an
`ArrayList` qualify. The owner keeps weak observer references and at most 96
scans totaling at most 131,072 candidate slots. A previous demand suggests a slot 20 ticks later;
it never authorizes an effect. At the original call, check dimension, owner,
slot, input order, lifetimes, coordinates and stable comparator ties. A moved
observer or changed list invalidates the prediction. Compute an exact order
inline on a miss. Unsupported inputs and failed comparator checks use the
original sort. Shadow applies only the original and disables on divergence.
See [the real-AI replay](CHRONOS_LAB.md#moving-item-sensors).

For overlapping scans, the owner can share one immutable position list. Check
every lifetime in order before refreshing the shared coordinates. A scan can
hold both its original list and one equally sized refresh, so the point bound
is twice the slot bound, plus admitted tickets. The last-group hint is weak.
Never send that mutable group or the observer to the pool. A ticket captures
one list and one origin. Only the live scan can confirm that they still match.
The trace input hash covers order, not coordinates. It is not validation.

`PredictionLane.dispatch()` ranks staged jobs across kernels before batching.
Combine at most four **adjacent** jobs with the same kernel, source, area,
deadline and inherited priority. Never pull later jobs forward to fill a batch.
At equal urgency, two chunks with four and two jobs get turns A1, B1, A2,
B2, A3, A4. The last two can share a batch. This orders dispatch, not
completion. A running batch does not preempt itself for a later arrival.

Each job keeps its own receipt and memory charge. Retiring an unclaimed job
frees its slot and bytes immediately, even behind a running batch member.
If the head of a queued batch retires, the next member supplies its priority.
A worker that already claimed a job keeps its reservation until it returns,
but the owner cannot use the retired result. Batch counts exclude singletons.
Consume only a ready answer at the original use, not a whole batch.

From the AuramChronos root, run the executable example and its conformance checks:

```sh
./gradlew test --tests 'art.arcane.auramchronos.*'
```

Copy `src/test/java/art/arcane/auramchronos/OperationsTest.java` first. Its
`Buffer` implements `Binding<Buffer, Integer, Integer>`. The owner checks that
at least 10 units remain, captures the amount, checks that it has not changed
and writes the result. Only the integer and the subtraction go to the kernel.
The registration in `additiveVariantAndInterruptibleBuffer` has this shape:

```java
var base = new Traits(Clock.ELIGIBLE_CALL,
        Set.of(new Port("FE", Direction.BOTH, Scope.LOCAL)), Set.of("handler"),
        Set.of(Effect.WRITE_COUNTER), Set.of(Wake.INPUT), Set.of(Stop.FUEL));
var family = new Family<>("consume-ten", Integer.class, Integer.class, base, current -> current - 10);
var extra = new Traits(Clock.ELIGIBLE_CALL, Set.of(), Set.of("screen"),
        Set.of(), Set.of(Wake.OBSERVE), Set.of());
var key = new Key(Kind.MACHINE, "fixture:example", "consume");
var operation = catalog.register(1, key, family, extra, buffer, traits -> traits.stops().contains(Stop.FUEL));
```

After three calls the buffer has 70. A simulated offer of 40 accepts 30 without
changing it. The fourth call leaves 60, so a real offer now accepts 40. A result
calculated against 70 is invalid. The machine cannot borrow from a cable, count
wall time or assume the supplier will run next. This fixture has no real FE API.

## Remove a repeated read first

Use `MachineReads.register` for a read that can prove equivalence **at the
call**. Supply the exact receiver and block, a typed projection and a pure match
test. The shared binding checks registration and removal. Keep the fallback and
the actual use in the site adapter. A conflict or unknown shape calls the
original. A mutable or engine-owned projection stays on the owner, even when
the test itself is pure. This is not a worker contract.

`pickup` checks the actual hopper shape against `Hopper.SUCK`. Only its ordered
local boxes are shared. Each box still issues the original live entity query
in order, including repeated hits. Do not replace it with a union, an occupancy
bit, a previous result list or a cached capability. Forge extraction, the
source search, Adapt pickup and cooldown updates still run. In this pack
Bewitchment also intercepts slot selection and Cubism intercepts container
resolution. Do not assume these are vanilla loops.

`bottles` reads all three current emptiness bits, including in-place changes.
If they equal the stand's last flags, the native comparison can use the same
private array. A cold or changed stand builds a new array normally. No recipe,
fuel, cancellation, menu, comparator or block update is moved. An unchanged
bottle mask says nothing about the ingredient or contents. See the
[mixed replay](CHRONOS_LAB.md#mixed-workshop-replay) for the interruption cases.

## Reuse one result at different calls

`GroundBinding.register` declares an eligible-call clock, a read-only neighbor
port, the walk evaluator, `MOVE_CURSOR`, and explicit wakes and stops. A port
does not make callbacks safe. `reject` checks the actual receiver, coordinate
frame, loaded region and current providers on the owner. Everything not proved
plain goes to the original operation. No worker receives a `View`.

Keep the choice of algorithm separate from pool size. A worker for an item
scan should not make navigation build a terrain table. Ordinary ground
navigation in source builds uses the prefix scan at every pool size.
The table experiments require `ground-memo` or `ground-burst`. Each retained
table charges a job and 3,072 bytes until retirement, even after its first
use. Ranking new work cannot reclaim that slot. Test each new binding with
[other sites at the smallest budget](CHRONOS_LAB.md#share-workers-with-indexed-navigation).

In table mode the server offers a `(dimension, chunk X, chunk Z, center Y)` tile on demand.
The lane reserves space before invoking the copy supplier **on the owner**.
`Patch` packs three 16×16 layers with a private byte array. The kernel receives
only that patch, and creates a private table of short answers. Indexing a
14×14 interior leaves a one-cell halo. A border request stays native in the
original strategy. The opt-in burst strategy resolves up to four exact loaded
chunks from the existing reader and scans the seam **on the owner**. It never
uses a one-chunk product there. Never silently pad a missing neighbor.

For bursts, accumulate demand per tick. On the eighth eligible touch, try
one capture, then dispatch only this operation's staged jobs at search exit.
Do not flush unrelated predictions or change the triggering search to wait
for its own answer. A tile that never qualified for speculation can still use
the exact inline algorithm. Once a prediction fails, use the original at that
slot. Count useful work by submission tick, use tick, request and product,
not by queue submissions. [Run the same-tick comparison](CHRONOS_LAB.md#same-tick-demand).

At the next request, distinguish three things:

1. **Execution.** One lane job computes one immutable table. `consume` accounts
   its CPU once. A hit on another center is not another execution.
2. **Source.** The session owns the cache. Check the chunk and both bounding
   section lifetimes, resource generation, deadline and current policy. An edit
   retires all three affected center heights. An unload or reload retires a
   wider set. These notifications alone do not cover direct section writes.
3. **Use.** The current mob and request own this particular decision slot.
   `Table.current` rechecks the ordered prefix through the first fire hit, or
   all 24 neighbors for a clear answer. Unknown cells before the stop fail.
   A match authorizes only this result and its exact final mutable cursor.
   Recheck other centers independently, even within the same search.

For a new family, first write a differential test like `GroundReplay` against
the transformed native result **and** side effects. Then exercise real callers
like `ChronosVillage`. `GroundRoutes` is an exact scripted regression, not
evidence of natural demand. Test an independent area surviving edits, and
late completion after area replacement, as in `GroundProductsTest`. Compare
against a demand-only owner calculation before adding speculative workers.
If a read can call external code, an equal value does not prove equal effects.
Keep it native. See the [lab commands](CHRONOS_LAB.md#ground-navigation).

## Skip proven empty POI columns

`AcquirePoi` needs the nearest five qualifying points of interest. It does
not need a cached list of jobs. Such a list would depend on tickets, dynamic
predicates and retry state. Instead the owner remembers only a fact that
cannot invoke a predicate: every section in a column is already resident
and explicitly `Optional.empty()`. A missing map entry means **unknown**,
not empty. Even an allocated section with no current records stays native.

`ChronosPoiQuery` wraps the square's existing `flatMap` function only in
shadow or apply. `ChronosAcquirePoi` scopes the optimization to terminal
collection on the server owner for the exact vanilla villager, overworld,
manager, height, `HAS_SPACE` and predicate identity. Other consumers and
nested queries keep their original functions. The first miss still calls
the original function. Only a later hit in apply returns an empty stream.
Order, ties, retry predicates, ticket mutation, targeting and RNG remain
native. An exception unwinds the scope in `finally`; never replay a callback.

The session owns 1,024 packed column keys (8 KiB payload). Slots can alias,
keys must match exactly. `ChronosPoiStorage` invalidates **before** all three
resident-map puts in this build, including column reads and section creation.
An off-owner write or failed shadow recheck disables skipping for that index.
Closing the session detaches it. Shadow rechecks hits against every section
and calls native regardless. This is not a lock or a snapshot of live storage.
Do not port it to a manager with other mutation paths, observable reads or
concurrent writers. Recheck the installed transformations and run the
[populated replay](CHRONOS_LAB.md#villager-points-of-interest) after changing them.
There is no detached job here: the map lookup is already the cheap answer.

## Add a variant

1. **Inspect the installed method.** Include redirects, early returns, field reads,
   events and callbacks. Pick a slot where the original is still callable. Record
   its actual eligibility, cost and downstream observations with no mutation.
2. **Register a key, family and binding.** Use `Kind`, target and operation for the
   key. Put limits, recipe duration or other family parameters in the typed input
   or an immutable behavior. Use `Sleep`, `Advance` or `Kernel`. `Traits.plus`
   takes unions; a variant can add an observer but cannot erase the handler or
   change clocks. The coverage predicate must audit the effective requirements,
   not just the new fields. Uncovered effects mean `missing-hooks`. A duplicate
   key disables both claims. Check `catalog.active(entry)` at dispatch, not just
   that an old handle is non-null. Inspect `catalog.rejection(key)` on failure.
3. **Prove the owner contract.** `inspect` checks the exact live view class and
   invokes `reject`. Check the wrapped subject, registry identities, stack data,
   capability semantics and removal state there. A `minecraft` namespace alone
   proves nothing. A view may hold live references. A snapshot may not. Even a
   Java record is unsafe if it holds a mutable array, list, handler or closure.
4. **Define time and interruption.** Call `Progress.enter()` once per eligible
   operation, `commit(n)` only for settled calls and `invalidate()` after settling
   the old input. The guard rejects future progress and invalidation with debt.
   In eager bindings the slot is settled immediately, so there is no persistent
   ledger. `GAME_TIME_AT_CALL` tests a cadence only when actually invoked.
   For cooking, advance at most `min(burn - 1, duration - progress - 1)` steps,
   capped by authorized steps and segment size. The next boundary is native.
   Direct fields, menus, cached handlers, saves, reloads, unloads, bonus ticks
   and nested calls must all see current values. Without complete interception,
   use eager updates or stay native. There is no generic lazy catch-up path yet.
5. **Validate before any write.** Recheck current authorization, session, lifetime,
   resources, topology, actual slot, exact inputs and result invariants. `Stamp`
   represents those versions for a future binding; it does not check itself.
   Vanilla sensors instead compare the ordered lifetime/coordinate vector and
   area directly within the session. They also verify adjacent pairs with the
   installed comparator, including encounter order on ties. Apply once, or run
   the original once. Never catch an exception after mutation and replay effects.
6. **Connect the owner hook and controls.** Add the site to `Chronos.Site`, the
   binding to the session catalog, and the narrow interception to the common
   mixin list. Commands enumerate sites. Do not add target IDs to the lane.
   A variant sharing an existing hook only needs its registration and audited
   matching rules. A new live access pattern still needs code and review.

## Connect remote endpoints without loading them

Follow `aliasesAndBridgesAreOneConflictGroupNotTransferPermission` in the same
test. Give each observed endpoint a session, dimension, address and new lifetime
on replacement. Give every alias of one store the **same** `Resource(provider,
identity, generation)`. Publish a `Node` with its priority and outgoing `Link`s.
Use `ALIAS` for a proxy, `SERVICE` for a shared grid and `BRIDGE` for a remote
connection. A hypothetical quantum link describes connectivity, not an AE2 port.

`publish` settles old inputs before changing links. Relinking multiple ports to
the same target maintains one reverse edge and preserves the revision of an
unchanged resource. Publish `null` for the old lifetime before publishing a
replacement at the same address. `resolve` follows incoming, outgoing and alias connections with a visited
set and a traversal budget. It returns one conservative conflict group and the
highest inherited priority. This does **not** grant reverse access: check
`permits` for each directed edge and operation. `changed` advances the canonical
resource revision. Record every dependency revision, check `current(group)`
**and** compare the revisions again on the owner. The graph generation is global,
so an unrelated relink can invalidate a prediction. Missing endpoints, replaced
lifetimes and exhausted traversal budgets mean native, never a lookup that loads
a chunk. The graph only knows about nodes supplied by the owner.

## Schedule work for a future call

Use `DeadlineQueue<Key, Notice>` on the server thread when a real call
reveals its next use tick. `ForageOrders` uses a sensor period. `RouteTrials`
uses the next retry time that vanilla has already chosen. Both feed the
existing `PredictionLane`. Neither schedules or skips the mob's turn.

1. At the normal call, `remove(key)` to claim any previous notice. Verify
   the live identity, exact use tick and inputs. Poll once. If the notice
   or answer is missing or stale, run the synchronous path now. Retire
   the claimed ticket even on failure.
2. Call `schedule(key, due, notice)` with the next **server tick**. Keep
   world references out of the kernel. A duplicate key, full queue or
   already prepared deadline returns `false`. Do not retry in a loop.
3. At server END, take `due = queue.endTick(now, expire)`. The queue expires
   unclaimed notices through `now`, then returns the `now + 1` bucket once,
   in insertion order. `expire` releases the ticket and retained inputs.
   Do not change the queue inside that callback. Returning a bucket does
   not claim its notices. The live caller still removes its own key.
4. Call `lane.collectDue(due, rank, submit)` once per bounded producer.
   `rank` runs now on the owner. Return `null` for ineligible or cached work.
   Otherwise return a `Priority` with a `Source(site, purpose)`. Use `LIVE`
   only when the answer can replace work. Use `SHADOW` for comparisons.
   The lane retains the notice until dispatch. Do not reuse or mutate it.
5. Let `Chronos` call `lane.dispatch()` once after **all** producers have
   retired spent tickets and collected notices. Only then does `submit` run
   on the owner. Call `lane.offerForecast` with the supplied priority and
   copy only inside its supplier. Keep the returned `Forecast` with the
   notice and return that handle or `null` to the group. A decline still
   gets the normal synchronous turn.
6. Call `clear(expire)` on invalidation or session shutdown. A missed
   deadline never creates a backlog of gameplay to replay.

`DeadlineQueue` picks **when** to prepare. `PredictionLane` decides **which
requests get a chance to reserve capacity**. The shared group contains at
most 96 villager scans, 256 route notices and 32 cooking batches. Live work
goes before comparisons. Within each class use earliest deadline, chunk turn,
higher inherited priority, repeated losses, shorter player distance and original arrival.
A chunk with held tickets starts that many turns later. Ranking a group
does not displace existing reservations. A direct request due now has a
separate [pressure rule](#disposable-comparisons). Running jobs keep their
memory charge even if the owner retires them.
See the [mixed replay](CHRONOS_LAB.md#live-work-versus-forecasts).

The lane counts a loss when a live request in round zero hits the job,
byte or copy budget. Requests from the same dimension and chunk earn at
most one loss per deadline. Any successful live reservation in the group
resets the count, even without competition. After three losses, the chunk
with more losses wins before distance breaks ties. A gap of more than 20
ticks between deadlines resets priority. The lane remembers at most 256
areas and evicts the oldest loss first. Shadow requests neither earn nor
spend priority. A failed capture earns nothing.

This history belongs to the lane, not the binding. It affects admission
only. It contains no job, snapshot or promise to run a chunk later.
Closing the lane clears it. See [repeated budget losses](CHRONOS_WORKSHOP.md#repeated-budget-losses).

Count `lane.arbitrationNanos` once per window. It includes shared sorting,
reservation, capture and submission. Do not add `copiedNanos` again.
`forage.dispatchNanos` and route `prepareNanos` now measure the separate
owner preparation before shared dispatch. `lane.batches(source)` counts
multi-ticket batches, not the number of predictions in a cooking snapshot.

### Disposable comparisons

Every `collectDue` producer returns the same kind of handle. The request's
purpose decides whether it can yield. `LIVE` predictions are protected.
`SHADOW` comparisons can yield because the normal call still runs. Only
the latter count toward `forecastHeld` and `forecastBytes`.

Read `forecast.ticket()` at use time. Do not keep another reference to the
ticket or its snapshot. `RouteTrials` checks the copied terrain and section
lifetimes through the ticket so releasing it also releases the snapshot.
Retirement, expiry and shutdown clear the handle. If the ticket is gone,
skip the comparison or use the normal synchronous path for live work.

Tag direct requests with their actual purpose, including shadow map reads.
A `LIVE` offer due this tick can reclaim **one** finished, unconsumed
forecast if it solves the job, byte and area limits together. The owner
checks at most 32 handles and prefers the lowest priority eligible ticket.
The worker must already have released its share. Queued jobs, running jobs,
ordinary tickets and consumed results are ineligible. A duplicate, late
request, invalid size or exhausted capture budget cannot trigger a reclaim.
If the new capture fails, use the synchronous path. Do not rerun the lost
comparison. Test this with [cooking](CHRONOS_LAB.md#competing-forecasts)
or [villager routes](CHRONOS_LAB.md#route-comparisons-and-live-previews).

## Submit a prediction

Reserve by operation/subject before copying. `offer` runs its supplier on the
owner and retains only the result and the detached behavior. Supply a conservative
size for input, scratch **and** answer, not just the output array. Defaults are
256 held tickets, 16 MiB estimated, 64 per area and 64 captures per tick with a
2 ms soft copy limit (the last copy can overshoot). Machine shadow collection is
separately capped at 32 areas × 64 samples. These are admission estimates, not
heap guarantees. The existing `ServerSnapshotWorker` keeps its own FIFO and
limits; there is no global CPU reservation shared by all mods.

The owner normally dispatches staged tickets at tick end. The queue uses the earlier of
deadline and submission + 4 for age, then area round, inherited priority,
distance and submission order. `ready()` is a poll. A miss costs a prediction,
never a simulation tick. Keep a validated cached answer only with a new slot
and full revalidation on every use. Retire on failure, pressure or expiry. Close
on session change. Owner retirement cannot release the worker's share of the
reservation while computation is still running. A zero-worker lane calculates
inline for comparison. Do not submit a live binding method as a kernel.

Require paired native observations, interruption and negative cases, overlap of
**consumed** answers, equal completed work and a measured win over the cheapest
correct synchronous version. A shadow mismatch disables that site. Leave losing
or untested operations off. [Results and exceptions](CHRONOS_RESULTS.md).

When the kernel is tiny, measure the owner work needed to use one answer.
The [same-tick ground trial](CHRONOS_BURSTS.md#matched-navigation-trials)
spent 72 ms validating answers across 3,000 ticks. The workers spent only
16 ms computing them. Compare with deleting work on demand before adding
a larger queue. Check real completions and repeat the unchanged control
in the same launch to see how much its cost moves on its own.

## Use lead time inside a single call

`explorer` is an explicit exception to end-of-tick dispatch. The native scale-2
map loop asks for a 128 × 128 grid at Y = 0, four blocks apart. Each position
is exactly halfway between the candidate quart coordinates on each axis. The
eight jittered corner distances depend only on the manager's zoom seed and
the coordinates. Their **winner** is reusable. The biome at that coordinate
is not. Keep the original distance addition order and strict tie comparison.
The inline path shares offset rows across adjacent bands. Independent workers
recompute their boundary row rather than sharing mutable scratch.

The call-local owner plan requires the exact vanilla server level, manager,
map data, matching dimension, filled map and scale. The first 16 rows run
inline. At most seven more bands enter `PredictionLane` with this tick's
deadline and an 8 KiB reservation each. Dispatch only this kernel immediately.
At each band, poll once, consume the matching ticket or calculate inline and
retire it. A reentrant call cannot retire another call's ticket. A session
change, changed manager, tick or unexpected sample position abandons the
remaining plan. Exceptions do not replay effects. Unclaimed detached jobs
expire through the lane. Shadow compares every selected quart against vanilla
using a recording source and still executes the original live lookup.

Apply calls the live noise source exactly once per pixel, on the owner in
the original order. Tags, biome contents, map writes and callbacks stay live.
The session caches one completed grid (16 KiB of corner bytes plus objects),
keyed by zoom seed and quart origin. This pure key needs no chunk or resource
revision. **Do not generalize that rule to biome values.** Recheck transformed
`MapItem`, `LevelReader.getBiome`, overrides and `BiomeManager.getBiome` on
pack changes. If a hook adds behavior before the source read, leave the site
off. [Replay and timing commands](CHRONOS_LAB.md#explorer-map-previews).

## Reuse a held map corner

`SURVEY` runs inside `MapItem.update`, not `renderBiomePreviewMap`.
`ChronosExplorer` opens `MapSurvey` only for the vanilla filled map, exact
`ServerLevel`, `ServerPlayer`, `MapItemSavedData` and `BiomeManager`, the
player's current world, matching dimension and scale zero. It restores the
previous manager scope in `close`, including nested calls and exceptions.
`ChronosSurface` checks that the position is an exact vanilla position or
mutable position. The scope checks the owner thread, active session and
server tick before touching the plan. Off-thread reads stay native.

The only reusable answer is **which of eight corners wins**. The pack's
color hook can offset a position, so use the actual `getBiome` coordinates,
not an assumed map pixel. Inside this scope the same arithmetic also applies
to other qualifying reads on that manager. A cold plan requires 128 in-bounds
reads at one height in columns 0–5, spanning at least 120 rows by difference.
If that pattern breaks, abandon the cold plan for this update. A warm plan
checks every position against the exact height and footprint. One session
retains at most one sheet keyed by zoom seed, minimum block X/Z and height.
It holds only computed corner bytes, never a biome, world, stack or pixel.
Resource and block changes need no invalidation of that arithmetic. They
still affect the original live read at the original point.

`SurfacePlan` fills four 32 × 128 strips on demand. When strip zero is first
needed, it can submit the other three to `PredictionLane` with the same tick
as deadline and 8 KiB reserved per job. The owner does strip zero and keeps
painting. For each missing strip it polls once, checks the ticket, area,
deadline and immutable input, and otherwise uses the same `SurfaceCorners`
kernel inline. Close retires unclaimed tickets. A later update may fill a
missing strip inline. No job installs an answer or reads a biome.

On this pack build `BiomeManager.getBiome` stores the winner in local 14 and
the loop index in 17. Apply marks a known winner with bit 8 and starts the
loop at 8. The final X/Y/Z tests use only masks 4/2/1. The original noise
source call still executes once. Shadow checks an independent vanilla manager
with a recording source and leaves the live loop alone. A mismatch disables
the site. Reinspect the transformed method after any pack change: if those
locals, masks, arithmetic or loop effects change, keep the site off and
repeat the [ordered coordinate and pixel proof](CHRONOS_LAB.md#held-map-survey).
