# Chronos lab

For regular play run **`/chronos on`** once. **`/chronos off`** restores normal
ticking. No JVM options or extra jars are needed. The world remembers both
the switch and the optional `/chronos workers 4` setting. Use `/chronos`
to see the current state and click the switch. The rest of this page is for QA.

## Run the engine demo

Use a disposable checkout of this pack with AuramCore 1.0.426 or later,
`server/libraries` for Forge 47.4.10, Java 17 and Python 3.11+. The dedicated
server needs Prism's `text2speech-1.17.9.jar`. Pass `--narrator /path/to/jar`
if it isn't in the standard macOS Prism library. Start at the pack root:

```sh
runtime="$HOME/development/workspace/AuramMods/AuramChronos"
(cd "$runtime" && ./gradlew clean build --no-daemon)
version=$(sed -n 's/^mod_version=//p' "$runtime/gradle.properties")
jar="$runtime/build/libs/AuramChronos-$version.jar"
python3 scripts/chronos.py "$jar" --demo
```

The runner copies the pack, substitutes the production and matching smoke
jars by mod ID and starts a loopback-only server. It prints the temporary
directory before each launch. `--java /path/to/java` selects a Java 17 binary.
`--minimal` omits the modded cases. Do not use it as full-pack evidence.
On shared macOS QA hosts add `--qa-lock /tmp/auram-fps-qa.lock`. Only the
running server holds the lock. The restart queues separately and time waiting
for the slot does not count against `--timeout`.

1. The first server runs matched host and engine passes over 404 turns each.
   The fixture compares observations and effects, including a denied operation,
   FE stall and refill, remote transfers, AE2 disconnection and reconnection,
   villager decisions, terrain edits and live worker consumption. It exercises
   mode and family changes, unloads and reloads a playing jukebox and, in the
   full pack, a working centrifuge and configured multipart export bus, saves and
   stops. Only the fresh flat engine fixture enables command blocks, for local
   time queries. Copied saves keep them disabled. Look in `chronos-pass.txt`,
   `engine-visits.txt`, `engine-trace.json` and `engine-inventory.json`.
2. A second server starts from a copy of that save without the event engine.
   It reuses the staged Chronos and smoke jars even if Gradle rebuilds them.
   It checks raw chunk data as well as the host's own load and save behavior.
   Normal cooking should resume at 41 and an authored machine should still
   run once per eligible turn. The runner checks the loaded jar hashes against
   `lab.json` in each directory. On failure inspect that directory's `console.log`.
3. Open the printed `engine.html` locally. The demo writes `vanilla.json`
   and `operations.json` next to the report. You can also open the smaller
   [checked-in example](chronos-engine-example.html) without starting Minecraft.
   It samples machine histories, links and registry rows, not the totals.

Select **Overlapping jobs** and click either worker. Overlap counts only
accepted jobs on different threads in different chunks or dimensions. A batch
counts once even if many machines used it. **Owner decisions** includes misses.
The map compresses coordinate gaps. Choose a dimension, chunk and lifetime to
see elapsed turns, the next boundary, wake cause and recurring services.
**Links** follows resource changes and shared owners. **Replay** compares
independently counted bound visits, not all owner work or elapsed server time.
**Coverage** distinguishes hybrid operations from untouched or unobserved IDs.
A dash means unavailable. Ordinary exports lack the paired lab sidecars.

To compare the two registries, set `full` to the first directory from a full
demo and `minimal` to the first one from `--minimal --demo` with the same jars.
Use `--jvm=-Dauramchronos.workers=0` on the minimal run to check inline work.
Adding the reference to the saved ledger does not launch either game again:

```sh
python3 scripts/chronos_engine.py "$full" --reference "$minimal" > "$full/vanilla.json"
```

This compares block/type pairs in both directions and checks the state counts,
default ticker, factory results and block classes. It lists foreign blocks and
foreign types separately. `tickingStates` counts states with a server ticker factory, not
installed live slots. A decision does not prove a productive run. Keep the
original `lab.json` with the evidence: `stale` means a recorded file changed or
disappeared, `unverified` means the original hashes were not recorded.

`engine-witness.json` records paired independent probes by exact type, block
and operation. A `paired` row includes its fixture, exercised cases, bound
dispatches, original body entries and named effects. These counts describe
the fixture window, not every instance in the trace. A shared type or sibling
operation does not inherit the evidence. The inspector withholds these counts
if the manifest cannot verify the capture.

### Inspect the linked factory

For 1.0.2, the [runtime evidence](https://github.com/AuramMods/AuramChronos/blob/17efbbe8314f0548d90e925c1bddff623d1c2d43/ENGINE.md)
records the inline run on pack `0a1e0e1e`: all 14 metered Thermal processors
completed a recipe. The paired line returned six dye, 500 mB of syrup and
500 mB of water. Export key reads fell from 528 to 52 and import filter
enumerations from 47 to 18. Request counts, effects and transaction order
matched. These counts are for the fixtures, not a server speedup.

The four-worker release run on pack `25881194` (production SHA-256 prefix
`7b7c114aff71`, smoke `1c391ae90d62`) matched all 19 inline operation
witnesses. The server consumed 511 centrifuge advances, with 12 overlapping
pairs of Thermal-only batches on distinct workers and chunks. One stale
production result across the entire workload ran inline. No records dropped.
Worker counts and overlaps can vary, unlike the expected products and costs.

Select `thermal` or `ae2` in **Coverage**. Read `ownership` separately from
`proof`. A registered hybrid may have no witness. A bridge attachment only
shows topology. A `decision` is not evidence of a completed product. Use the
individual item and fluid rows for service evidence, and their aggregate row
for plan compilations and fallback reasons. The mod totals exclude aggregates.

```sh
python3 scripts/chronos_engine.py "$full" --all-mods > "$full/operations.json"
jq '{evidence, changed, droppedBySource, runtime, mods: (.mods | {thermal,ae2})}' "$full/operations.json"
jq '.operations[] | select(.witness and (.mod == "thermal" or .mod == "ae2")) | {target,operation,proof,witness}' "$full/operations.json"
jq '.workload | {consumed, thermal: .parallel.thermal, owner}' "$full/operations.json"
```

For Thermal, `bound` counts dispatches, `bodies` counts original `tickServer`
entries and `effects` counts recipe checks, starts, finishes and selected RNG
draws. The four-chunk batch checks 256 more centrifuges, including a replacement.
`workload.consumed` counts applied results by target. `parallel.thermal` requires
overlap on distinct workers and chunks between batches whose consumed results
are all Thermal. A missing pair is not proof of overlap. Neither metric is TPS.

For AE2, `bound` counts actual requests. `bodies` counts charger `doWork`,
import filter enumerations or export key reads, **not** skipped transactions.
Import counts include filter compilation. Each default export compilation
also scans the raw configuration array once up to the current slot capacity;
those array reads are not calls to `getKey`. Check the aggregate `applied`
count for compilation cost and `reasons` for native order fallbacks.
Compare the elapsed/modulation histogram, attempts, successful calls, progression
hooks and storage simulations and commits. The real Overworld drive serves the
Nether centrifuge and refinery through two quantum rings. Disconnect at turn
170, introduce demand while isolated and relink at 245. Check `engine-visits.txt`
for locally spent FE during isolation, returned dye, tagged items and AE costs.
The speed-card export has room for only two of nine ingots until a barrel slot
opens while disconnected. The remaining seven must stay remote until relink.
The pack uses infinite channels. Loss of the link tests a disconnected,
unpowered branch, not finite-channel exhaustion or an autocrafting CPU.

Check `comparison.artifacts` before comparing runs. Both the production and
smoke digests should match. `summary.unresolved` lists missing proof or missing
ownership, `summary.refusals` lists operations that used an escape hatch, and
`summary.paired` groups witnesses by kind. One block may have both storage and
event rows. A `Registration only` row means every state created a different
registered type, not that the extra pairing ran. `compatibility` includes menu
checks on blocks without a tile. `stateMappings` counts states per pair, so
the same block can contribute more than once.

`summary.recurringCounts` totals just the paired server operations. It excludes
the separate intake grid and production batch, scheduled selections and owner
services. Compare it with `workload.owner`, the enabled pass's status counters
from `engine-visits.txt`. These include all the fixtures, not just vanilla.
Check `services`, `clockChecks`, `area.indexed`, `area.tests` and
`area.maskBounds` before interpreting a reduction in visits. A missing or
unverified status map gives `null`, not zero. `workload.jobs` counts distinct
consumed jobs, not individual machine results. `sameSitePairs` breaks out
overlaps between jobs doing the same kind of work. Check `droppedBySource`
before using totals. For example, missing navigation samples limit terrain
analysis without invalidating independent machine witnesses.

`engine-factories.json` starts from the block registry instead. It creates each
vanilla `EntityBlock` state at a detached position and records the returned
type, no tile or the exception. The ledger's `factories` section compares that
scan with type registrations. Investigate `unmappedTypes`, `unregistered` and
`unresolved` first. `notCreated` can include an extra valid-block registration.
`noTileStates` can include variants with conditional factories. A null audit
means this evidence is missing or no longer matches the manifest.

### Vanilla acceptance, December 20, 2026

Chronos `97f5595` records this test series. The candidate is not the jar
installed in the pack. The 641-mod Auram run on `450cbebc` and the inline
Forge run on `06e95ccd` loaded matching production and smoke jars, SHA-256
`ce1ed3c997c58289a4413649c29c5e31c1109bae17c284e1cace97b5ab9b8766` and
`f5fa0053d954aa15bdada4196a107b14c16ec6219b2cde21c4900a1d83af4c6c`.
Each compared 404 host and 404 engine turns. The two packs have different
callbacks and workloads. Compare each engine pass to its own host pass.

| Check | Minimal Forge, inline | Auram, four workers |
| --- | --- | --- |
| Vanilla types / types with a server ticker on any state | 41 / 22 | 41 / 22 |
| Vanilla block and type pairs / state mappings | 163 / 3,235 | 164 / 3,387 |
| Reverse scan of vanilla blocks / states | 163 / 3,235 | 168 / 3,395 |
| Paired operations / registration only | 181 / 0 | 181 / 1 |
| Recurring bound visits | 37,529 → 684 | 38,741 → 726 |
| Original body entries | 37,532 → 25 | 38,744 → 36 |
| Dropped records | 4,587 terrain uses only | 0 |

Both ledgers have 64 engine and 36 hybrid operations, 81 storage rows,
no unresolved vanilla operations and no recorded refusals. The 100 active
rows cover 82 recurring, 11 scheduled and seven event operations. No Forge
pair was lost. There were no unknown factories or unregistered results.
Movement installed the piston entity. The barrel's extra beacon registration
never produced a second tile. The five foreign storage mappings were checked
separately. The 124 foreign blocks reusing vanilla types are not ports.

The separate 160-hopper grid took 178 instead of 64,640 bound calls in Auram.
Four consumed masks pruned 25,592 candidates. The owner copied 320 bounds
and performed 5,146 exact area tests across the workload. The production
grid used 224 furnaces and 32 campfires. Workers supplied 811 advances in
35 batches across the run. One stale decision ran inline. Of 20 overlapping
job pairs, 13 paired production jobs and six paired arrival jobs. The enabled
workload still paid for 75,158 ordered services and 1,614 chunk clock checks.
These are work counts, not a TPS comparison.

Playback stopped advancing while its chunk was absent for 25 turns. The lab
marked the chunk dirty before release, checked the reloaded state, then saw
24 consecutive advances. Resource reload and family handoff passed. With the
same production jar, the `--demo` cold restart matched four on-disk records
and resumed the furnace at 41. The 728-mod client verified furnace progress,
both lectern pulse edges and one four-stick craft in each of two worlds.
The restart and client used earlier smoke builds `be9913178602` and
`7dcecf78be43` respectively. See the runtime's
[evidence matrix](https://github.com/AuramMods/AuramChronos/blob/main/ENGINE.md)
for the exact scope of each check.

### Vanilla port record

The first state scan (pack `579c85d4`, Chronos `27aa535`, production SHA-256
`eeac61e49a0cdfdcf75059928a691094870401c11f87aa295a70aee90ac6d7b6`) found
41 vanilla types and 163 vanilla pairs on minimal Forge. In Auram, 164 pairs
include a barrel listed under beacon as well as barrel. No baseline pair was
missing. Apotheosis replaces enchanting and spawner blocks, 14 skull blocks
gain states, five vanilla blocks map to foreign anvil or lantern types, and
124 foreign blocks map to vanilla types. These are registrations, not proof of
live behavior. The state scan found 22 vanilla types with a server ticker,
including the occupied jukebox. The decorated pot smoke fixture is excluded.

| Operation | Paired evidence | Remaining scope |
| --- | --- | --- |
| Jukebox playback | `EnginePlaybackReplay` on minimal and full (641 mods): 353 → 25 bound calls, 353 → 0 original bodies. All 404 observations matched, including 10 pulses, two stops and saved time while stopped. | Custom disc classes run the host ticker. |
| Sign editors | `EngineTransientReplay`, Chronos `c0bc089`, pack `fbf7bf6f`: all 44 variants on Forge inline and Auram with four workers. 17,776 → 92 visits, no original bodies in engine mode. | Missing editor on each, range and departure on oak. The server port wraps the Amendments factory, not its client animation. |
| Bell | Same runs: 404 → 11 visits, no original bodies, 61 → 4 raid searches. Matched re-ring, movement and glow at turn 68. | The owner updates public shake age (101 increments), queries listeners at a strike and delivers sound and glow. |
| Moving piston | `EnginePistonReplay`, Chronos `fb386a5`, pack `76c2c09e`, Forge inline and 641-mod Auram workers. Four lifetimes, 8 → 6 visits, 8 → 2 original bodies, 6 → 2 sticky checks. Cross-chunk contact, honey retraction, short pulse and replacement matched. | Six collision sweeps remain, two as ordered services. The transformed placement step preserves Quark and Moonlight hooks. |
| Skull storage | `EngineSkullReplay`, same runs. All 14 variants preserved note sound and update data under power and at rest. No server ticker or installed slot. | Native storage. Power drives client animation only. |
| Shulker lids | `EngineLidReplay`, Chronos `22ee86b`, pack `9134bfd6`, Forge inline and Auram workers: 17 variants, 6,868 → 255 visits, zero engine-mode original bodies. Both reversals, sparse and per-turn interpolation reads, and contact displacement matched. | 391 live sweeps including 306 ordered services, 170 neighbor updates. Closing used 82 indexed projections. |
| Daylight | Same runs: 404 → 24 visits, zero original bodies. Per-turn power matched across day, night and two inversions. | All 22 signal updates retained Cubism's sky and sun hooks in Auram. |
| Cooking | `EngineCookingReplay`, Chronos `7b654a7`, pack `cc135313`: Forge inline and 641-mod Auram workers. Ten Auram machines, 4,040 → 51 visits and 4,042 → 21 original calls. Verified calorite, denial, 7 XP, both campfire drops and sided extraction after 149 blocked turns. | All 1,269 active vapor calls remained ordered. The trace counts recipe and dirty services separately from visits. |
| Brewing | Same runs, `EngineReplay`: six Auram stands, 2,424 → 41 visits and 12 original calls. Three brew callbacks including one cancellation. Heated stand 404 → 20 visits, productive stand four and idle plus refill two. | Native heat pulses and brewing callbacks retain transformed order. No cooking or brewing refusals in the paired run. |
| Hoppers | `EngineTransferReplay`, Chronos `2b6740d`, pack `ce6d15b3`: Forge inline and 641-mod Auram workers. Five hoppers in both slot orders, lock, jam, Forge handlers, crossing item, chest cart and source replacement. 2,020 → 61 visits, 2,021 → 1 original bodies including an extra step, 291 → 15 source queries. All 31 moves matched. | Empty intake ran once in 89 turns. Three arrival wakes and 20 section insertions. Movement costs depend on other entities: 93 section lookups and 10 candidate checks in Auram, 33,355 and 662 on Forge. |
| End gateway | `EngineGatewayReplay`, Chronos `592f913`, pack `d4688a01`, Forge inline and Auram workers. 404 → 14 visits, 284 → 7 searches. One exact-exit teleport and two cooldown pulses. | Host selection and transport stay ordered. |
| Conduit | `EngineConduitReplay`, same pair: 404 → 13 visits in Auram, 10 → 6 frame scans. All eight effect and target calls matched, including damage and interruption. | Public tick age and RNG stay ordered. Reuse requires a stable vanilla frame in one section. |
| Hive and nest | `EngineHiveReplay`, same pair: 808 → 26 visits, 808 → 6 scans. Eight releases with overlap, rain, night, obstruction and emergency removal. | Empty hives sleep. Occupied sound draws and release effects stay ordered. |
| Beacon | `EngineBeaconReplay`, Chronos `5ee8c2f`, pack `d4688a01`, Forge inline and Auram workers. In Auram, 404 → 31 visits and 1,212 → 93 height queries. Matched color, obstruction, base changes and Quark beam redirection. | Five base checks, four effect pulses and live beam increments. |
| Spawner | `EngineSpawnerReplay`, same pair: Auram 404 → 29 visits, 404 → 8 host steps, 364 → 11 proximity checks. Tested radius, departure, obstruction, spawn cap, Apotheosis redstone, Botania mana and PneumaticCraft agitation. | Ordered delay writes, paid activations and actual attempts remain. Unknown logic stays native. |
| Sculk | `EngineSculkReplay`, Chronos `9ed88c0`, pack `d4688a01`, Forge inline and Auram workers. Both sensor variants, shrieker and blocked arrival: 1,616 → 31 visits, 55 → 4 delivery checks. Four readiness subscriptions and one wake. Catalyst 404 → 13 visits, 15 cursor updates. | Travel callbacks, spread RNG and entity attribution stay ordered. The host selected ten sculk pulses in Auram. |
| Native storage | `EngineStorageReplay`, Chronos `aa28855`, pack `d4688a01`, Forge inline and Auram workers. Verified no server slot and native NBT for 32 banners, 16 bed colors (both halves), decorated pot, jigsaw, structure block, enchanting table and End portal. | Checked enchanting menu and destination selection on contact. Three anvils and two hanging lanterns added by mods stayed native. |
| Crafting table | Same fixture: no tile or bound ticker. Two crafts, pickup and quick move, two Forge callbacks and menu invalidation on removal. | Keep recipe selection, menu and progression hooks. This is interaction evidence, not a machine registration. |
| Openers | `EngineContainerReplay`, Chronos `29eba8c`, pack `d4688a01`, Forge inline and Auram workers. Cross-chunk chest, obstructed menu, capability invalidation, personal Ender storage, trapped power and barrel state. Twelve rechecks without fallback in Auram. | Host reach calculation and scheduling remain. No new rechecks after closure. |
| Analog signals and dispensers | `EngineSignalReplay`, Chronos `a1aba25`, pack `12a9a6b3`, Forge inline and Auram workers. Shelf insertion and extraction, comparator across a chunk edge, lectern page turns, bucket fill and drain, two bricks delivered. Five comparator selections in each pass, original calculations 21 → 0. | The host schedules and delivers selected ticks, calls item hooks and preserves the transformed book edits. Chronos controls edge timing, strength and power. |
| Commands and archaeology | `EngineSelectedReplay`, Chronos `89d9bb8`, same pair. Two impulse and 15 repeat selections plus conditional chain reset. Sand and gravel each had nine scheduled checks. Stroke rejection, decay, single-item loot, completion and falling matched. | Commands only run local time queries. The host owns permissions, command execution, chain guards, loot and gravity. Copied saves keep command blocks off. |
| Dense arrivals | `EngineIntakeReplay`, Chronos `1387dda`, same pair. 160 hoppers in four chunks: 64,640 → 178 visits, no original bodies. Inline and workers delivered the same four stacks. Auram used four section masks, 320 queries and 25,592 fewer candidate tests than walking those lists. | Look for `ARRIVALS` in the inspector. The owner copied 320 bounds and kept exact geometry and live transfers. Five accepted arrival pairs and five production pairs overlapped across threads and chunks. |

### Read the earlier example

In the [December 20 recording](chronos-engine-example.html) from pack
`d5c66dcc`, before the full vanilla replay, select the
Overworld, chunk `20, 0`, then furnace `325, 225, 2 #357`. At tick 622 an
input interrupts its first run. Ticks 898 and 912 show worker results for
11 and 12 elapsed turns. Choose `BRIDGE` under Links to see the Nether and
Overworld endpoints disconnect and reconnect. `ALIAS` shows the separate
Entangled route. This dedicated server had no player nearby, so distance is
unavailable. Use the client check below for a real player observation.

Four workers delivered 33 production batches, 16 terrain tables and 12 sensor
orders. Ten pairs of accepted production jobs overlapped across chunks. The
server used 807 production results and 1,132 terrain answers. Two late and one
stale production decisions ran inline. No trace records were dropped. Expect
different job counts on another run. The fixed comparisons are gameplay state,
effect order and resource balances, not how often workers win.

Across the eight cooking fixtures, the independent probe counted 3,232 host
visits and 43 engine visits. Both passes paid 7 XP and denied one operation.
The Thermal fixtures went from 5,656 visits to 32, including twelve idle
machines. The host still performed 73,544 recurring services across the
engine pass. Those calls are not reflected in the visit bars.

## Run the loaded world

```sh
python3 scripts/chronos.py "$jar" --load
```

One world holds Thermal machines, machines from other mods, AE2 networks (one
split across dimensions by a quantum bridge), Mekanism transporters, a crowd of mobs in
a maze and four players on real client connections who dig without pause. The
same demand runs in each phase:

| Phase | Chronos | Factory |
| --- | --- | --- |
| `off` | off | busy |
| `quiet` | on | no new work |
| `busy` | on | busy |
| `held` | on | busy, and every factory job sits on its worker for 200 ms |
| `recover` | on | busy, straight after `held` |
| `held2`, `held8` | on with 2 or 8 workers | as `held` |
| `trouble` | on | as `held`, while machines are replaced, a link is cut, chunks unload, recipes reload and Chronos is switched off and on |

Two unrecorded phases run first so nothing is measured while Java is still
compiling. After `trouble` the world is saved and reopened without Chronos, and
every machine must match its save.

In the full pack, LimitedChunks drops chunks that no player has visited for five
minutes, which would switch off the distant factories. Leave that limit alone and
split the phases over several runs, for example `off,quiet,busy`, then
`quiet,held,quiet,held,recover`, then `held2,held8,trouble`. A phase named twice
runs twice and its samples are pooled. The report shows how much of the machine
other programs were using each time. Compare phases that had similar company.

Choose phases with `--jvm=-Dlab.load.phases=off,quiet,held` and sizes with
`-Dlab.load.machines`, `mobs`, `grids`, `pipes`, `shop`, `hands`, `warm` and
`seconds`. `--only cofh_core,thermal_,appliedenergistics2` starts with just
those mods, which is quicker while developing. Results are in `load.json`. The
run fails if a limit is missed, an item is unaccounted for, a machine with work
and power stands still, a dig is never answered or a mixin did not apply. Recipe
reloads stop the whole server, so digs during one are listed but not counted. The `off` phase must take more than 50 ms per tick, or the world was too
small to prove anything.

## Check the patches

```sh
python3 scripts/chronos.py "$jar" --scenes --only patched
```

Scenes are short stories with a known end, one per thing a
[patch for another mod](CHRONOS_PORTING.md#patch-a-search-in-another-mod) could
break. A cleric has to heal a guard, and a farmer must not. They run with Chronos
off, then on, and must end the same way.

`--only` takes jar name prefixes and adds every mod those need. `patched` stands
for the mods that have scenes. Without `--only` the whole pack starts.
`--jvm=-Dlab.zoo=true` then also puts every kind of mob in the pack in a pen,
24 at a time, so the shared searches meet whatever those mobs look for.

Add `--jvm=-Dlab.machines=true` to also place every ticking block in the pack.
Both then print what each kind of mob and machine costs per turn, dearest first.
Use `--jvm=-Dauramchronos.check=0` for that, or the checks count as the mob's own
work. That is how to choose the next thing to patch.

A cost alone does not say why. `lab.focus` puts 36 of one kind down, one kind
after another, while a profiler looks on:

```sh
python3 scripts/chronos.py "$jar" --scenes --jvm=-Dauramchronos.check=0 \
  --jvm=-Dlab.focus=minecraft:furnace,minecraft:zombie \
  '--jvm=-XX:StartFlightRecording:filename=focus.jfr,settings=profile,maxsize=4g,jdk.ExecutionSample#period=1ms'
java scripts/ChronosFocus.java "$lab"
```

It prints which code each kind spends its turns in. The first numbers for 880
kinds of mob and 3,300 machines pointed at four places that together touched
nearly all of them, and none of those was on the list made from reading code.

`-Dauramchronos.check=1` is set for you. It runs the original beside every
patched call. The table shows both costs per call, without the slowest one in a
hundred, because another program can take the core away in the middle of one.
Where the search has to run either way, only the patch's own time counts, so a
patch that rarely helps shows up as slower than the original. A small server is
barely warmed up. Read costs from the loaded world instead:

```sh
python3 scripts/chronos.py "$jar" --load --jvm=-Dauramchronos.check=8 --jvm=-Dlab.load.phases=off,busy
```

That checks one call in eight and adds up what each patch saves per tick.

## Operator diagnostics

In a test world use the bundled production jar, not the smoke jar.
Start with `/chronos on`. For a quick check,
run `/chronosdebug capture 8192`, fuel a furnace, inspect it while burning, take
the output and refill it through a hopper. Leave an empty machine next to it.
The empty machine should wait for input. The running one should show intervals
and precisely timed output. A single furnace need not generate a worker job.

| Operator command, permission level 2 | What to check |
| --- | --- |
| `/chronosdebug status` | Dimension clocks, worker limits, pressure, dropped records and last export. |
| `/chronosdebug inspect 20 0` | Captured activity in chunk X 20, Z 0. Substitute your chunk coordinates. |
| `/chronos workers 0` | Inline. Try `1` or `4` for workers. Limit 32. |
| `/chronosdebug jobs 128` | Outstanding job limit, 1 to 4096. |
| `/chronosdebug family` | List exact names. `/chronosdebug family smelting false` hands ovens back. Use `true` to restore. |
| `/chronosdebug family thermal-process false` | Return metered processors to Thermal. Use `true` to restore. |
| `/chronosdebug family grid-automation false` | Return filter traversal to AE2. The charger has its own `grid-charge` switch. |
| `/chronosdebug capture 8192` | Start a fresh trace. Use 0 to stop or up to 65536. Default off. |
| `/chronosdebug reset` | Replace the runtime and clear its counters and capture. |
| `/chronosdebug export` | Wait for `Saved` in status before quitting. The file is under `chronos/` in the game directory. |
| `/chronos off` | Settle earned progress and disable across dimensions. `/chronos on` resumes. |

Export before changing settings. Reconfiguration discards the previous trace.
Render with `python3 scripts/chronos_report.py /path/to/export.json report.html`.
For a full replay, keep the inventory and visits files next to `engine-trace.json`.
For a cold restart with adapters bypassed, save, stop and use
`-Dauramchronos.engine=false`. Remove that override to resume the saved
setting and restore live switching. An old `-Dauramchronos.engine=true` flag
sets the initial default only. Keep the API jar for authored content.

To check player interaction and independent server lifetimes on macOS with
the AuramLauncherDev runtime installed, use the same `jar` variable:

```sh
python3 scripts/chronos_client.py --output "$(mktemp -d)" --run \
  --jar "$jar" --smoke-jar "${jar%.jar}-smoke-test.jar" \
  --property auramchronos.engine=true --property auramchronos.workers=4 \
  --property auramchronos.capture=2048 --property lab.engineSwitch=true
```

On shared hosts add `--qa-lock /tmp/auram-fps-qa.lock` to this command too.
The hidden client checks lit furnace progress, turns a lectern page,
quick-moves a crafting result and opens the Thermal centrifuge in the full pack
in two worlds. Inspect `minecraft/chronos-pass.txt` and
`run.json` in the printed directory. Render `minecraft/engine-world-1.json`
or `minecraft/engine-world-2.json` with `scripts/chronos_report.py` for the
player distance and observed projections in each world. Neither runner uses a
live save.

## Earlier operation labs

The sections below document previous builds. From 1.0.3 onward the legacy
site controls use `/chronosdebug` on the explicitly disabled startup path
(`-Dauramchronos.engine=false`). The old command names below apply to the
original versions only. Idle, range and run probes require a historical
runtime and matching smoke jar, for example revision `1a73b90`.

**Off by default.** Chronos can replace a vanilla villager's item-distance sort with
a validated permutation. The game thread still runs the sensor, its world query,
all predicates and the brain update. This is not parallel entity ticking. Nothing
in this experiment advances a world while it is unloaded. It is separate from the
Adapt skill also called Chronos.

Open [the real integrated-server recording](chronos-example.html) locally in a
browser. Select **Largest overlap**. The two inset bars are accepted calculations
on different workers for different chunks. Select either bar to see when its
answer was due and used. Select **Stale** to inspect a native fallback or **Wake**
for a boundary. Click a chunk to filter the table; **All chunks** clears it.
Chunk gaps are compressed. Distances are in blocks from the subject block's center
to the nearest player in that dimension. A dash means unavailable.

## Run a paired replay

Use a separate checkout of this pack with AuramCore 1.0.426 or newer. Build
the matching runtime and smoke jars from the same [AuramChronos](https://github.com/AuramMods/AuramChronos)
checkout. For manual experiments, no smoke jar is needed. Do not combine
the standalone mod with an older Core that already contains the mixins.
Use the project's Gradle JDK and a
Java 17 executable for Forge. The Python runner requires 3.11+, the pack's
`server/libraries` and, for dedicated Auram, the local `text2speech-1.17.9.jar`
from Prism (override with `--narrator /path/to/text2speech-1.17.9.jar`).
Commands below start in the pack root. Do not use a live instance as the lab.

```sh
pack=$PWD
chrono="$HOME/development/workspace/AuramMods/AuramChronos"
java17=$(find "$HOME/.gradle/jdks" -path '*/Contents/Home/bin/java' -path '*jdk17*' -print -quit)
(cd "$chrono" && ./gradlew clean build --no-daemon)
version=$(sed -n 's/^mod_version=//p' "$chrono/gradle.properties")
jar="$chrono/build/libs/AuramChronos-$version.jar"
smoke="$chrono/build/libs/AuramChronos-$version-smoke-test.jar"
shasum -a 256 "$jar" "$smoke"
lab=$(python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run \
  --jvm=-Dlab.modes=off,observe,shadow4,apply0,apply1,apply4 \
  --jvm=-Dlab.controls=true --jvm=-Dlab.parity=true --jvm=-Dlab.ticks=160 \
  --jvm=-Dlab.drops=512 --jvm=-Dlab.villagers=16)
echo "$lab"
cat "$lab/chronos-pass.txt"
python3 scripts/chronos_compare.py "$lab" --verify --table
python3 scripts/chronos_compare.py "$lab" --csv replay > "$lab/windows.csv"
python3 scripts/chronos_report.py "$lab/5-apply4-trace.json" "$lab/report.html" \
  --baseline "$lab/0-off-ticks.json"
```

Expect 495 matching rows per candidate with the settings above. These include
100 seeded greenhouse wheat trials starting at age zero, the next RNG value,
a scheduled lamp transition and a nested smoker call during a denied fuel
event. `--verify` also requires two
overlapping worker intervals in different chunks with **both orders used**.
The exact number of overlaps depends on thread scheduling. A single worker
can pass parity but cannot prove overlap. Use `--csv` for a spreadsheet with
per-window counts, cost and throughput. Empty cells mean unavailable.

Set `java17` directly if you use a different JDK location. `--minimal` runs a standalone
Forge isolation case without AuramCore or its companion mods. Use a matching smoke
build that supports `lab.standalone`. Each invocation makes a new temporary
directory. `lab.json` records the pack commit, seed, exact command and SHA-256 of
every staged mod. Full runs retain the pack's Core as `mods/Auram.jar`,
replace the installed Chronos by mod ID with `mods/AuramChronos.jar` and stage
the matching fixture as `mods/chronos-lab.jar`. The smoke run verifies all
three loaded hashes (both Chronos hashes when standalone). Omit `--run` to stage only. The dedicated filter follows the pack's
server list, keeps GuideME for AE2, adds the narrator library for Wet Sand and
excludes four mods that failed dedicated loading: Hold My Items, Soft Imprints,
Portalix and MC2 Interactive Foliage. This is why we also test the full client.

Read `console.log` in the printed directory on failure. A pass marker means the
fixture finished, not that results matched. `--verify` compares every recorded
candidate CSV with off, checks for shadow mismatches, duplicate or late accepted
orders and requires captured overlapping worker results. For a single-thread or
small run use `--compare 0-off.csv 1-apply0.csv` instead. Inspect the first
different row before drawing performance conclusions. For a restart, after the
original dedicated process exits, run:

```sh
restart=$(python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run \
  --world "$lab/world" --jvm="-Dlab.verify=$lab/checkpoint.txt")
cat "$restart/chronos-pass.txt"
```

Use the same dedicated variant both times. This explicitly marks the first smoker
dirty before normal shutdown and verifies its saved burn, progress, duration,
inventory and recipe uses before the first simulation tick with Chronos off.
Use the test save only. The fixture changes blocks, spawns entities and sets
temporary region tickets in the disposable world. It loads a 3×3 chunk square
at each base before spawning probes. The production scheduler does none of that.

**Keep empty dedicated runs short.** The pack's LimitedChunks limit is five
minutes without players. It can remove the fixture tickets even while the world
is ticking. Keep `(warmup + ticks) × phases` below 5,400 and allow for setup and
generation. A lost villager or drop fails the run. Do not increase this limit or
disable mods to get a pass. Use the offline integrated player for a long soak.

For full client acceptance, the macOS harness uses the cached AuramLauncherDev
runtime and assets and copies the pack to a fresh game directory. It launches
offline with a hidden client. Do not pass a multiplayer address.

```sh
client=$(mktemp -d)/client
(cd "$pack" && python3 scripts/chronos_client.py --run \
  --java "$java17" --jar "$jar" --smoke-jar "$smoke" --output "$client" --timeout 1200 \
  --property lab.modes=off,observe,shadow4,apply0,apply1,apply4 \
  --property lab.parity=true --property lab.controls=true --property lab.ticks=160 \
  --property lab.drops=512 --property lab.villagers=16 \
  --property lab.disturb=true --property lab.switch=true)
cat "$client/run.json"
python3 scripts/chronos_compare.py "$client/minecraft" --verify
```

For an interaction run, use a new output directory, keep the client launch
arguments through `--timeout`, and replace the `--property` lines with:

```sh
  --property lab.modes=off,apply4,apply4,off --property lab.interact=true \
  --property lab.warmup=200 --property lab.ticks=800 --property lab.mixedInterval=200 \
  --property lab.capture=4096 --property lab.drops=256 --property lab.villagers=12 \
  --property lab.machines=10
```

Run `python3 scripts/chronos_compare.py "$client/minecraft" --verify-visits --table`.
`interactions.json` records use-to-menu times in nanoseconds on the client,
including client tick scheduling. `--verify-visits` checks the travel schedule,
nearby player count and every scheduled request in order. It rejects missing,
extra, mislabelled, `not-ready` or `timeout` receipts. `Lookup` measures a
server-side block entity and output-slot read, not the time a player waits
for the menu.

## Drive it manually

Omit `--smoke` and `--run` to stage a clean interactive dedicated test, then run
`(cd "$lab" && "$java17" -Xms2G -Xmx12G @lab.args nogui)` in that new directory.
It binds loopback on a random port with online mode disabled. Never expose it.
Use the server console without the slash, or an operator with permission level 2.
In a throwaway flat creative world, put a villager and at least 32 separate full
carrot stacks within sight in each of two loaded chunks. Give the villagers AI
and prevent pickup (for example, use `PickupDelay:32767s` on the drops). Avoid
other nearby drops. Add a daylight detector and a powered hopper in a loaded
chunk. Moving villagers can cause legitimate misses. The scripted fixture is
more reproducible.

```text
/chronos observe
/chronos apply items
/chronos workers 4
/chronos capture 8192
/chronos status
/chronos inspect 20 0
/chronos export
```

Allow a few seconds of play before inspection. Move a drop between scans.
Use actual chunk coordinates in the current dimension. Poll `/chronos status`
until it says `Saved`, then run `python3 scripts/chronos_report.py INPUT.json OUTPUT.html`
on the exported file. A capture is the first N calls, not a rolling buffer.
The table shows settled eligible calls. Worker bars appear at submission and
inherit the decision made later. The timeline spans recorded operations only,
not all game work. A cached reuse has no second worker bar. Overlap totals exclude
shadow, same-worker, same-chunk, discarded and unobserved jobs. Elapsed overlap
does not measure speedup. Exports contain chunk locations, dimensions, counters
and session-local IDs, not player names or inventory NBT. Treat locations as private.

`off`, `observe`, `shadow` and `apply` accept an optional `items`, `living`,
`detector`, `hopper`, `furnace`, `smoker`, `ground`, `poi`, `pickup`, `bottles`,
`forage`, `explorer` or `survey` (newer source builds only). Without a
site the active modes leave `ground` through `survey` unchanged. Bare
`off` clears every site.
`workers 0` selects synchronous computation, `1` through `32` set pool size.
`jobs 1` through `jobs 4096` set the maximum number of held predictions
across the lane, not the thread count. The default is 256. Changing workers,
capture or resetting statistics keeps this limit. Bare `/chronos off`
discards it. The byte, copy and per-area limits still apply.
`capture 0` means counters only; maximum 65,536. Select a mode before changing
workers, jobs or capture. Each configuration change or `reset` clears statistics,
invalidates predictions and begins a fresh session. Export first. `/chronos off`
retires all work without waiting. There is no outstanding machine debt or new
save format. Restart also defaults to off. For complete rollback, stop the copy
and restore the original jar. No launcher update or public release is needed.

## Ground navigation

Read the [coverage and performance decision](CHRONOS_GROUND.md) before experimenting.

Build both jars from AuramChronos using the paired replay instructions.
The published first-pass jar does not include `ground`. In a **disposable**
Overworld, use adult AI villagers walking on smooth stone through a simple
detour. The pack replaces ordinary stone with a modded block. Closed gates,
other materials and chunk borders help show what stays native. No paths run
on workers. The only replacement is an ordered neighbor hazard scan inside
an already requested search.

```text
/chronos observe ground
/chronos capture 8192
/chronos status
/chronos export
/chronos shadow ground
/chronos ground-memo true
/chronos workers 4
/chronos capture 8192
/chronos apply ground
/chronos workers 0
/chronos ground-memo false
/chronos ground-memo true
/chronos workers 4
/chronos capture 32768
/chronos inspect 20 0
/chronos export
/chronos status
/chronos off ground
/chronos off
```

Pause between configurations to let villagers walk. Export **before** each
change and wait for `Saved`. Use the actual chunk for `inspect`. Observe runs
the native census. Shadow compares but never replaces. In current source,
ground scans the requested prefix on the server thread at **any** worker
count unless you select a table experiment. `ground-memo true` builds whole
tables inline at zero workers and on the shared pool at positive counts.
`ground-burst true` is a separate [hot tile experiment](#same-tick-demand).
Use `/chronos off` to clear both. In the bundled 1.0.0 release, a positive
worker count alone could select tables. The `site=ground` lab still explicitly
selects them for `shadow4`, `apply2` and other positive-worker non-burst arms
so the historical recipes test the same algorithms.

Open [the small offline example](chronos-ground-example.html). **Used pair**
alternates between two jobs. The selector shows submit request, revisions,
worker times, retirement and consumer slots. **After edit** follows an edited
tile through a native miss and later replacement. The map counts covered
decisions over requested decisions, not unique cells. The excerpt keeps a
sample of slots; use the original JSON for proof. A dash means unproven,
including incomplete captures. A shadow match is never an applied pair.

For a repeatable integrated run, use the shell variables from the paired
recipe. The following Bash helper takes a fresh output name and JVM property
values. The hidden macOS harness copies a stopped save, not a live instance.

```bash
series=$(mktemp -d)
client_run() {
  local name=$1; shift
  local args=()
  if [[ -n ${world:-} ]]; then args+=(--world "$world"); fi
  if [[ -n ${cores:-} ]]; then args+=(--processors "$cores"); fi
  if [[ -n ${heap:-} ]]; then args+=(--xmx "$heap"); fi
  for setting in "$@"; do args+=(--property "lab.$setting"); done
  (cd "$pack" && python3 scripts/chronos_client.py --run \
    --java "$java17" --jar "$jar" --smoke-jar "$smoke" --output "$series/$name" \
    --timeout 1200 "${args[@]}")
}
unset world cores heap
client_run seed areas=0 villagers=0 drops=0 machines=0 ticks=80 modes=off
world="$series/seed/minecraft/saves/auram-world-startup-smoke"
base=(areas=2 walkers=20 change=100 edits=160 villagers=0 drops=0 machines=0 \
  ticks=400 warmup=160 site=ground)
client_run proof "${base[@]}" modes=shadow4,apply4,apply2 capture=32768 \
  groundReplay=true routes=true switch=true
lab="$series/proof/minecraft"
python3 scripts/chronos_compare.py "$lab" --verify-ground --verify-routes
python3 scripts/chronos_report.py "$lab/1-apply4-trace.json" "$series/ground.html"
client_run blockA "${base[@]}" capture=0 modes=off,apply0,memo,apply4,off
client_run blockB "${base[@]}" capture=0 modes=apply4,memo,apply0,off,apply4
client_run blockC "${base[@]}" capture=0 modes=memo,off,apply4,apply0,memo
for name in blockA blockB blockC; do
  python3 scripts/chronos_compare.py "$series/$name/minecraft" --csv "$name" > "$series/$name.csv"
done
```

Inspect `run.json`, `minecraft/chronos-loaded.json` and the final save lines in
`console.log`. `--processors 4` sets the JVM processor count, not CPU affinity.
`walkers` is per base. `change` assigns a walk memory every N ticks (zero
leaves the brain alone). `edits` toggles the gate; zero leaves it open.
`spacing` defaults to 64 blocks for walkers. `routes` uses separate scripted
probes before the natural windows. `groundReplay` compares 3,136 native
decisions. Do not combine route setup with `controls`. A dedicated server
without a nearby player can suppress AI. Use the integrated player for demand.

`--verify-routes` compares ordered path fields, memory observations and RNG,
and checks that direct edits and unsupported cells really fell back.
`--verify-ground` requires attributable applications from `MoveToTargetSink`,
not merely completed jobs. It rejects missing slots, stale revisions, reused
execution IDs, unconsumed pairs and truncated proof. `capture=0` is for costs,
not overlap. The smoke-only `-requests.json` follows the same walkers in stock
and off. The first 100 measured ticks are cold, the rest steady. Both include
any scheduled edits. A request may be withheld or return a partial path;
only `arrivals` counts walking to the assigned target.

### Inspect navigation bursts

With `site=ground` and a positive capture size, the inspector keeps the 16 ticks
with the most wall time inside outer navigation requests, even after the span
buffer fills. It keeps up to 128 longest requests per tick. These are **not**
necessarily the slowest whole ticks. In `observe` the inner timers cover
classification, collisions and adjacent scans. They overlap. For `apply` and
`shadow`, inspect the validation time, fallback counts and related jobs instead.
The lab joins server tick IDs to whole-tick elapsed samples and the Forge
start/end CPU interval. A production export without lab samples still shows
request costs. A pause with little owner CPU is not evidence of expensive AI.

```bash
client_run shuttle "${base[@]}" shuttle=true edits=100 ticks=600 warmup=200 \
  modes=off,observe,apply4,apply0,memo,off capture=32768
lab="$series/shuttle/minecraft"
python3 scripts/chronos_compare.py "$lab" --csv shuttle > "$series/shuttle.csv"
python3 scripts/chronos_report.py "$lab/1-observe-trace.json" "$series/bursts.html" \
  --series "$series/shuttle.csv"
```

Choose a tick, then a request to follow its mob and chunk. Repeat `--series`
with separate CSV files to compare independent runs. Use `capture=0` windows
for timing conclusions, not the example's observer and proof windows. The
CSV keeps scheduled chunk requests and teleports in the full totals and also
shows tails excluding just those scheduled ticks. Follow-on work may remain.

`shuttle=true` assigns shorter opposing walks. The brain still chooses whether
to pursue them. `-goals.json` records each assignment until arrival within one
block, replacement (timeout), or window end (unfinished). `--verify-goals`
requires exact outcomes **and latency** by base, walker and assignment tick
across windows. Use this strict check for identical schedules, not to discard
unfavorable natural AI windows. Compare active walker ticks too, especially
when the player leaves the dimension.

### Same-tick demand

Open the [recorded run](chronos-burst-example.html) locally. Select a slow
tick, then a request and a linked job. Compare its queue delay and consumed
slots with the total owner cost in **Whole windows**. The [decision record](CHRONOS_BURSTS.md)
explains why a successful prediction is not necessarily a faster tick.

Use the same `client_run` function and stopped `world` as in the ground
recipe. Run these commands **serially**. Each launch copies the same seed.
The scripted suite and live proof run together, separately from timings.

```bash
shuttle=(areas=2 walkers=20 change=50 edits=50 shuttle=true villagers=0 drops=0 machines=0 site=ground)
client_run burst-proof "${shuttle[@]}" ticks=320 warmup=120 capture=65536 \
  modes=off,burstshadow4,burst4,burst0 routes=true callbacks=true groundReplay=true
lab="$series/burst-proof/minecraft"
python3 scripts/chronos_compare.py "$lab" --verify-burst
timed=("${shuttle[@]}" ticks=500 warmup=120 capture=0)
client_run A "${timed[@]}" modes=off,apply0,burst0,burst4,off,memo,burst4,burst0,apply0
client_run B "${timed[@]}" modes=off,burst4,apply0,burst0,memo,off,burst0,apply0,burst4
client_run C "${timed[@]}" modes=off,burst0,burst4,apply0,off,memo,apply0,burst4,burst0
client_run native "${timed[@]}" modes=stock,stock,stock,stock
for block in A B C native; do
  python3 scripts/chronos_compare.py "$series/$block/minecraft" --csv "$block" > "$series/$block.csv"
done
{ head -n 1 "$series/A.csv"; for block in A B C; do tail -n +2 "$series/$block.csv"; done; } > "$series/blocks.csv"
python3 scripts/chronos_compare.py "$series/blocks.csv" --paired apply0 burst0
python3 scripts/chronos_compare.py "$series/blocks.csv" --paired burst0 burst4
python3 scripts/chronos_report.py "$lab/2-burst4-trace.json" "$series/burst.html" \
  --baseline "$lab/0-off-ticks.json" --excerpt --series "$series/blocks.csv" \
  --series "$series/native.csv" --paired apply0 burst0 --paired burst0 burst4
```

`burst0` extends `apply0` to eligible seams. `burst4` also stages hot
interiors for later requests. `burstshadow4` always uses the game's decision.
For a manual run, start with `/chronos off`, then `/chronos shadow ground`,
`/chronos workers 4`, `/chronos ground-burst true` and `/chronos capture 65536`.
Let villagers walk. Export before switching to `/chronos apply ground`.
Set `/chronos workers 0` for inline. `/chronos ground-burst false` restores
the prefix scan unless memo is enabled. `/chronos off` retires the entire session. `reset`
alone clears history but preserves enabled sites and strategies.

`--verify-burst` checks ordered routes and requires real AI to consume work
submitted that tick, plus reuse and overlapping accepted cross-chunk work.
Inspect shadow outcomes too. Do not use a truncated capture as proof.

The first window of each timed JVM measures cold behavior. Keep it in the
CSV but out of warmed comparisons. Each other window resets walkers, gate,
goals and runtime after warm-up. `closing` marks the actual close operation,
not an outlier selected by duration. Pool those rows within each mode **per
launch** before taking medians. `Closure owner` is median owner CPU in the
probe, `Closure ms` median server elapsed time, `Closure perCall` aggregate
walker CPU divided by requests, all in milliseconds. `Interval owner ms`
uses consecutive starts (excludes the first sample); it includes work outside
the probe. `Nearby ticks` counts samples with a player within 80 blocks of at
least one village. Compare calls, partial paths, active ticks, arrivals and
latency before interpreting any difference. `--paired` reads just the matched
launch CSV, not mixed control scenarios. It reports baseline minus candidate
in ms (positive favors the candidate), pooling `[owner, elapsed, walker CPU]`
triples in nanoseconds. Drift is the range of window medians within one JVM.
It does not decide equivalence or declare a winner.

Try either `--paired` comparison on the [recorded launches](chronos-burst-blocks.csv)
without running the game. The report uses the **first** `--series` file for `--paired`.
Give every launch a unique `Run` label. Add independent controls as later
files so they remain visible without implying a match. Select a run in
**Paired runs** to inspect its full windows, including window 0. A missing
repeat in any launch leaves the overall drift unavailable.

### Whole path search notice

Use `client_run` and the stopped `world` from [ground navigation](#ground-navigation).
Run the shuttle and ordinary AI separately. Keep `searchDemand` off for
performance comparisons. It samples each observed walker twice per tick
and copies every returned path on the server thread.

```bash
heap=20G
notice=(site=poi areas=2 machines=0 villagers=0 drops=0 warmup=120 capture=0 searchDemand=true)
client_run shuttle-notice "${notice[@]}" walkers=20 change=50 edits=50 shuttle=true \
  ticks=400 modes=off,indexed,indexed
client_run ordinary-notice "${notice[@]}" walkers=8 change=0 edits=0 workstations=true \
  ticks=600 modes=off,indexed
for run in shuttle-notice ordinary-notice; do
  python3 -B scripts/chronos_search.py "$series/$run/minecraft" > "$series/$run.json"
done
```

`*-searches.json` records actual outer `PathFinder.findPath` calls, not
every navigation request. Forge START precedes the server counter increment.
The scorer adds one to the recorded START counter to join the END tick and
checks that searches do not outnumber outer navigation requests there.
`previousWalk` matches the prior END destination and origin with no scripted
gate edit. `currentWalk` tests the signal after fixture inputs. `changedWalk`
also requires a previous observation with a different or absent destination.
`1ms` counts a measured wall-clock gap, not guaranteed worker time. The
server can spend much of that gap answering earlier searches.

`flatStart` requires the exact walk evaluator, a grounded mob, a single goal
and a path starting at the mob's block. It says nothing about the rest of
the terrain. `repeated` counts earlier matching origin, goal, search limits
and gate revision within the window, even across villagers. Neither proves
that a path can be reused. See [results and limits](CHRONOS_WORKSHOP.md#whole-path-searches).

### Where a slow tick went

Run the same [hidden client helper](#ground-navigation) with a stopped seed.
This puts working machines above two villages. The villagers choose their
own destinations. No gate closes and no script writes a walk target.

```bash
heap=20G
client_run stages site=poi stationary=true areas=2 machines=0 villagers=0 drops=0 \
  walkers=20 workstations=true change=0 edits=0 workshop=16 \
  rows=OPEN,LOCKED,BLOCKED,FEEDING,BOTTLES,BREW,SMOKE,CAMPFIRE,RACK \
  stagger=true capture=0 warmup=140 ticks=480 searchDemand=true \
  modes=off,indexed,indexed,indexed,indexed,off stageWindows=0,2,3,5
python3 -B scripts/chronos_search.py "$series/stages/minecraft" > "$series/stages.json"
```

`stageWindows` selects zero-based windows in the smoke jar. Omit it to
turn the timers off. Compare windows 2 and 3 with 1 and 4 for a check on
timer cost. They all use the same search probes and mixins. This is a
diagnostic run, not a speed comparison.

`stages.slowest` lists the five longest vanilla ticks and every tick over
50 ms. `all` and `over25` report mean milliseconds per tick in each group.
The server thread times the chunk cache, entity list and block entity loop
across dimensions. `otherEntities` excludes the time in `villagerBrains`.
`outside` is the rest of the lab interval, **not** the difference from
the vanilla tick timer. Searches and POI collection overlap these categories.
Do not add them to the total.

The first tick includes the fixture reset in `fullMs`. The lab clock starts
after reset and runs through the lab's Forge END listener. Minecraft stores
its elapsed time before Forge END. A gap between those clocks is not proof
of a slow callback. Compare CPU, elapsed time and GC on the same server tick.

`multiTarget` groups searches by the number of destinations in every window,
including timer controls. `repeatedPartial` counts partial searches matching
an earlier partial on origin, unordered destinations, limits and gate revision.
It ignores the mob and its state. It cannot prove that a route is reusable.
See [the mixed village results](CHRONOS_WORKSHOP.md#mixed-village-tick-costs).

### Predict the next villager search

Can the scheduler see a real search before it is due? Run the mixed village
with no scripted destinations, then repeat with gates changing every 80 ticks.
Use the [hidden client helper](#ground-navigation) and a stopped seed.

```bash
heap=20G
for edits in 0 80; do
  client_run "retry$edits" site=poi stationary=true areas=2 machines=0 villagers=0 drops=0 \
    walkers=20 workstations=true change=0 edits=$edits workshop=16 \
    rows=OPEN,LOCKED,BLOCKED,FEEDING,BOTTLES,BREW,SMOKE,CAMPFIRE,RACK \
    stagger=true capture=0 warmup=140 ticks=480 searchDemand=true poiDeadlines=true \
    modes=off,indexed,indexed,off stageWindows=0,1,2,3
  python3 -B scripts/chronos_search.py "$series/retry$edits/minecraft" > "$series/retry$edits.json"
done
```

The smoke jar observes the positions passed to the original `AcquirePoi`
retry filter, including rejected positions. It never calls that filter twice:
it can draw random numbers. After a five-target partial search, the probe
reads the next scan time and checks each retry marker at that time without
marking an attempt. It keeps the five closest available positions in stable
distance order. A scan over 512 candidates produces no forecast.

`deadlines` counts a forecast only against the next scan using that same
behavior's retry map. `pastWindow` ends after measurement. `unused` had a
deadline in the window but no corresponding single search. The other reasons
report the first difference in tick, scripted gate revision, origin, unordered
targets or search context. A `candidate` also needs the same limits and two
grounded starts at the recorded origin with the normal walk evaluator.

`candidateCpuMsPerTick` is the **existing** CPU time in those whole searches
divided by all measured ticks. It is not a speedup. No worker receives a
world, a retry map or a path. Matching destinations does not validate the
terrain, the order of tied goals or the effects of mod hooks.

### Compare a whole route

Use a source build with `shadow routes`. Run the [retry recipe](#predict-the-next-villager-search)
with fresh output names and make these substitutions for `modes`:

| Trial | `edits` | `modes` |
|---|---:|---|
| `auto` | 0 | `indexed,routeshadow1,routeshadow2,indexed` |
| `gates` | 80 | `indexed,routeshadow4,routeshadow1,routeshadow0` |

```bash
for trial in auto gates; do
  python3 -B scripts/chronos_search.py "$series/$trial/minecraft" > "$series/$trial.json"
  jq '.windows | map_values(.routeShadow // "indexed control")' "$series/$trial.json"
done
```

For an interactive check in a disposable world, run `/chronos off`,
`/chronos apply ground`, `/chronos apply poi`, `/chronos shadow routes`
and `/chronos workers 1`. Use `/chronos export` to inspect the counters.
Use `/chronos off routes` to stop predicting paths or `/chronos off` to
disable all sites. There is no `apply routes` command.

Check `outcomes` first. `cold` means there was no notice for that use.
`not-submitted` means the notice had no ticket. `terrain` rejects a change
since preparation. Investigate every `mismatch-*` before using a prediction.
`workers` counts matches by thread. Zero workers runs the same prediction
on the server thread, including the cost of predicting ahead. It is not
the cheapest synchronous implementation. All answers count as unused CPU
because vanilla still runs once. See [results and limits](CHRONOS_WORKSHOP.md#whole-route-comparison).

### Check individual search expansions

Can a search use prepared results in open space and still call the native
evaluator at steps and walls? Use a source-built smoke jar with `floorProbe`.
Keep the composters. Removing them changes the searches the villagers request.

```bash
heap=20G
client_run moving site=poi stationary=true areas=2 machines=0 villagers=0 drops=0 \
  walkers=20 workstations=true change=0 edits=80 workshop=16 \
  rows=OPEN,LOCKED,BLOCKED,FEEDING,BOTTLES,BREW,SMOKE,CAMPFIRE,RACK \
  stagger=true capture=0 warmup=140 ticks=480 searchDemand=true poiDeadlines=true \
  floorProbe=true modes=indexed,routeshadow1,indexed stageWindows=0,1,2
python3 -B scripts/chronos_search.py "$series/moving/minecraft" > "$series/moving.json"
jq '.windows | map_values({floor, candidate: .deadlines.candidateFloor})' "$series/moving.json"
```

`floor` counts every five-target search using the exact walk evaluator.
`candidateFloor` counts only the subset that matched a prior retry notice,
including gate revision. This is not a count of worker answers. `mixed`
means the same search visited both clear and unsupported neighborhoods.
`context` rejects the wrong dimensions, center node or region. `edge` includes
unavailable terrain and anything other than a 5 by 5 smooth stone floor with
three blocks of air. `conflict` rejects incompatible cached state. The probe
reads only chunks already present in the search region. It never asks the
world to load one.

On clear ground the probe predicts which of eight neighbors are already
closed. It checks the native output count, order, node identity, coordinates,
cost, closed flags and cached path types, including omitted nodes. A mismatch
records the first difference. `closed` counts individual nodes. `crossChunk`
counts clear neighborhoods spanning a chunk boundary.

All times are elapsed milliseconds divided by **all** measured ticks.
`screen` includes rejected checks. `clear` and `other` time native expansions
separately. `compare` times the checks after a clear expansion. The probe
does not measure a speedup or prove that callbacks can be skipped. Set
`floorProbe=false` in a fresh output directory for a control.

### Phase 3 navigation controls

Use the same shell and build as **Same-tick demand**. The one-area sweep
changes the JVM processor count, not CPU affinity. `capture=0` disables
span recording, not the smoke harness or operation counters. Use different
output names for retries. Keep a failed run's log.

```bash
common=(villagers=0 drops=0 site=ground capture=0)
cores=4 client_run fast-limited "${common[@]}" areas=1 walkers=32 change=100 edits=0 \
  machines=0 ticks=400 warmup=160 modes=off,apply0,burst4,burst2,burst1,burst0,memo,off
client_run fast-edited "${common[@]}" areas=2 walkers=20 change=100 edits=160 \
  machines=0 ticks=400 warmup=160 modes=off,off,burst0,apply0,burst4,apply4,burst0,off
client_run fast-overhead "${shuttle[@]}" capture=0 ticks=400 warmup=120 \
  modes=off,off,observe,burstshadow4,burst4,burstshadow4,observe,off
client_run fast-mixed "${common[@]}" areas=2 walkers=12 change=100 edits=80 \
  machines=10 ticks=680 warmup=160 interact=true mixedInterval=200 modes=off,apply0,burst4,burst0,off
client_run fast-soak "${common[@]}" areas=1 walkers=4 change=0 edits=0 machines=0 \
  ticks=1000 warmup=120 modes=off,burst4,burst0,apply0,off,burst4 retained=true switch=true
```

Follow the legacy and dedicated recipes below. For the Phase 3 minimal
reload use `--jvm=-Dlab.modes=apply4,burst4`. Inspect the accompanying
`*-work.json`, `*-goals.json`, `interactions.json` when present, and the
`Without scheduled travel/generation` columns. The latter remove **only**
explicitly scheduled ticks. Loading and GC can continue on later ticks.

### Villager points of interest

Use a fresh AuramChronos and smoke build. This site does **not** need workers. On a
disposable world with active villagers, use `/chronos off`, `/chronos shadow poi`,
then `/chronos capture 65536`. Let villagers search for jobs. Check
`/chronos status`, run `/chronos export` and wait for `Saved` before
changing modes. If `unsafe=true`, stop and keep the capture. Repeat with
`/chronos apply poi` to skip proven empty columns. `/chronos off poi` removes
the index, `/chronos off` clears all sites. Reconfiguration discards history.
No save conversion or catch-up is necessary. See the [read contract](CHRONOS_PORTING.md#skip-proven-empty-poi-columns).

Use `client_run`, `series` and the same stopped `world` from the ground recipe.
Start with real composters and the separate ordered callback replay. Keep
both out of the original timed shuttle. Do not pool proof with timing rows.

```bash
poi=(villagers=0 drops=0 site=poi areas=2 walkers=20 change=50 edits=50 shuttle=true machines=0 warmup=120)
heap=20G client_run known-live "${poi[@]}" ticks=360 capture=65536 modes=off,observe,shadow,apply,lazy,indexed \
  poiReplay=true workstations=true switch=true
python3 scripts/chronos_compare.py "$series/known-live/minecraft" --verify-poi
timed=("${poi[@]}" ticks=300 capture=0)
client_run known-A "${timed[@]}" modes=off,off,ground,indexed,off,off,indexed,ground,off,ground,indexed,indexed,ground,off
client_run known-B "${timed[@]}" modes=off,off,indexed,off,ground,ground,off,indexed,ground,indexed,off,off,indexed,ground
client_run known-C "${timed[@]}" modes=off,off,off,indexed,ground,ground,indexed,off,indexed,ground,off,off,ground,indexed
client_run known-D "${timed[@]}" modes=off,off,off,ground,indexed,indexed,ground,off,ground,indexed,off,off,indexed,ground
client_run known-E "${timed[@]}" modes=off,off,ground,indexed,off,off,indexed,ground,indexed,off,ground,ground,off,indexed
client_run known-F "${timed[@]}" modes=off,off,indexed,ground,off,off,ground,indexed,off,indexed,ground,ground,indexed,off
for block in known-{A..F}; do
  python3 scripts/chronos_compare.py "$series/$block/minecraft" --csv "$block" > "$series/$block.csv"
done
{ head -n 1 "$series/known-A.csv"; for block in known-{A..F}; do tail -n +2 "$series/$block.csv"; done; } > "$series/poi.csv"
python3 scripts/chronos_compare.py "$series/poi.csv" --paired-owner ground indexed
python3 scripts/chronos_compare.py "$series/poi.csv" --paired-owner off indexed
```

With `site=poi`, `ground` is Phase 2 lazy navigation alone. `lazy` adds POI
observation, `indexed` adds POI apply instead. `observe`, `shadow` and `apply`
alone leave ground off. Use `lazy` in place of `ground` in the orders above
to measure native terminal collection cost. A blank counter is not a zero.
`Walker POI` columns come from a separate smoke probe wrapping collection for
the assigned villagers even with Chronos off. `POI` columns cover all eligible
villagers while the site is active. These intervals overlap. Do not add them.
`--verify-poi` needs the two replay files and complete live shadow and apply
traces. It checks slots, 81 columns per query, skip counts, invalidations,
span times and absence of worker claims. The smoke mod itself compares ordered
results and callbacks. Check `results` in the live traces for populated demand.

For the 300-tick run `--paired-owner` excludes two initial cold off windows per launch. It checks
the reversed orders and exposure, averages four equal windows per mode, then
reports baseline minus candidate in owner ms/tick. Drift is the absolute
difference between the first and second pair of repeats. Inspect interval
CPU, completed work and tails too. This command does not decide profitability.

For the longer populated trial, repeat the six orders with `ticks=400`
and `workstations=true stationary=true`, inserting the same six priming windows after the
two cold off windows. The comparison requires that exact prefix and excludes
all eight windows. Keep all 20 rows in the CSV for each launch. The smoke
fixture builds a glass booth midway between the villages before warm-up.
It checks the player's block every step and records `stationary` in each
work receipt. This option is for stationary runs only, not travel.

```bash
for block in {A..F}; do
  order=$(python3 - "$series/known-$block.csv" <<'PY'
import csv, sys
with open(sys.argv[1], newline='') as stream:
    windows = [row['Window'].split('-', 1) for row in csv.DictReader(stream)]
print(','.join(mode for index, mode in sorted(windows, key=lambda pair: int(pair[0])) if int(index) >= 2))
PY
  )
  name=known-stand$block
  client_run "$name" "${poi[@]}" ticks=400 capture=0 workstations=true stationary=true \
    modes="off,off,off,ground,indexed,indexed,ground,off,$order"
  python3 scripts/chronos_compare.py "$series/$name/minecraft" --csv "$name" > "$series/$name.csv"
done
{ head -n 1 "$series/known-standA.csv"; for block in known-stand{A..F}; do tail -n +2 "$series/$block.csv"; done; } > "$series/jobs.csv"
python3 scripts/chronos_compare.py "$series/jobs.csv" --paired-owner ground indexed
python3 scripts/chronos_compare.py "$series/jobs.csv" --paired-owner off indexed
```

Use the [empty](chronos-poi-blocks.csv) or [populated](chronos-poi-jobs.csv)
CSV with `--paired-owner` to inspect the comparison without a new launch.
The CSV has per-window tails. To reproduce the pooled tails after your own
populated run, use the raw samples, not averages of window percentiles:

```bash
python3 - "$series" <<'PY'
import csv, json, math, sys
from collections import defaultdict
from pathlib import Path

root = Path(sys.argv[1])
times, arrivals = defaultdict(list), defaultdict(list)
with (root / 'jobs.csv').open(newline='') as stream:
    for row in csv.DictReader(stream):
        index, mode = row['Window'].split('-', 1)
        if int(index) < 8:
            continue
        prefix = root / row['Run'] / 'minecraft' / row['Window']
        ticks = json.loads(Path(f'{prefix}-ticks.json').read_text())
        groups = json.loads(Path(f'{prefix}-goals.json').read_text())
        times[mode].extend(tick['vanillaTickNanos'] / 1e6 for tick in ticks)
        arrivals[mode].extend(goal['ended'] - goal['assigned'] for group in groups
                              for goal in group if goal['result'] == 'arrived')
for mode, samples in times.items():
    samples.sort()
    latencies = sorted(arrivals[mode])
    print(mode, len(samples), 'ticks; p50/95/99/99.9/max ms:',
          *(samples[math.ceil(len(samples) * rank / 100) - 1] for rank in (50, 95, 99, 99.9, 100)),
          'arrivals:', len(latencies), 'p95 ticks:',
          latencies[math.ceil(.95 * len(latencies)) - 1] if latencies else None)
PY
```

For an offline report, put the POI blocks **last**. `--paired-owner` reads
that file, not the controls. `lab` here is the burst proof's `minecraft` directory.

```bash
python3 scripts/chronos_report.py "$lab/2-burst4-trace.json" "$series/example.html" \
  --baseline "$lab/0-off-ticks.json" --excerpt --series docs/chronos-burst-blocks.csv \
  --series docs/chronos-burst-controls.csv --series docs/chronos-poi-pilot.csv \
  --series docs/chronos-poi-blocks.csv --series docs/chronos-poi-jobs.csv \
  --paired apply0 burst0 --paired burst0 burst4 \
  --paired-owner ground indexed --paired-owner off indexed
```

Run the controls separately. Give the client extra heap only on switch tests
to accommodate a second renderer. Use the `server_run` function from the
next section for the small dedicated replay with a live resource reload.

```bash
common=(villagers=0 drops=0 site=poi capture=0)
cores=4 heap=20G client_run known-limited "${common[@]}" areas=1 walkers=32 change=100 edits=0 \
  machines=0 warmup=160 ticks=400 modes=off,lazy,indexed,indexed,lazy,apply switch=true retained=true
client_run known-idle "${common[@]}" areas=1 walkers=0 machines=0 warmup=100 ticks=300 \
  modes=off,off,apply,apply,off,apply,off,off,apply
client_run known-mixed "${common[@]}" areas=2 walkers=12 change=100 edits=80 machines=10 \
  warmup=160 ticks=680 interact=true mixedInterval=200 modes=off,ground,indexed,apply,off
flags=()
for setting in "${poi[@]}" ticks=320 capture=65536 modes=off,shadow,apply poiReplay=true reload=true workstations=true; do
  flags+=(--jvm="-Dlab.$setting")
done
mini=$(server_run --minimal "${flags[@]}")
python3 scripts/chronos_compare.py "$mini" --verify-poi
```

### Ground controls

Run these serially after the Bash recipe, with the same `world`. In the split
lab `stock` bypasses the Chronos control API but still loads its mixins. It
cannot measure the cost of installing them. To reproduce the historical
[pre-ground control](CHRONOS_GROUND.md#artifacts), use the original pack
runner and Core artifacts together, not the new smoke jar.

```bash
client_run stock-client \
  "${base[@]}" capture=0 modes=stock,stock,stock,stock
cores=4 client_run limited areas=1 walkers=32 change=100 edits=0 villagers=0 \
  drops=0 machines=0 ticks=400 warmup=160 site=ground capture=0 \
  modes=off,observe,shadow4,apply0,memo,apply1,apply2,apply4,off
client_run travel areas=2 walkers=12 change=100 edits=80 villagers=0 drops=0 \
  machines=10 ticks=680 warmup=160 site=ground capture=0 modes=off,apply4,apply0,off \
  interact=true mixedInterval=200
client_run soak areas=1 walkers=4 change=0 edits=0 villagers=0 drops=0 machines=0 \
  ticks=1000 warmup=120 site=ground capture=0 modes=off,apply4,off,apply4 retained=true switch=true
client_run legacy modes=off,observe,shadow4,apply0,apply1,apply4 parity=true \
  controls=true ticks=160 drops=512 villagers=16 disturb=true switch=true
python3 scripts/chronos_compare.py "$series/legacy/minecraft" --verify
client_run callbacks areas=2 walkers=20 change=100 edits=0 villagers=0 drops=0 \
  machines=0 ticks=400 warmup=160 site=ground capture=0 routes=true callbacks=true \
  modes=off,off,apply0,apply4,memo,apply0,memo,off,apply4,memo,apply4,apply0,off,apply4,off,memo,apply0
python3 scripts/chronos_compare.py "$series/callbacks/minecraft" --verify-routes
```

Use `--property lab.callbacks=true` only with `routes=true` and Adapt
installed. The scripted test cancels one outer request and runs another
villager's request inside the event. The subsequent no-edit windows discard
the first off window for analysis, then rotate each mode through each slot
once. Do not treat four groups in one JVM as independent launches.

For dedicated checks, omit `--minimal` only on the short server replay.
Use a fresh minimal seed, **not** an integrated save. `lab.reload` requests
a real resource reload at the midpoint. Keep it out of timing comparisons.

```bash
server_run() {
  python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run --timeout 540 "$@"
}
seed=$(server_run --minimal --jvm=-Dlab.areas=0 --jvm=-Dlab.villagers=0 \
  --jvm=-Dlab.drops=0 --jvm=-Dlab.machines=0 --jvm=-Dlab.ticks=40 --jvm=-Dlab.modes=off)
reload=$(server_run --minimal --world "$seed/world" --jvm=-Dlab.areas=2 \
  --jvm=-Dlab.walkers=20 --jvm=-Dlab.change=60 --jvm=-Dlab.edits=0 --jvm=-Dlab.villagers=0 \
  --jvm=-Dlab.drops=0 --jvm=-Dlab.machines=0 --jvm=-Dlab.ticks=320 --jvm=-Dlab.warmup=100 \
  --jvm=-Dlab.modes=apply4 --jvm=-Dlab.site=ground --jvm=-Dlab.capture=32768 --jvm=-Dlab.reload=true)
python3 scripts/chronos_compare.py "$reload" --verify-ground
short=$(server_run --jvm=-Dlab.areas=1 --jvm=-Dlab.villagers=0 --jvm=-Dlab.drops=0 \
  --jvm=-Dlab.machines=0 --jvm=-Dlab.ticks=80 --jvm=-Dlab.modes=off \
  --jvm=-Dlab.groundReplay=true --jvm=-Dlab.routes=true)
python3 scripts/chronos_compare.py "$short" --verify-routes
```

For the disturbed minimal regression, add `--minimal --jvm=-Dlab.disturb=true`
to the paired replay and `--minimal` to its checkpoint restart. For every
server run, check `lab.json`, `chronos-loaded.json`, the pass file, the final
save message and process exit. A pass file alone does not prove shutdown.

## Mixed workshop replay

Use the paired replay's jar variables. First check that two native windows
agree. Use a stopped copy of the same seed world for subsequent launches.

```sh
shop=$(python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run \
  --jvm=-Dlab.modes=off,off --jvm=-Dlab.areas=2 --jvm=-Dlab.workshop=2 \
  --jvm=-Dlab.machines=0 --jvm=-Dlab.villagers=0 --jvm=-Dlab.drops=0 \
  --jvm=-Dlab.ticks=420 --jvm=-Dlab.warmup=100 --jvm=-Dlab.capture=0 \
  --jvm=-Dlab.census=true --jvm=-Dlab.workshopReplay=true)
python3 scripts/chronos_compare.py "$shop" --verify-workshop
```

`workshop` sets copies per row per area (1–256). `rows` selects a comma-separated
list. The default `all` keeps the original nine rows:
`OPEN,LOCKED,BLOCKED,FEEDING,EMPTY_STAND,BOTTLES,BREW,SMOKE,CAMPFIRE`.
Select `TRAPPED` explicitly for the locked-drop test.
The first barrel on each line sits across a chunk boundary. At measured ticks
24 and 64 the fixture drops carrots, toggles power, changes a bottle and opens
one space in each blocked barrel by shrinking a stack in place. Check transfers,
brews and smelts in `*-workshop.json`. Replay compares block state, saved machine
data and the receiving slot after each tick, not transient callbacks within it.
The interaction sample reads a rotating station, not a client round trip.

`census` times the complete ticker including installed hooks, not just the work
that an optimization might remove. Disable both census and replay for timing.

To measure the census overhead itself, use the preconditioned dedicated setup
below with `--jvm=-Dlab.modes=off,off,off,off,off,off,off,off` and
`--jvm=-Dlab.censusWindows=1,3,6` **instead of** `lab.census=true`. These are
zero-based window numbers. Leave capture and replay off. Warm both paths in
windows 0–1, compare 3 minus 2 and 6 minus 7, and check drift between 4 and 5.
Verify `costs` is empty outside the selected windows and check every row's
visit count and `initial` / `completed` before comparing. This measures the
extra per-station lookup, clocks and accounting, not removal of the smoke
mixin itself. Do not include these windows in the performance scorer.
Large replays serialize every station on every tick. Fixture reconstruction at
the start of a window also affects the first full tick, outside the owner probe.

### Idle body replay

Build matching production and smoke jars from AuramChronos source. Use the
stopped `shop` above. This replay resets the stations after warmup so the
first window and later windows start at the same brew time.

```sh
idle=$(python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run \
  --world "$shop/world" --timeout 1200 --jvm=-Dlab.site=idle --jvm=-Dlab.areas=2 \
  --jvm=-Dlab.machines=0 --jvm=-Dlab.villagers=0 --jvm=-Dlab.drops=0 \
  --jvm=-Dlab.ticks=420 --jvm=-Dlab.warmup=40 --jvm=-Dlab.capture=65536 \
  --jvm=-Dlab.settled=false --jvm=-Dlab.workshop=4 \
  --jvm=-Dlab.rows=EMPTY_STAND,BOTTLES,BREW,CAMPFIRE --jvm=-Dlab.census=true \
  --jvm=-Dlab.workshopReplay=true --jvm=-Dlab.idleReplay=true \
  --jvm=-Dlab.machineReplay=true --jvm=-Dlab.modes=off,shadow,apply0,off)
python3 scripts/chronos_idle.py "$idle"
python3 scripts/chronos_report.py "$idle/2-apply0-trace.json" "$idle/idle.html" --excerpt
```

The scorer compares the saved state at every station, the same-tick replay,
outer visits and independent native entries. At steps 24 and 64 look for
`BOTTLES` after removal and replacement, and `INPUT` then `COOLING` on the
initially lit fires. The HTML totals also include unregistered workshop
neighbors and the scripted controls. The bars time guards only. Use the
scorer for fixture counts, not the HTML totals.

### Bound campfire replay

Add `--jvm=-Dlab.sleepReplay=true` to the four-window [idle body replay](#idle-body-replay)
and run the same `python3 scripts/chronos_idle.py "$idle"` command. Keep four
copies per row, synchronized changes and the reset after warmup. This is a
correctness test, not a timing mode. The two off windows use the original
inventory list. The middle windows record predictions but **never cancel a
visit**. Both pairs get the same edits.

Inspect `costs.CAMPFIRE.predictions` in `1-shadow-workshop.json` and
`2-apply0-workshop.json`. Each list starts at step 0 for one position. The
first lit fire gets food at 24 and goes out at 64. The second stays lit.
At 64 it gets food and loses it before the same call. Look for `WRITE` on
both insertions, even though the second inventory looks unchanged, and
`DUE` at 164, 264 and 364 on the second fire. Unlit controls must always
say `CHECK`. `SLEEP` means the probe predicted a quiet call. The scorer
checks it against the actual cook guard, the native method counts and the
saved states, not against elapsed world time.

### Bound dispatch replay

Use the [idle body replay](#idle-body-replay) with two extra arguments:
`--jvm=-Dauramchronos.dispatch=true --jvm=-Dlab.dispatch=true`. Do not add
`lab.sleepReplay`. The first flag installs the production slot watcher and
enables the dispatch experiment. The second selects the fixture edits,
commands and independent counters. Run the same scorer and HTML commands.

Check `visits`, `bound`, `calls` and `bodies` under each workshop cost row.
In this fixture `visits - bound` must match `dispatch-skipped`, `bound`
must equal `calls`, and `calls - bodies` must match `body-avoided`.
Shadow records `would-skip` and still calls the guard and native body.
Do not sum its predictions. The scorer checks actual changes and a write
undone before the next call. The extra same-tick script exercises the
installed wrapper, retained lists, load, extinguishing and replacement.

For a production-only check, start a disposable server with just the
production flag. Use `/chronos apply campfire`, `/chronos apply standby`,
`/chronos apply dispatch`, then `/chronos capture 8192`. Add food to an
empty lit regular campfire and a water bottle to an idle stand with 20
fuel. Run `/chronos export` before changing modes. Look for `dispatch-skipped`
before the edits, then `INPUT` and `BOTTLES` on the native calls. A stand
with stable flags should skip again. `/chronos off dispatch` restores bound
calls without disabling the body guards. `/chronos off` disables all sites.
Restart without the production flag to restore the original list class.

For the [timing screen](CHRONOS_WORKSHOP.md#bound-dispatch-replay), use
the idle body timing command below, add both flags and **replace** the mode
list with `--jvm=-Dlab.modes=off,inline,apply0,inline,apply0,apply0,inline`.
`python3 scripts/chronos_idle.py "$idle" --timing` checks the exported modes
and completed work. It drops the first three warmup windows and compares
the existing guards (`inline`) with the same guards plus dispatch (`apply0`).
Both use zero workers and the same instrumented jar with capture off.

### Sleep and wake replay

Add these arguments to the [idle body replay](#idle-body-replay) before
the closing parenthesis. Keep `off,shadow,apply0,off` and the same scorer.

```sh
  --jvm=-Dauramchronos.dispatch=true --jvm=-Dauramchronos.sleep=true \
  --jvm=-Dlab.dispatch=true --jvm=-Dlab.park=true --jvm=-Dlab.orderReplay=true
```

`orderReplay` samples the actual level iterator, not the scheduler's own
counter. Compare `costs.CAMPFIRE.outer` by position and server tick. A
missing visit must follow a park or another verified omission, with no
call at that position and a matching quiet decision in shadow. `order:`
rows come from tickers before and after a separate fire. The earlier write
must advance cooking on step 4. The later write on step 9 must leave zero
progress until the fire's turn on step 10. Rebinding to an unlit fire must
cool on step 14. A replacement on step 20 first cooks on step 21.

The HTML report shows server totals, including naturally occurring fires.
Filter `parked` to see where sleep started. A park overlaps a dispatch
check, not a skipped list visit. No span is generated on a skipped visit.
For the [timing screen](CHRONOS_WORKSHOP.md#sleep-and-wake-replay), use the
[idle body timing](#idle-body-timing) command with the first four flags
above, **omit** `lab.orderReplay`, and replace the modes with
`--jvm=-Dlab.modes=off,bound,apply0,bound,apply0,apply0,bound`. `bound`
keeps dispatch on and sleep off. Run `python3 scripts/chronos_idle.py "$idle" --timing`.

Without smoke, start a disposable server with both `auramchronos` flags.
Run `/chronos apply campfire`, `/chronos apply dispatch`, `/chronos apply sleep`
and `/chronos capture 8192`. Place an empty lit regular campfire. Wait two
seconds, add raw beef, then `/chronos export`. Expect a `parked` span, a gap
and a native `INPUT` call. `/chronos off sleep` restores visits without
disabling dispatch. `/chronos off` disables all sites. Restart without
both startup flags to restore the original list classes.

To check what actually slept, run `python3 -B scripts/chronos_report.py
<export.json> sleep.html`. In **Machine sleep by chunk**, choose a chunk and
family. Each row starts with a real park. Select its tick to inspect the
original call. Skips count later visits the list iterator omitted, not
elapsed ticks. A detector can have clock visits without losing its ticket.
An input change ends one interval. A list reset can end many.

Check the coverage line first. The trace can run out of park spans or hit
the per-capture limit of 1,048,576 skipped slots inspected. In that case
the counts by chunk are lower bounds. `--excerpt` keeps group totals but
shows only selected ticks. Older exports have no breakdown. Use capture
for correctness, not timings. Without capture the iterator jumps over
sleeping runs without walking each skipped slot.

### Storage rack replay

Use the same stopped `shop` world and matching source builds as the
[idle body replay](#idle-body-replay). This adds an automated box on every
eighth station. A hopper across the chunk boundary feeds each one. The
fixture sends open and close events on measured steps 24 and 64. Two other
tickers change a separate box and campfire before and after their turns.

```sh
rack() {
  python3 -B scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run \
    --world "$shop/world" --timeout 650 --jvm=-Dauramchronos.dispatch=true \
    --jvm=-Dauramchronos.sleep=true --jvm=-Dlab.site=rack --jvm=-Dlab.rows=RACK \
    --jvm=-Dlab.machines=0 --jvm=-Dlab.villagers=0 --jvm=-Dlab.drops=0 "$@"
}
proof=$(rack --jvm=-Dlab.areas=2 --jvm=-Dlab.workshop=16 --jvm=-Dlab.ticks=126 \
  --jvm=-Dlab.warmup=40 --jvm=-Dlab.capture=65536 --jvm=-Dlab.settled=false \
  --jvm=-Dlab.dispatch=true --jvm=-Dlab.orderReplay=true --jvm=-Dlab.census=true \
  --jvm=-Dlab.workshopReplay=true --jvm=-Dlab.modes=off,shadow,bound,apply0,off)
python3 -B scripts/chronos_rack.py "$proof" --require-local-wakes
python3 -B scripts/chronos_report.py "$proof/3-apply0-trace.json" rack.html --excerpt
timed=$(rack --jvm=-Dlab.areas=4 --jvm=-Dlab.workshop=192 --jvm=-Dlab.ticks=320 \
  --jvm=-Dlab.warmup=120 --jvm=-Dlab.capture=0 --jvm=-Dlab.settled=true \
  --jvm=-Dlab.stagger=true --jvm=-Dlab.modes=off,bound,apply0,off,bound,apply0,apply0,bound,off)
python3 -B scripts/chronos_rack.py "$timed" --timing
```

`bound` skips quiet bound calls but still visits each wrapper. `apply0`
also skips parked wrappers. Compare both with off. The first three timing
windows warm the JVM. Only the proof uses the iterator probe and enables
the extra campfire site. `--require-local-wakes` fails if removing an
unrelated marker causes a second visit to an unchanged parked rack box.
Omit it to score older captures. `quietRevisits` counts those visits,
excluding the first park and the turn after a lid settles. See the
[removal replay](CHRONOS_WORKSHOP.md#removing-a-ticker) and
[original rack results](CHRONOS_WORKSHOP.md#storage-rack-replay).

For a manual check without smoke, start with both production JVM flags.
Run `/chronos apply shulker`, `/chronos apply dispatch`, `/chronos apply sleep`
and `/chronos capture 8192`. Point a hopper at an uncolored vanilla box.
Open it, wait, close it, then `/chronos export`. Expect `MOVING`, one
`SETTLING` turn and a new park per complete motion. Inventory transfers
continue while parked. `/chronos off sleep` restores visits. `/chronos off`
disables Chronos. Restart without the flags to remove the opt-in list.

### Idle body timing

To reproduce the [timing screen](CHRONOS_WORKSHOP.md#idle-body-replay), run
the [original command](#idle-body-replay) through `--jvm=-Dlab.drops=0` with a fresh copy of the
stopped world. Replace all subsequent options with these:

```sh
  --jvm=-Dlab.ticks=380 --jvm=-Dlab.warmup=100 --jvm=-Dlab.capture=0 \
  --jvm=-Dlab.stagger=true --jvm=-Dlab.settled=true --jvm=-Dlab.workshop=192 \
  --jvm=-Dlab.modes=off,apply0,off,apply0,apply0,off
```

Run `python3 scripts/chronos_idle.py "$idle" --timing` on that output.
Discard the first pair for warmup. One launch cannot prove a speedup.

Without the smoke jar, use `/chronos apply standby`, `/chronos apply campfire`
and `/chronos capture 8192` on a disposable server. Let a stand consume one
blaze powder, then insert a water bottle. Add food to a lit campfire and
extinguish it after cooking starts. Run `/chronos export`, then `/chronos off`.
Check that bottle changes, cooking and outstanding cooldown run natively.
Neither guard runs under global apply.

### Locked hopper contacts

Start with the stopped native `shop` above. This test separates a dropped
item touching a hopper from a hopper actively looking for dropped items.

```sh
contacts=$(python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run \
  --world "$shop/world" --timeout 1200 --jvm=-Dlab.site=workshop \
  --jvm=-Dlab.areas=2 --jvm=-Dlab.workshop=8 --jvm=-Dlab.rows=TRAPPED,OPEN,BOTTLES \
  --jvm=-Dlab.machines=0 --jvm=-Dlab.villagers=0 --jvm=-Dlab.drops=0 \
  --jvm=-Dlab.settled=true --jvm=-Dlab.warmup=100 --jvm=-Dlab.ticks=100 \
  --jvm=-Dlab.capture=32768 --jvm=-Dlab.census=true --jvm=-Dlab.workshopReplay=true \
  --jvm=-Dlab.modes=off,shadow,apply0,off)
python3 scripts/chronos_compare.py "$contacts" --verify-machines
python3 scripts/chronos_compare.py "$contacts" | cut -d' ' -f2- | \
  jq '.workshop | {measured, contactScreen, trapped: .costs.TRAPPED}'
```

Each `TRAPPED` hopper starts powered with a full carrot stack dropped over
its center. At setup the smoke probe calls `entityInside` once per area and
requires a locked intersection without pickup. The window resets the counts
after calibration and warm-up. `contactScreen` times only the shape join,
outside the hopper ticker. `lockedHits` counts geometric overlaps, not items
moved. `tickedDrops` and `insideDrops` count original entities with a positive
tick count and those still in the hopper's block cell just before unlock.

After those counts, the fixture places the same stack back at the original
height with zero velocity just before removing power. Otherwise a moving
entity can trigger native pickup before the hopper ticker, advancing the
first ejection by one tick even between two off windows. This test measures
natural contact while locked and a controlled ticker pickup at unlock.

The replay checks that the stack stays outside the inventory until power
is removed at measured tick 64, disappears from the world that tick and
feeds the barrel starting eight ticks later, one item every eight ticks.
It checks the hopper inventory and cooldown on each tick, including native.
In apply and shadow, every trapped station must have a pickup search at
unlock and none earlier. Apply must report an occupied result.
With `stagger=true`, add the station index modulo 32 to the unlock tick.
Use at least 104 measured ticks to see every staggered station eject.
The native replay also supplies the exact machine state for every comparison.

For a nearby player, use `client_run` from the integrated lab with a stopped
seed save. Keep two extra native windows to allow the player to join. Check
`insideDrops` and `lockedHits` before interpreting a zero cost.

```sh
client_run trapped-near site=workshop areas=1 machines=0 villagers=0 drops=0 \
  workshop=8 rows=TRAPPED,OPEN,BOTTLES settled=true stationary=true warmup=100 \
  ticks=100 capture=32768 census=true workshopReplay=true modes=off,off,off,shadow,apply0,off
python3 scripts/chronos_compare.py "$series/trapped-near/minecraft" --verify-machines
```

### Section scan screening

Use the preconditioned dedicated workshop (`areas=2 workshop=192 machines=0
villagers=0 drops=0 site=workshop warmup=100 ticks=380 settled=true stagger=true
capture=0 modes=off,off,apply0,off`). Pass each as `--jvm=-Dlab.name=value`.
Add `--jvm=-Dlab.census=true --jvm=-Dlab.sectionProbe=true`. After shutdown:

```sh
python3 scripts/chronos_compare.py "$shop" | cut -d' ' -f2- | jq '.workshop.sectionScreen'
```

The smoke mixin observes the X stripes the native section store actually
enumerates, using its own padded Y/Z bounds. It checks the current map for
at most four keys per narrow stripe. Every seventeenth stripe starting at
the first in each row also compares a sorted scan, alternating which runs
first. Disagreement fails the run. Native enumeration still happens in full.
`emptyOnlyMsPerTick` scales the sampled time difference by **all empty**
stripes, not all visits. It omits costs on hits and scoping overhead, and
includes clock noise and a visited-key count. This screens opportunities,
not production speedups. Leave both probes off in timing runs.

### Machine parity and restart

To check the two machine sites together, reuse the mixed workshop replay command with
`--world "$shop/world"` after the first server stops. Replace the modes and
capture arguments with `--jvm=-Dlab.modes=off,shadow,apply0,off` and
`--jvm=-Dlab.capture=32768`. Add `--jvm=-Dlab.site=workshop` and
`--jvm=-Dlab.machineReplay=true`. For the restart test, also replace
`--jvm=-Dlab.machines=0` with `--jvm=-Dlab.machines=2` so the dedicated
server writes both checkpoints. Leave `settled` false for state comparisons.
On the new output directory run:

```sh
python3 scripts/chronos_compare.py "$trial" --verify-machines
python3 scripts/chronos_report.py "$trial/2-apply0-trace.json" /tmp/workshop.html --excerpt
```

The mixed verifier also requires captured shadow/apply calls, checks every
stand slot and rejects a missing trace, overflow, or missing pickup transitions.
`machineReplay` adds a separate same-tick sequence before the measured window:
move a drop into the pickup volume, repeat suction, mutate bottle slots through
a cached handler and a live stack, check the menu and comparator, cancel a brew
with a nested suction call, and reload the saved inventory into a replacement.
The verifier compares these CSV observations as well as the workshop states.

To check the same machine paths while moving a player between bases, use
the [integrated helper](#ground-navigation) `client_run` with a stopped
seed copy. This is a correctness check with tracing, not a speed comparison.

```bash
client_run visits modes=off,shadow,apply0,off site=workshop capture=32768 \
  areas=2 workshop=2 machines=2 villagers=0 drops=0 ticks=420 warmup=100 \
  census=true workshopReplay=true machineReplay=true stagger=true interact=true
python3 scripts/chronos_compare.py "$series/visits/minecraft" --verify-machines --verify-visits --table
```

Expect eight furnace opens and three teleports per window. The player starts
at the first furnace, moves 96 blocks at step 200 and returns at 400. The
420-tick schedule ends before the first Nether trip. See the
[standalone results](CHRONOS_WORKSHOP.md#standalone-replay).

For a restart check, keep the stopped replay directory and launch a fresh copy:

```sh
python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run \
  --world "$trial/world" --jvm="-Dlab.verify=$trial/checkpoint.txt" \
  --jvm="-Dlab.verifyWorkshop=$trial/checkpoint-workshop.json"
```

This strict check expects saved NBT to survive a restart verbatim. Use it on
the minimal fixture. The full pack's Polymorph capability can lose its
`SelectedRecipe` on a native smoker reload. Compare like with like instead:
run the same replay twice from the same stopped seed, once with `off,off`
(`native`) and once with `off,shadow,apply0` (`live`). Use `machines=2`,
`stagger=true` and the same jars for both. Run the replay checks above, then:

```sh
cmp "$native/checkpoint-workshop.json" "$live/checkpoint-workshop.json"
reference=$(python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run \
  --world "$native/world" --jvm="-Dlab.verify=$native/checkpoint.txt" \
  --jvm="-Dlab.recordWorkshop=$native/checkpoint-workshop.json")
verified=$(python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run \
  --world "$live/world" --jvm="-Dlab.verify=$live/checkpoint.txt" \
  --jvm="-Dlab.verifyWorkshop=$reference/restarted-workshop.json")
cat "$reference/chronos-pass.txt" "$verified/chronos-pass.txt"
```

`recordWorkshop` records the native post-load state and reports how many NBT
records changed. It does **not** verify those changes. `verifyWorkshop`
compares every block state and complete NBT record, including capabilities,
against the supplied reference before the first simulation tick. Both check
the original smoker counters, inventory and recipe uses and require all
Chronos sites to start off. Use the same mod set on both sides of the restart.

For timings disable `machineReplay`, `workshopReplay`, `census` and capture.
Use `site=pickup` or `site=bottles` to isolate a family. `settled=true` keeps
the workshop built at warm-up instead of rebuilding it on the first measured
tick. Its contents and timers therefore include warm-up. Newly forced chunks
may start ticking later in the first window. Warm each arm before timing and
check both initial and completed counts. `stagger=true` spreads
each change burst over 32 ticks. Do not compare different fixture settings as
if they were the same workload. Neither setting changes production scheduling.
For interleaved windows in one JVM use `site=workshop` and the modes `off`,
`prior` (only the older hopper countdown), `pickup`, `bottles`, `apply0`
(both new reads). Each window starts from a new session. The CSV shows final
counts and computes rates from the difference between `initial` and `completed`.
Older reports lack `initial`, so the exporter leaves their rates blank.

## Moving item sensors

Use `client_run` and the stopped `world` from the integrated run recipe. A
dedicated server with no player nearby may not run these brains in Auram.

```bash
forage=(site=forage stationary=true scatter=true areas=1 machines=0 villagers=0
  drops=768 walkers=60 change=50 edits=50 shuttle=true workstations=true
  ticks=200 warmup=100)
client_run orders "${forage[@]}" capture=8192 switch=true modes=off,observe,shadow1,apply0,apply1,apply2,apply4
trial="$series/orders/minecraft"
python3 scripts/chronos_compare.py "$trial" --verify-forage
python3 scripts/chronos_report.py "$trial/6-apply4-trace.json" /tmp/orders.html --excerpt
```

`stationary` parks the player, not the villagers. `scatter` spreads the drops
over two heights. The verifier rejects scripted sensor probes, missing workers,
bad use slots, dropped spans and a missing cross-chunk overlap. It does not
prove profitability. Time separately with `capture=0`, using `legacy0` for
the earlier `items` path, `apply0` for exact inline reuse and `apply1` for
one worker. Add `combined=true workshop=2` for machine sites in the forage
apply windows. Never compare this combined run with an async-only baseline.

On a disposable world use `/chronos off`, `/chronos apply forage` and
`/chronos workers 0` or `/chronos workers 1`. A worker hit replaces one sort,
not the sensor scan or pickup. `/chronos off` clears all work.

### One-slot replay

Use the `forage` array above and a fresh output directory. Limit the lane
to one held job so two simultaneous requests cannot both get a ticket.

```bash
client_run pressure "${forage[@]}" capture=8192 switch=true jobs=1 modes=off,observe,shadow1,apply0,apply1
trial="$series/pressure/minecraft"
python3 scripts/chronos_compare.py "$trial" --verify-admission
python3 scripts/chronos_report.py "$trial/4-apply1-trace.json" /tmp/priority.html --excerpt
```

Open **Last slot** for the largest distance difference where a nearer
request overtook the first request from another chunk and the server used
the result. Select **Show use** to see the calls on the due tick, including
any `budget` fallbacks. **Show submission** returns to the worker timeline.
The button stays hidden without a live example, including in shadow mode.
For a manual run, enable `forage`, then `/chronos jobs 1`, `/chronos workers 1`
and `/chronos capture 8192`. Export before `/chronos off`.

The verifier expects this single-site fixture, not a general trace. It
checks the winner at each contested deadline, accounts for every capacity
decline and requires real synchronous fallbacks. `linked` counts winners
matched by queue timestamp, chunk and use tick. In shadow this means a
comparison only. Capture stores whole groups up to the smaller of 4,096
candidates and the capture limit. The verifier rejects dropped groups.
See [results and limits](CHRONOS_WORKSHOP.md#who-gets-the-last-slot).

Captures with `promoteAfter` include uncontested deadlines because a solo
win clears prior losses. Both one-slot checks reconstruct each live chunk's
`misses` before ranking the next group. `promoted` counts decisions that
differ from distance order. `promotedUses` counts those the server used.
Compare `maxLosses` to `distanceOnlyMaxLosses` for the longest streak of
denied opportunities on the same requests. These are not elapsed ticks or
time saved. Older captures omit solo wins, so neither check estimates their
loss streaks. See [repeated budget losses](CHRONOS_WORKSHOP.md#repeated-budget-losses).

### Live work versus forecasts

Run on the same stopped world. `forecasts=true` adds shadow cooking to the
villager trial. It never advances a machine. The first run limits all sites
to one outstanding job. The second uses the default 256 slots.

```bash
mixed=(site=forage stationary=true scatter=true areas=1 machines=12 parity=true
  villagers=0 drops=768 walkers=60 change=50 edits=50 shuttle=true workstations=true
  ticks=200 warmup=100 capture=8192 switch=true forecasts=true)
client_run shared "${mixed[@]}" jobs=1 modes=off,observe,shadow1,apply0,apply1
trial="$series/shared/minecraft"
python3 scripts/chronos_compare.py "$trial" --verify-shared
python3 scripts/chronos_report.py "$trial/4-apply1-trace.json" /tmp/shared.html --excerpt
client_run workers "${mixed[@]}" modes=off,observe,shadow1,apply0,apply1,apply2,apply4
python3 scripts/chronos_compare.py "$series/workers/minecraft" --verify-forage --verify
```

Select **Last slot** to follow a live order that overtook a cooking comparison.
`--verify-shared` checks each contest, matches worker uses to reservations,
counts declines and compares every machine row and completed smelt count to
off. Shadow orders only check the original sort. The default-capacity check
also requires accepted jobs to overlap across chunks. Both runs include
tracing and autonomous AI. Use them for [scheduling evidence](CHRONOS_WORKSHOP.md#live-work-versus-forecasts),
not timing claims. Use `/chronos off` to clear the session.

### Share workers with indexed navigation

Use the same `client_run`, stopped `world` and `series`. `indexed=true`
adds `apply ground` and `apply poi` to the forage windows without opting
into tables. The first launch also tests the explicit table and burst
strategies separately against native routes. The second uses fewer villagers
so the individual ground decisions fit in the trace.

```bash
indexed=(site=forage stationary=true scatter=true areas=1 machines=12 parity=true
  villagers=0 drops=768 change=50 edits=50 shuttle=true workstations=true
  ticks=200 warmup=100 capture=65536 switch=true forecasts=true indexed=true)
client_run after-one "${indexed[@]}" walkers=60 jobs=1 routes=true callbacks=true \
  modes=off,observe,shadow1,apply0,apply1
client_run after-many "${indexed[@]}" walkers=30 modes=off,observe,shadow1,apply0,apply1,apply2,apply4
python3 -B scripts/chronos_compare.py "$series/after-one/minecraft" --verify-shared --verify-routes
python3 -B scripts/chronos_compare.py "$series/after-many/minecraft" --verify-forage --verify
jq '.admissions.groups | map(select(any(.[]; .source.purpose == "LIVE"))) |
  {live: length, blocked: map(select(all(.[]; .queued == null))) | length}' \
  "$series/after-one/minecraft/4-apply1-trace.json"
for trial in after-one after-many; do
  jq -se 'all(.[]; .modes.GROUND == "APPLY" and .modes.POI == "APPLY" and
    .poi.hits > 0 and .poi.unsafe == false and .terrain.lazy and .terrain.outcomes.lazy > 0 and
    .terrain.submitted == 0 and .terrain.peakBytes == 0 and .dropped == 0)' \
    "$series/$trial/minecraft/"*-trace.json
done
```

`blocked` counts deadlines where a live request competed but **no** job got
the slot. Other jobs can still lose to the winner and use the inline path.
Check admission records separately from terrain uses. The 60-villager run
can fill the independent terrain detail buffer. Do not use it to prove
per-cell worker attribution. See [worker contention](CHRONOS_WORKSHOP.md#one-table-and-one-slot).

## Mirrored timing trials

Use a fresh JVM per line. The first off window is cold. The middle two
identical windows measure absolute control drift within each JVM. The scorer
compares the mean of each arm and its mirror, then takes the median saving
across JVMs. It keeps the first full tick but excludes the first cross-window
interval from TPS and process CPU. Do not pool a proof with a timing run.

Use the dedicated workshop command with the same stopped `--world`, two
areas, `workshop=128`, `site=workshop`, `settled=true`, `stagger=true` and
**without** census or replay. Pass one of these `lab.modes` per launch:

```text
off,off,apply0,pickup,bottles,off,off,bottles,pickup,apply0,off
off,apply0,off,bottles,pickup,off,off,pickup,bottles,off,apply0
off,pickup,bottles,apply0,off,off,off,off,apply0,bottles,pickup
```

For the preconditioned comparison use `workshop=192`, `warmup=100`, `ticks=380`
and the following orders instead. Discard one warm-up window per arm. Keep
the middle off/off pair separate from the matched off arm.

```text
off,prior,apply0,off,apply0,prior,off,off,prior,apply0,off
off,prior,apply0,prior,off,apply0,off,off,apply0,off,prior
off,prior,apply0,apply0,prior,off,off,off,off,prior,apply0
```

For ordinary and sparse controls, repeat the first order with two areas,
`site=workshop`, `stagger=true`, `settled=true`, `capture=0`, `machines=0`,
`villagers=0` and `drops=0`. Keep `warmup=100` and `ticks=380`. Set
`workshop=8` for 144 stations or `workshop=0` for the sparse control. The
latter still has one base hopper per area and the two scheduled power edits.

```sh
python3 scripts/chronos_trials.py "$ordinary"
python3 scripts/chronos_trials.py --sparse-control "$sparse"
```

The sparse report retains drift, timings and reliability, without scoring a
machine win. It requires explicit zero fixture counts, no workshop reports,
no map cadence and no measured smelts, combat, journeys or nearby players.
A missing workshop report in a regular trial is an error, not a zero. Use
each control as its own run. Both trial scorers compare the loaded production
and smoke hashes against the staged jars (dedicated manifest or client copy).

For the storage-heavy version use the same orders, `--timeout 1200`,
`areas=3`, `workshop=256`, `capture=0` and
`rows=OPEN,LOCKED,BLOCKED,FEEDING,EMPTY_STAND,BOTTLES,BREW`. Keep
`machines=0 villagers=0 drops=0`. Use `python3 scripts/chronos_trials.py`
with the three dedicated output directories in order.

For the integrated comparison run these in order from the pack root:

```bash
test_ai=(site=forage stationary=true scatter=true areas=1 machines=0 villagers=0
  drops=512 walkers=32 change=50 edits=50 shuttle=true workstations=true
  ticks=320 warmup=120 capture=0)
client_run A "${test_ai[@]}" modes=off,legacy0,apply0,apply1,apply2,apply4,off,apply0,apply0,apply4,apply2,apply1,apply0,legacy0
client_run B "${test_ai[@]}" modes=off,apply1,apply0,apply4,apply2,legacy0,off,apply0,apply0,legacy0,apply2,apply4,apply0,apply1
client_run C "${test_ai[@]}" modes=off,apply2,apply4,apply0,apply1,legacy0,off,apply0,apply0,legacy0,apply1,apply0,apply4,apply2
python3 scripts/chronos_trials.py "$series"/{A,B,C}/minecraft
```

For dedicated runs pass the three server directories instead. `fullMs` gives
mean, p50, p95, p99, p99.9 and max. `launches[].windows` retains each
window's p95, maximum and counts above 50 and 100 ms, even for discarded
warm-up and drift windows. `withGC` and `withGeneration` count spikes above
100 ms with those markers. They can overlap and do not establish causality.
`saved` is owner ms/tick versus off for
machines and versus inline for AI. For preconditioned trials, `apply0VsPrior`
compares against the earlier hopper path. `apply0VsBest` compares against
the faster of off and prior **within each launch**, before taking the median.
The single warm off window per AI launch is
context, not a paired arm. `consistent` checks direction only. Check the noise
threshold, `activity` (including actual candidates, arrivals and navigation),
resource usage and tails before interpreting it. Matching assignments alone
does not establish equal AI work. See [results](CHRONOS_WORKSHOP.md).

### Moving player and furnace menus

Use the [integrated helper](#ground-navigation) and the same stopped `world`
for each launch. Run one JVM at a time. Keep each mode active for the entire
window so a menu request and its response stay in the same comparison. Use
the [traced replay](#machine-parity-and-restart) separately for correctness.

```bash
moving=(site=workshop interact=true areas=2 machines=2 villagers=0 drops=0
        ticks=420 warmup=100 capture=0 stagger=true settled=true workshop=8)
client_run moving-A "${moving[@]}" modes=off,prior,apply0,off,apply0,prior,off,off,prior,apply0,off
client_run moving-B "${moving[@]}" modes=off,prior,apply0,prior,off,apply0,off,off,apply0,off,prior
client_run moving-C "${moving[@]}" modes=off,prior,apply0,apply0,prior,off,off,off,off,prior,apply0
python3 scripts/chronos_trials.py --moving-player "$series"/moving-{A,B,C}/minecraft > "$series/moving.json"
```

`prior` enables only the earlier hopper cooldown path. `apply0` enables
only pickup shapes and brewing bottle flags. The scorer checks the active
sites, zero workers, consecutive windows, player presence, teleports and
each menu response. It compares initial and final workshop counters and
separate base smelts, including during the first three warm windows. Those
windows appear in `launches[].windows` but never in the scored results.
`actionsPerWindow` subtracts work completed during the 100 settling ticks.

`modes` reports each arm across launches. `launches[].modes` gives the
same breakdown per JVM. `control` holds the middle off/off pair, separate
from scored `off`. Menu times pool individual requests from client use to
the first client tick that sees the furnace menu. `readP95us` measures a
different operation, the server's local probe. Neither measures rendering
time. Process CPU and heap include the client. See the [moving player
results](CHRONOS_WORKSHOP.md#moving-player-and-furnace-menus).

### Workshop switchbacks

Use this comparison when a pair of identical windows drifts by as much as
the expected saving. Use the separate smoke jar and the same **stopped**
world for every launch. Run one JVM at a time. In Bash:

```bash
switchback() {
  python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run \
    --world "$world" --timeout 1200 --jvm=-Dlab.site=workshop --jvm=-Dlab.areas=2 \
    --jvm=-Dlab.machines=0 --jvm=-Dlab.villagers=0 --jvm=-Dlab.drops=0 \
    --jvm=-Dlab.ticks=380 --jvm=-Dlab.warmup=100 --jvm=-Dlab.capture=0 \
    --jvm=-Dlab.stagger=true --jvm=-Dlab.settled=true --jvm="-Dlab.workshop=$1" \
    --jvm="-Dlab.modes=off,prior,apply0,$2"
}
order=switch0,switch1,switch2,switch3,switch3,switch2,switch1,switch0
first=$(switchback 192 "$order")
second=$(switchback 192 switch2,switch0,switch3,switch1,switch1,switch3,switch0,switch2)
third=$(switchback 192 switch3,switch2,switch1,switch0,switch0,switch1,switch2,switch3)
python3 scripts/chronos_switchback.py "$first" "$second" "$third"
ordinary=$(switchback 8 "$order")
sparse=$(switchback 0 "$order")
python3 scripts/chronos_switchback.py "$ordinary"
python3 scripts/chronos_switchback.py --sparse-control "$sparse"
```

The first three windows warm each code path. Each subsequent window runs
100 off ticks, then 20 blocks of 19 ticks. Index `off,prior,apply0,control`
by `(row + [0,1,3,2][block % 4] + floor(block / 4)) % 4`. Control and off
both disable Chronos. Prior applies only hopper cooldown, apply0 only pickup
and bottles. Each arm sees each measured step twice per JVM. The smoke jar
checks site activation and disabled tracing every tick. `*-arms.json` records
each block's last step, server tick, arm and cumulative workshop counters.
The scorer checks the schedule, initial counts and every block endpoint
against the other rows. These counts do not replace the per-tick replay.

Use `allTicks` (760 ticks per arm per launch) for the decision. `interior`
omits the first tick of every block (720 ticks per arm) as a sensitivity
check. Switching uses the normal apply command with output suppressed before
the owner timer. Endpoint reads happen after it. Keep the measured full-tick
tails, including boundary ticks. Process CPU and TPS exclude the interval
crossing each block boundary, and the first remaining interval for the
shorter series is omitted by the same pooling rule. Do not substitute a
better-looking series or use `consistent` as a profitability verdict.
`medianVsBest` uses the faster of off and prior, as in the longer trials.
`medianVsFasterControlOrPrior` and `medianVsMeanControlOrPrior` replace off
with the faster or the mean of the two off arms before comparing to prior.
These are sensitivity checks, not extra independent launches.

For an ordinary workshop with a nearby player, use `client_run` and the
stopped integrated `world` from [Ground navigation](#ground-navigation).
Keep the dedicated trials separate. Use a fresh output name for each JVM:

```bash
observer=(site=workshop stationary=true areas=2 machines=0 villagers=0 drops=0
          ticks=380 warmup=100 capture=0 stagger=true settled=true workshop=8)
client_run nearA "${observer[@]}" modes=off,prior,apply0,switch0,switch1,switch2,switch3,switch3,switch2,switch1,switch0
client_run nearB "${observer[@]}" modes=off,prior,apply0,switch2,switch0,switch3,switch1,switch1,switch3,switch0,switch2
client_run nearC "${observer[@]}" modes=off,prior,apply0,switch3,switch2,switch1,switch0,switch0,switch1,switch2,switch3
python3 scripts/chronos_switchback.py --nearby-player "$series"/near{A,B,C}/minecraft
```

The harness checks the player's dimension and block position. The scorer
requires `stationary=true` in the launch and each work receipt, and exactly
one nearby player in every recorded tick, including warm windows. Without
`--nearby-player` it requires no nearby players. Process CPU and heap here
include the client. The read timer measures a server probe, not a menu trip.

### Mixed scheduler trial

Use the stopped dedicated world and Bash variables from [workshop
switchbacks](#workshop-switchbacks). This profile replaces the empty stands
with shulker boxes, keeping nine rows. One in eight boxes has a hopper feed
and lid events. One in eight lit campfires gets food, then goes out 40 ticks
later. The bottle row starts with fuel. The workload changes in every arm,
including off. Only `apply0` uses the two sleep rules, standby checks,
dispatch, pickup geometry and bottle flags together. No workers run.

```bash
mixed_workshop() {
  python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run \
    --world "$world" --timeout 650 --jvm=-Dauramchronos.dispatch=true \
    --jvm=-Dauramchronos.sleep=true --jvm=-Dlab.scheduler=true \
    --jvm=-Dlab.site=workshop --jvm=-Dlab.areas=2 --jvm=-Dlab.machines=0 \
    --jvm=-Dlab.villagers=0 --jvm=-Dlab.drops=0 --jvm=-Dlab.warmup=100 \
    --jvm=-Dlab.stagger=true \
    --jvm=-Dlab.rows=OPEN,LOCKED,BLOCKED,FEEDING,BOTTLES,BREW,SMOKE,CAMPFIRE,RACK "$@"
}
proof=$(mixed_workshop --jvm=-Dlab.workshop=8 --jvm=-Dlab.ticks=220 \
  --jvm=-Dlab.capture=65536 --jvm=-Dlab.settled=false --jvm=-Dlab.dispatch=true \
  --jvm=-Dlab.orderReplay=true --jvm=-Dlab.workshopReplay=true --jvm=-Dlab.census=true \
  --jvm=-Dlab.modes=off,shadow,apply0,off)
python3 scripts/chronos_compare.py "$proof" --verify-machines

mixed_time() {
  mixed_workshop --jvm="-Dlab.workshop=$1" --jvm=-Dlab.ticks=380 --jvm=-Dlab.capture=0 \
    --jvm=-Dlab.settled=true --jvm="-Dlab.modes=off,prior,apply0,$2"
}
first=$(mixed_time 192 switch0,switch1,switch2,switch3,switch3,switch2,switch1,switch0)
second=$(mixed_time 192 switch2,switch0,switch3,switch1,switch1,switch3,switch0,switch2)
third=$(mixed_time 192 switch3,switch2,switch1,switch0,switch0,switch1,switch2,switch3)
python3 scripts/chronos_switchback.py --scheduler "$first" "$second" "$third"
```

The replay resets after warmup. Compare every station on every tick. A
quiet stand can skip its bottle read only when the same slot has a matching
standby decision. The replay counts actual list visits separately for fires
and boxes. Timing uses no replay probes. Each switch starts a fresh session,
so the first calls must earn their sleep tickets again. `apply0GlobalSleep`
counts the entire server, including machines outside the fixture. It is a
check that sleep ran, not a measure of CPU saved. Use `/chronos off` to
disable all sites. Omit both `auramchronos` JVM flags to remove the opt-in
dispatch and sleep hooks on the next launch.

### Isolate sleep by family

Use a source build with `-Dauramchronos.dispatch=true` and
`-Dauramchronos.sleep=true`. In a disposable world, run:

```text
/chronos apply dispatch
/chronos apply campfire
/chronos apply shulker
/chronos off sleep
/chronos apply sleep campfire
/chronos status
/chronos apply sleep shulker
/chronos off sleep campfire
/chronos status
```

The first `sleepSites` should contain only `CAMPFIRE`, the second only
`SHULKER`. The two guards and dispatch stay on. Each command that changes
settings starts a new session. The next pass discards old tickets, even if
the same machine can immediately park again. `detector` is also selectable
and requires `/chronos apply detector`. A bare `/chronos apply sleep` selects
all supported families. `/chronos off sleep` disables parking, not the guards.
`/chronos off` disables Chronos.

To check without the smoke jar, place an empty lit campfire, an uncolored
shulker box and a daylight detector in ticking chunks. Enable all three
guards and dispatch, then run `/chronos capture 4096`. After each selection,
use `/time query gametime` to confirm at least 36 game ticks pass before
`/chronos export`. Startup can queue several console commands in one tick.
Filter the export by position. Only selected families should show `SLEEP`
with reason `parked`. The detector should still show `wake` on its boundary.

For an owner CPU comparison, reuse [mixed_workshop](#mixed-scheduler-trial).
Keep the six non-sleep sites identical in every scored block. Use the same
two sleep commands per block, choosing `apply` or `off` independently for
each family. `bound` and `control` both visit every wrapper. `campfire`,
`shulker` and `both` identify the only families allowed to park. The runner
warms off and combined first. The ten measured windows put each arm at every
19-tick position twice, once in each direction. Each arm gets 760 ticks.

```bash
family_time() {
  local modes=off,apply0 index
  for index in 0 1 2 3 4 4 3 2 1 0; do modes+=,switch${2:$index:1}; done
  mixed_workshop --jvm="-Dlab.workshop=$1" --jvm=-Dlab.ticks=380 --jvm=-Dlab.capture=0 \
    --jvm=-Dlab.settled=true --jvm=-Dlab.sleepFamilies=true --jvm="-Dlab.modes=$modes"
}
ordinary=$(family_time 8 01234)
python3 scripts/chronos_switchback.py --sleep-families "$ordinary"
first=$(family_time 192 01234)
second=$(family_time 192 24130)
third=$(family_time 192 43210)
python3 scripts/chronos_switchback.py --sleep-families "$first" "$second" "$third"
```

`globalSleepByArm` reports server-wide parks, skipped visits and wakes.
The combined counts must equal the two single-family counts added together.
The scorer also checks that each block finished the same work. `medianSaved`
uses the faster of the two no-sleep controls within each launch. Positive
means less owner CPU in ms/tick. `addingCampfires` compares both with boxes
alone, `addingShulkers` compares both with fires alone. Keep all ticks in the
primary result. `interior` omits the first tick after each switch. Never pool
the ordinary and dense layouts or mistake a single launch for a repeatable win.

### Clocked wakeups

Run the [mixed scheduler helper](#mixed-scheduler-trial) with four shaded
daylight detectors. Keep the sum of warmup and measurement ticks divisible
by 20 so the native and test windows start at the same clock phase.

```bash
timed=$(mixed_workshop --jvm=-Dlab.workshop=8 --jvm=-Dlab.ticks=220 \
  --jvm=-Dlab.capture=65536 --jvm=-Dlab.settled=false --jvm=-Dlab.dispatch=true \
  --jvm=-Dlab.orderReplay=true --jvm=-Dlab.workshopReplay=true --jvm=-Dlab.census=true \
  --jvm=-Dlab.cadenceReplay=true --jvm=-Dlab.modes=off,shadow,apply0,off)
python3 scripts/chronos_compare.py "$timed" --verify-machines
```

For the hidden client, set `client_world` to a stopped copy of the integrated
seed and `series` to a fresh output directory. The client reopens the save.

```bash
python3 scripts/chronos_client.py --run --jar "$jar" --smoke-jar "$smoke" \
  --java "$java17" --world "$client_world" --output "$series/client" --xmx 20G --timeout 1200 \
  --property auramchronos.dispatch=true --property auramchronos.sleep=true \
  --property lab.site=workshop --property lab.areas=2 --property lab.machines=0 \
  --property lab.villagers=0 --property lab.drops=0 --property lab.scheduler=true \
  --property lab.rows=OPEN,LOCKED,BLOCKED,FEEDING,BOTTLES,BREW,SMOKE,CAMPFIRE,RACK \
  --property lab.stagger=true --property lab.workshop=8 --property lab.warmup=100 \
  --property lab.ticks=220 --property lab.capture=65536 --property lab.settled=false \
  --property lab.dispatch=true --property lab.orderReplay=true --property lab.census=true \
  --property lab.workshopReplay=true --property lab.cadenceReplay=true \
  --property lab.stationary=true --property lab.switch=true --property lab.modes=off,shadow,apply0,off
python3 scripts/chronos_compare.py "$series/client/minecraft" --verify-machines
```

Check `cadence` in the result. The probe counts list visits separately from
calls to `updateSignalStrength`. Every mode must match the native inversion,
power and signal at each position on every tick. Watch the first detector
at steps 31, 67 and 104 for inversion, replacement and two cancelling writes.
Only apply can omit visits, and never on a due tick or those edits.

Outside the lab, start a source build with `-Dauramchronos.dispatch=true`
and `-Dauramchronos.sleep=true`, then run `/chronos apply detector`,
`/chronos apply dispatch` and `/chronos apply sleep`. With just the detector
site, the older guard runs inside the ticker. `/chronos off` restores native
visits. No worker is needed.

### Blocked barrel scan

This is a smoke-jar experiment, not a `/chronos` setting. Only the workshop's
registered `BLOCKED` hopper and barrel pairs participate. Forge gets the first
chance to insert an item. If it declines and vanilla checks whether the barrel
is full, `slots` walks the slots directly instead of building an `IntStream`.
It still reads the current stack, count and limit. No answer survives the call.

Use the same Java, jar variables and stopped dedicated `world` as for
[workshop switchbacks](#workshop-switchbacks). Reset after warmup for replay.
Retain warmup progress for timing. Run the launches sequentially in Bash:

```bash
barrels() {
  python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run \
    --world "$world" --timeout 1200 --jvm=-Dlab.site=workshop --jvm=-Dlab.areas=2 \
    --jvm=-Dlab.machines=0 --jvm=-Dlab.villagers=0 --jvm=-Dlab.drops=0 \
    --jvm=-Dlab.barrelScan=true --jvm=-Dlab.stagger=true --jvm=-Dlab.warmup=100 "$@"
}
proof=$(barrels --jvm=-Dlab.workshop=2 --jvm=-Dlab.ticks=420 --jvm=-Dlab.settled=false \
  --jvm=-Dlab.capture=32768 --jvm=-Dlab.census=true --jvm=-Dlab.workshopReplay=true \
  --jvm=-Dlab.modes=off,apply0,slots,off)
python3 scripts/chronos_compare.py "$proof" --verify-machines

barrel_trial() {
  barrels --jvm=-Dlab.workshop=192 --jvm=-Dlab.ticks=380 --jvm=-Dlab.settled=true \
    --jvm=-Dlab.capture=0 --jvm="-Dlab.modes=off,apply0,slots,$1"
}
first=$(barrel_trial switch0,switch1,switch2,switch3,switch3,switch2,switch1,switch0)
second=$(barrel_trial switch2,switch0,switch3,switch1,switch1,switch3,switch0,switch2)
third=$(barrel_trial switch3,switch2,switch1,switch0,switch0,switch1,switch2,switch3)
python3 scripts/chronos_switchback.py --barrel-scan "$first" "$second" "$third"
```

Here the four arms are `off,apply0,slots,control`. Both `apply0` and `control`
enable pickup and bottles with no workers. Only `slots` also changes the scan.
The replay checks that each staggered withdrawal refills the barrel on the
same tick, debits one carrot from that hopper and starts its cooldown at 8. Each
successful Forge transfer and the next seven cooldown ticks have no fallback
scan. The scorer checks cumulative calls and completions at every block end,
the direct count for each arm and the final workshop totals. `medianVsApply0`
is the primary owner CPU comparison. `drift` compares the two identical
baselines. `medianVsFasterBaseline` picks the faster one in each launch.
Do not count a faster scan as a skipped tick or as asynchronous work.

### Double-chest unloading

Use the stopped dedicated world and jar variables from the workshop runs.
This native-only census measures the whole search after Forge resolves the
inventory. One in four lines drains a stack continuously. The others get
four carrots in the last slot on one side at tick 24, then four on the
other side at tick 64, staggered by up to 31 ticks. Some chests cross a
chunk boundary. `INLET` is separate from `rows=all`.

```bash
run=$(python3 -B scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run \
  --world "$world" --timeout 650 --jvm=-Dmixin.debug.export=true \
  '--jvm=-Dmixin.debug.export.filter=net.minecraftforge.items.**' \
  --jvm=-Dlab.site=workshop --jvm=-Dlab.machines=0 --jvm=-Dlab.villagers=0 \
  --jvm=-Dlab.drops=0 --jvm=-Dlab.rows=INLET --jvm=-Dlab.capture=0 \
  --jvm=-Dlab.settled=true --jvm=-Dlab.stagger=true --jvm=-Dlab.ticks=240 \
  --jvm=-Dlab.warmup=80 --jvm=-Dlab.areas=4 --jvm=-Dlab.workshop=96 \
  --jvm=-Dlab.censusWindows=0,1,4 --jvm=-Dlab.modes=off,off,off,off,off,off)
python3 -B scripts/chronos_compare.py "$run"
```

Compare `workshop.inletScreen` in windows 1 and 4 to the
[native counts](CHRONOS_WORKSHOP.md#double-chest-unloading). The failed
and successful times are part of the hopper time. Do not add them to it.
Windows 2, 3 and 5 have no census. This does not change scheduling.

## Scheduled block ticks

How much of an observer clock's cost is choosing the next ticks rather
than running the blocks? Use the [integrated setup](#run-a-paired-replay)
with a stopped disposable save in `world`. The smoke jar places a 32 by 32
array of facing observer pairs once. All three windows keep Chronos off.
`pulseProof` checks power and pending ticks after each turn. Those reads
affect full tick times but sit outside the queue timer.

```bash
client=$(mktemp -d)/client
python3 -B scripts/chronos_client.py --run --java "$java17" --jar "$jar" \
  --smoke-jar "$smoke" --world "$world" --output "$client" --timeout 1200 --xmx 20G \
  --property mixin.debug.export=true --property 'mixin.debug.export.filter=net.minecraft.world.ticks.**' \
  --property lab.site=pulse --property lab.areas=1 --property lab.machines=0 \
  --property lab.villagers=0 --property lab.walkers=0 --property lab.drops=0 \
  --property lab.pulses=32 --property lab.capture=0 --property lab.warmup=80 \
  --property lab.ticks=160 --property lab.switch=true --property lab.modes=off,off,off \
  --property lab.pulseProof=true
PYTHONPATH=scripts python3 -B - "$client/minecraft" <<'PY'
import json, sys
from pathlib import Path
from statistics import mean
from chronos_trials import environment, pooled

root = Path(sys.argv[1])
environment(root, ['off'] * 3)
windows, signatures = [], []
for phase in range(3):
    rows = json.loads((root / f'{phase}-off-pulses.json').read_text())
    windows.append(json.loads((root / f'{phase}-off-ticks.json').read_text()))
    assert len(rows) == len(windows[-1]) == 160
    assert all(row['step'] == step and row['total'] == row['ready'] == row['observers']
               and row['remaining'] == 0 for step, row in enumerate(rows))
    assert sum(row['chunks'] == 16 for row in rows) == 80
    assert sum(row['observers'] for row in rows) == 109568
    signatures.append([(row['order'], row['powered'], row['state']) for row in rows])
    print(phase, 'drain CPU and elapsed ms/t', *(mean(row[key] for row in rows) / 1e6 for key in ('cpu', 'nanos')))
assert signatures[0] == signatures[1] == signatures[2]
print(pooled(windows))
PY
```

These [reference counts](CHRONOS_WORKSHOP.md#scheduled-block-ticks) are
specific to the clean seed and timing above. Extra scheduled blocks change
the workload. `pulse` labels this lab run, not a production command.

## Water flush replay

Use the [integrated setup](#run-a-paired-replay) with a disposable stopped
save. The smoke jar places eight stone decks around 320,180,0. Dispensers
place water, pick it up again and let the decks drain. Use whole 160-tick
cycles for both warmup and measurement. Chronos stays off. The probe times
each directional search once, including recursion. After each tick it
records the water and pending ticks on each deck outside the search timer.

```bash
client=$(mktemp -d)/client
python3 -B scripts/chronos_client.py --run --java "$java17" --jar "$jar" \
  --smoke-jar "$smoke" --world "$world" --output "$client" --timeout 1200 --xmx 20G \
  --property mixin.debug.export=true --property 'mixin.debug.export.filter=net.minecraft.world.level.material.**' \
  --property lab.site=flow --property lab.areas=1 --property lab.machines=0 \
  --property lab.villagers=0 --property lab.walkers=0 --property lab.drops=0 \
  --property lab.flushDecks=8 --property lab.capture=0 --property lab.warmup=160 \
  --property lab.ticks=160 --property lab.switch=true --property lab.modes=off,off,off
PYTHONPATH=scripts python3 -B - "$client/minecraft" <<'PY'
import json, sys
from pathlib import Path
from chronos_trials import environment, pooled

root = Path(sys.argv[1])
environment(root, ['off'] * 3)
windows, signatures = [], []
for phase in range(3):
    rows = json.loads((root / f'{phase}-off-flow.json').read_text())
    ticks = json.loads((root / f'{phase}-off-ticks.json').read_text())
    windows.append(ticks)
    assert len(rows) == len(ticks) == 160
    assert all(row['step'] == step and ticks[step]['step'] == step + 160 for step, row in enumerate(rows))
    assert [(rows[step]['filled'], rows[step]['water']) for step in (0, 3, 59, 63, 159)] == [
        (8, 0), (0, 8), (0, 808), (8, 800), (8, 0)]
    assert rows[-1]['pending'] == 0
    assert [sum(row[key] for row in rows) for key in ('calls', 'announced', 'outlets')] == [8576, 8576, 2496]
    signatures.append([{key: value for key, value in row.items() if key not in ('cpu', 'nanos')} for row in rows])
    print(phase, 'search CPU ms/t', sum(row['cpu'] for row in rows) / 160e6)
    print('step, search CPU, full ms', [(row['step'], row['cpu'] / 1e6, tick['vanillaTickNanos'] / 1e6)
          for row, tick in zip(rows, ticks) if tick['vanillaTickNanos'] > 25_000_000])
assert signatures[0] == signatures[1] == signatures[2]
print(pooled(windows))
PY
```

These counts are [reference observations](CHRONOS_WORKSHOP.md#water-flush-replay)
for this exact setup. `announced` means the origin had a pending water tick
at the previous turn's end. It does not predict which routes will be needed.

## Loaded chunks outside ticking range

Use the [dedicated setup](#run-a-paired-replay) and a stopped, disposable
flat `world`. The smoke fixture holds nine chunks at full status around
chunk 26,1. Each gets the requested number of vanilla hoppers, smokers and
furnaces in rotation, starting at height 180. Chronos stays off. The first
run changes the center ticket and counts actual list visits and wrapper
calls. The second leaves all nine chunks inactive with no per-entry probes.

```bash
range_args=(--java "$java17" --smoke "$smoke" --run --world "$world"
  --jvm=-Dlab.areas=1 --jvm=-Dlab.machines=0 --jvm=-Dlab.villagers=0
  --jvm=-Dlab.drops=0 --jvm=-Dlab.warmup=90 --jvm=-Dlab.capture=0)
audit=$(python3 -B scripts/chronos.py "$jar" "${range_args[@]}" \
  --jvm=-Dlab.ticks=140 --jvm=-Dlab.rangeProbe=true --jvm=-Dlab.range=16,384 \
  --jvm=-Dlab.modes=off,off --jvm=-Dlab.stageWindows=0,1)
cost=$(python3 -B scripts/chronos.py "$jar" "${range_args[@]}" \
  --jvm=-Dlab.ticks=180 --jvm=-Dlab.rangeProbe=false --jvm=-Dlab.range=0,16,384,0,0,384,16,0 \
  --jvm=-Dlab.modes=off,off,off,off,off,off,off,off --jvm=-Dlab.stageWindows=0,1,2,3,4,5,6,7)
python3 -B scripts/chronos_distance.py "$audit"
python3 -B scripts/chronos_distance.py "$cost"
```

In each audit window all nine hopper clocks must advance at steps 20–49
and 80–109 only. `maxRuns` counts contiguous groups in Minecraft's list.
Unrelated entries can split one chunk into multiple runs. The timing report
checks the clocks remain idle and measures the entire block entity phase
across dimensions. Compare `machineCpuMsPerTick` with the zero-machine
windows. This estimates the [available budget](CHRONOS_WORKSHOP.md#inactive-chunk-visits),
not savings from a new scheduler.

### Share an inactive chunk decision

Use a newer source build of both jars. Start the JVM with
`-Dauramchronos.range=true` and select `/chronos shadow range` or
`/chronos apply range`. `/chronos off range` turns grouping off without
changing sleep or workers. Omit the JVM option on restart to remove the
range path. The site is independent of `dispatch` and `sleep`.

Use the same `java17`, `world`, `jar` and `smoke` as the native test. The
audit records the original wrapper list before each pass, then checks the
actual identities and order. At steps 10, 35, 65 and 90 it replaces one
smoker with a furnace and back before the pass. Neither retired wrapper
may remain. The four windows for each size run off, shadow, apply and off.
For the [membership cache](CHRONOS_WORKSHOP.md#remembering-group-membership),
set `cache_runs=true` before this block. Leave it unset or set it to
`false` for the per-entry scan.

```bash
group_args=(--java "$java17" --smoke "$smoke" --run --world "$world"
  --jvm=-Dlab.areas=1 --jvm=-Dlab.machines=0 --jvm=-Dlab.villagers=0
  --jvm=-Dlab.drops=0 --jvm=-Dlab.capture=0 --jvm=-Dlab.site=range
  --jvm=-Dauramchronos.range=true --jvm=-Dauramchronos.runs="${cache_runs:-false}")
audit=$(python3 -B scripts/chronos.py "$jar" "${group_args[@]}" \
  --jvm=-Dlab.ticks=140 --jvm=-Dlab.warmup=45 --jvm=-Dlab.rangeProbe=true \
  --jvm=-Dlab.rangeChanges=true --jvm=-Dlab.range=16,16,16,16,384,384,384,384 \
  --jvm=-Dlab.modes=off,shadow,apply0,off,off,shadow,apply0,off \
  --jvm=-Dlab.stageWindows=0,1,2,3,4,5,6,7)
python3 -B scripts/chronos_distance.py "$audit"
```

`visits` counts fixture entries returned to Minecraft. `calls` counts
fixture wrapper dispatches. On a grouping pass, inactive chunks must return
exactly the first entry of each uninterrupted run. Active chunks must visit
and dispatch every fixture entry. `decisions` covers **all dimensions**.
`denied` counts eligible negative checks made by Minecraft, `adjacent`
counts eligible followers and `skipped` counts followers omitted in apply.
Shadow measures adjacency one pair at a time without moving the cursor.
Do not equate omitted checks with sleeping or skipped productive ticks.

For `cache_runs=true`, also check that the audit exercised reuse:

```bash
python3 -B scripts/chronos_distance.py --require-runs "$audit"
```

`built` counts completed group registrations. `reused` counts followers
skipped without a new binding inspection, a subset of `skipped`. The audit
requires replacements, at least 16 machines per chunk and reuse covering
at least half the expected inactive followers. Shadow must never register
a group. Counters include other dimensions, so the independent fixture
checks for order, removal, calls and hopper clocks still matter. Drop the
`runs` option on restart to return to the per-entry scan.

For newer builds with `cache_runs=true`, test the iterator choice too:

```bash
python3 -B scripts/chronos_distance.py --require-bypass "$audit"
```

This includes the reuse check. The smoke probe inspects the iterator at
each fixture visit. With no other eligible denials in the level, apply must
use the native iterator at steps 21 through 50 and 81 through 110. The
first inactive passes at 50 and 110 visit every entry but dispatch none.
At 51 and 111 the cursor must group again. The fixture's `nativePasses`
counts whole native walks, not machine calls. `decisions.nativePasses`
counts bypasses across all levels. Sleep needs its own cursor, so do not
enable it in this isolated comparison.

For [timing](CHRONOS_WORKSHOP.md#sharing-a-chunk-decision) turn off the
visit probes. Keep the same blocks installed between equal-sized windows.
Compare like sizes and activity only. The second launch keeps the machines
eligible throughout, including the 3,456-machine control.

```bash
timing_args=(--jvm=-Dlab.ticks=180 --jvm=-Dlab.warmup=90 --jvm=-Dlab.rangeProbe=false)
inactive=$(python3 -B scripts/chronos.py "$jar" "${group_args[@]}" "${timing_args[@]}" \
  --jvm=-Dlab.range=0,0,0,0,16,16,16,16,384,384,384,384,384,384,384,384 \
  --jvm=-Dlab.modes=off,apply0,apply0,off,apply0,off,off,apply0,off,apply0,apply0,off,apply0,off,off,apply0 \
  --jvm=-Dlab.stageWindows=0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15)
active=$(python3 -B scripts/chronos.py "$jar" "${group_args[@]}" "${timing_args[@]}" \
  --jvm=-Dlab.rangeActive=true --jvm=-Dlab.range=16,16,16,16,384,384,384,384 \
  --jvm=-Dlab.modes=off,apply0,apply0,off,apply0,off,off,apply0 \
  --jvm=-Dlab.stageWindows=0,1,2,3,4,5,6,7)
python3 -B scripts/chronos_distance.py --pool-range "$inactive"
python3 -B scripts/chronos_distance.py --pool-range "$active"
```

`--pool-range` rejects instrumented probes and requires at least two windows
per arm with equal counts at each size. `bySize` reports the whole server
thread and block entity stage separately. Positive `ownerSavedMs` means
apply used less CPU. Compare against `ownerControlSpreadMs`, the difference
between the slowest and fastest off windows, and check `fullMs` for tick
tails. Keep active and inactive results separate.

## Player distance during flight

This smoke-only probe asks whether moving a player's chunk tickets gives
a worker enough notice to help a slow tick. It never replaces a ticket or
distance update. Use the [integrated helper](#ground-navigation), its
stopped `world` and a fresh `series`. The hidden client flies back and forth
in creative mode. After one initial teleport, normal movement packets drive
the crossings. Do not use a player save.

```bash
heap=20G
flight=(machines=0 villagers=0 drops=0 areas=1 warmup=140 capture=0 switch=true distanceFlight=true)
client_run cost "${flight[@]}" ticks=760 distanceOrder=false modes=off,off,off
client_run order "${flight[@]}" ticks=480 distanceOrder=true modes=off,off
python3 -B scripts/chronos_distance.py "$series/cost/minecraft"
python3 -B scripts/chronos_distance.py "$series/order/minecraft"
```

`allCpuMsPerTick` divides all observed propagation CPU by the tick count,
including work **between** ticks. `insideCpuMsPerTick` counts only sweeps
inside Forge START to END. `leadAtLeastCpu` compares elapsed time after the
last source change with the CPU cost of that native sweep. It does not
measure a queued job or include the cost of copying and applying an answer.

The second launch checks complete before and after distance maps and compares
the sequence of relative positions and levels with the first move in the
same direction. `other` means the move did not fit that comparison. The
map scans themselves add delay, so the scorer reports no timings for that
launch. See the [flight results](CHRONOS_WORKSHOP.md#player-distance-during-flight).

## Chunk save screening

`--terrain` generates a disposable normal world instead of the flat workshop.
For a repeat, use `--world` with a stopped copy instead. `lab.saveCensus=true`
observes actual owner-thread `ChunkSerializer.write` calls. It does not force a
save, change the codec, retain chunks or send any work to a worker.

```sh
saves=$(python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" \
  --terrain --run --timeout 1800 --jvm=-Dlab.saveCensus=true \
  --jvm=-Dlab.areas=2 --jvm=-Dlab.machines=0 --jvm=-Dlab.villagers=0 \
  --jvm=-Dlab.drops=0 --jvm=-Dlab.workshop=0 --jvm=-Dlab.capture=0 \
  --jvm=-Dlab.warmup=100 --jvm=-Dlab.ticks=3050 --jvm=-Dlab.modes=off,off \
  --jvm=-Dmixin.debug.export=true '--jvm=-Dmixin.debug.export.filter=net.minecraft.world.level.chunk.**')
python3 scripts/chronos_compare.py "$saves" | cut -d' ' -f2- | \
  jq '{ticks, p95_ms, max_ms, over_100, saveScreen}'
```

This long diagnostic crosses the first vanilla autosave counter (6,000).
It also crosses the empty-server ticket limit. Keep LimitedChunks enabled
and the workshop disabled. A station can unload and fail the workshop's
identity check even when the new block entity has the same contents.
Do not use this setup for matched machine timings or assume that a scheduled
autosave wrote any particular chunk. The first window includes new terrain
and background origin preparation. Check the actual writes in `*-saves.json`.

`writeCpuMs` includes the whole serializer and instrumentation, not disk I/O
after it returns. `blockCalls` counts block-state pack calls across all writes.
`localSections` counts only exact `LevelChunk` writes with 4,096-entry
`SimpleBitStorage` and a vanilla linear or hash palette. `wordsBytes` counts
their primitive words, not memory allocated by the probe. `laterSections`
excludes the first such section in each chunk. `medianLaterLeadUs` is elapsed
time from write entry to use, including earlier packing and preemption. It is
not guaranteed dispatch time. `peakCounter` groups by the current server tick
number, which can include work between ticks. Do not infer the cause of a
slow tick from a shared counter. Nested writes and writes beyond 8,192 per
window count as dropped and the scorer rejects the incomplete census.
Leave this probe and mixin export off when comparing performance.

## Explorer map previews

On a disposable server, use `/chronos off`, `/chronos apply explorer`, then
`/chronos workers 0` or `/chronos workers 1`. Generate a new scale-2 explorer
preview. Opening an existing map does not render a new biome preview. Use
`/chronos capture 4096` **before** generating and `/chronos export` afterward
for a trace. Changing workers or capture size resets the session and its cache.
`/chronos off` restores the original path. This site does not affect ordinary
terrain painting, cartographer structure searches or machine ticking.

For a reproducible test, use Bash with the paired replay's jars and Java 17.
Set `world` to a **stopped, disposable flat plains** fixture (seed 104729).
The command copies it for each launch. The smoke driver creates a filled map
and calls the same `MapItem.renderBiomePreviewMap` that gameplay uses. The
action timer includes planning, dispatch, misses, every biome read and all
painting. It excludes item creation, edits and encoding. Tick costs include
those fixture operations. No player or trade is required.

```bash
preview() {
  local order=$1; shift
  python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" \
    --world "$world" --run --timeout 1200 --jvm=-Dlab.site=explorer \
    --jvm=-Dlab.areas=1 --jvm=-Dlab.machines=0 --jvm=-Dlab.villagers=0 \
    --jvm=-Dlab.drops=0 --jvm="-Dlab.modes=$order" "$@"
}
proof=$(preview off,shadow1,apply0,apply1,apply2,apply4,off \
  --jvm=-Dlab.warmup=40 --jvm=-Dlab.ticks=160 --jvm=-Dlab.mapInterval=20 \
  --jvm=-Dlab.mapReplay=true --jvm=-Dlab.capture=4096)
python3 scripts/chronos_maps.py "$proof"
python3 scripts/chronos_report.py "$proof/5-apply4-trace.json" /tmp/preview.html \
  --baseline "$proof/0-off-ticks.json"
```

The first two actions sample the same coordinates. The fixture changes the
biome in the loaded column at X 320–335, Z 0–15 to ocean and back to plains.
The pixels must change even though all eight coordinate bands hit the cache.
Action three uses scale 1 and must emit no band. The scorer compares every
pixel to the first off window, including blank maps, then checks each band
against its action, tick, slot, location, mode and worker timing. The server
increments its tick count between the START handler and the END observation.
`concurrent` counts jobs whose compute interval intersects the span from the
first band to that band's selection. It measures wall overlap, not CPU speed.
`pairs` counts overlapping applied jobs on distinct workers and starting chunks.

For timing, leave replay, spans and `mapCensus` off. The latter runs a second
vanilla selector against a recording source for attribution only. Run these
sequentially on a quiet host. The frequency deliberately stresses previews,
not typical player demand.

```bash
timed=(--jvm=-Dlab.warmup=60 --jvm=-Dlab.ticks=160 --jvm=-Dlab.mapInterval=10 --jvm=-Dlab.capture=0)
first=$(preview off,apply0,apply1,off,apply0,apply1,apply2,apply4,apply0,apply0,apply4,apply2,apply1,apply0,off "${timed[@]}")
second=$(preview off,apply0,apply1,apply2,apply1,off,apply4,apply0,apply0,apply0,apply0,apply4,off,apply1,apply2 "${timed[@]}")
third=$(preview off,apply0,apply1,apply4,apply0,apply2,off,apply1,apply0,apply0,apply1,off,apply2,apply0,apply4 "${timed[@]}")
python3 scripts/chronos_maps.py --timing --csv previews.csv "$first" "$second" "$third"
```

The first three windows warm the code. The middle inline pair measures drift.
Each other arm appears twice in opposite order. `savedMs` compares owner CPU
**per action** against the shared-row inline implementation, not off. Require
positive savings in all three launches and a median above both 0.10 ms and
median absolute drift. Check `full` separately for whole-server costs and tails.
`tickSavedMs` compares the mirrored windows in ms/tick for owner CPU, elapsed
and process CPU. Positive values favor the tested arm. Compare the owner
delta to `tickDriftMs` from the same two inline controls. Each launch's
`full` pools both scored windows per arm before taking percentiles. Compare
the p95 difference to the control pair's `p95DriftMs`. The two consistency
flags check signs across at least three launches, not materiality. An action
can win while the rest of the tick loses. The optional CSV keeps every
window, including unscored warm and drift windows. `map*` and band costs
are per preview, band counts are totals, and `owner`, `elapsed`, `process`
and full-tick percentiles are ms/tick. `over100WithGC` counts coincidences.
`demandOwnerMs` and `demandP95Ms` use whole ticks with a preview, including
all unrelated work. `otherOwnerMs` uses ticks without a preview. This split
helps explain drift, but periodic background work can align with previews.

`bands` reports total outcomes and mean milliseconds **per action**. `unusedCpuMs`
is part of `kernelCpuMs`. `queueMs` sums overlapping ticket delays, not time
the server waited. `copiedMs` only times the lane supplier. The action timer
also charges the owner for constructing inputs, submitting and validating.

For a mixed control, add two 224-station workshops. The last `lab.areas`
argument overrides the helper's one-area default. `--cold-first` reports the
first native window separately, including its tails and counts. It still checks
the pixels. The second native window and every subsequent window must match
both the preconditioned and measured machine counts.

```bash
mixed=$(preview off,off,apply0,apply1,apply1,apply0,off \
  --jvm=-Dlab.combined=true --jvm=-Dlab.areas=2 --jvm=-Dlab.workshop=32 \
  --jvm=-Dlab.rows=OPEN,LOCKED,BLOCKED,FEEDING,EMPTY_STAND,BOTTLES,BREW \
  --jvm=-Dlab.stagger=true --jvm=-Dlab.settled=true --jvm=-Dlab.warmup=100 \
  --jvm=-Dlab.ticks=380 --jvm=-Dlab.mapInterval=20 --jvm=-Dlab.capture=0)
python3 scripts/chronos_maps.py --cold-first "$mixed"
python3 scripts/chronos_compare.py "$mixed" --csv mixed
```

See [Phase 4 evidence](CHRONOS_WORKSHOP.md#explorer-map-previews).

### Sleeping machines with worker jobs

This checks that optional computation can run beside machine scheduling.
Workers prepare map bands, not machine ticks. Use `preview` above with the
same stopped world. The two production flags install the hooks. The `lab`
options select the nine-row workshop and turn on the independent probes
only during replay. Every non-off window applies the same machine settings.
`shadow1` compares the worker's map answers with native results while the
machines stay in apply. `apply0` computes all map work inline.

```bash
scheduled=(--jvm=-Dauramchronos.sleep=true --jvm=-Dauramchronos.dispatch=true
  --jvm=-Dlab.combined=true --jvm=-Dlab.scheduler=true --jvm=-Dlab.areas=2
  --jvm=-Dlab.rows=OPEN,LOCKED,BLOCKED,FEEDING,BOTTLES,BREW,SMOKE,CAMPFIRE,RACK
  --jvm=-Dlab.stagger=true --jvm=-Dlab.settled=false --jvm=-Dlab.mapInterval=20)
proof=$(preview off,shadow1,apply0,apply1,apply2,apply4,off "${scheduled[@]}" \
  --jvm=-Dlab.workshop=8 --jvm=-Dlab.warmup=100 --jvm=-Dlab.ticks=220 \
  --jvm=-Dlab.capture=65536 --jvm=-Dlab.dispatch=true --jvm=-Dlab.orderReplay=true \
  --jvm=-Dlab.workshopReplay=true --jvm=-Dlab.census=true --jvm=-Dlab.mapReplay=true)
python3 scripts/chronos_maps.py "$proof"
python3 scripts/chronos_report.py "$proof/5-apply4-trace.json" /tmp/combined.html \
  --baseline "$proof/0-off-ticks.json"
```

`schedulerProof` compares every station after each turn and checks the order
markers against off. Its `sleep` entries count omitted visits **in the fixture**.
`globalSleep` includes the rest of the server. The scorer also checks every
map pixel, worker receipt, fallback and overlap. For separate coverage of
grouped queue cancellation, run `PredictionLaneTest` in AuramChronos. The
[moving item sensors](#moving-item-sensors) exercise grouped dispatch in game.

For a capture-free check, keep the same switches and use the first mirrored
order. Each of the 15 windows uses 320 ticks including warmup. The two middle
inline windows measure drift. One launch cannot establish a speedup.

```bash
order=off,apply0,apply1,off,apply0,apply1,apply2,apply4,apply0,apply0,apply4,apply2,apply1,apply0,off
trial=$(preview "$order" "${scheduled[@]}" --jvm=-Dlab.workshop=32 \
  --jvm=-Dlab.warmup=60 --jvm=-Dlab.ticks=260 --jvm=-Dlab.capture=0)
python3 scripts/chronos_maps.py --timing --csv combined.csv "$trial"
```

The CSV includes row completions and server-wide park, skip and write counts.
Compare `apply1` to `apply0` for the worker cost. Off changes the machine
settings as well. See [the combined replay](CHRONOS_WORKSHOP.md#scheduling-and-worker-overlap).

### Competing forecasts

Use the `preview` function and `scheduled` array above. Keep both bases and
eight copies. Two diagnostic cooking batches reserve the two available
slots before most new map previews. This is a pressure test, not a timing
trial. The first map is cold, the next reuses coordinates and the third
uses an unsupported scale.

```bash
pressure=$(preview off,shadow1,apply0,apply1,apply2,apply4,off "${scheduled[@]}" \
  --jvm=-Dlab.forecasts=true --jvm=-Dlab.jobs=2 --jvm=-Dlab.workshop=8 \
  --jvm=-Dlab.warmup=100 --jvm=-Dlab.ticks=220 --jvm=-Dlab.capture=65536 \
  --jvm=-Dlab.dispatch=true --jvm=-Dlab.orderReplay=true --jvm=-Dlab.census=true \
  --jvm=-Dlab.workshopReplay=true --jvm=-Dlab.mapReplay=true)
python3 scripts/chronos_maps.py "$pressure"
python3 scripts/chronos_report.py "$pressure/3-apply1-trace.json" /tmp/pressure.html \
  --baseline "$pressure/0-off-ticks.json" --excerpt
```

Check `windows[].pressure` under each launch. The scorer pairs the preview
at server tick start with the two cooking reservations due at the upcoming
world tick. It checks actual worker receipts, not just reclaimed slots.
`shadow1` must reclaim none. The only reservations allowed at export are
the final two cooking batches, if present. The standard replay still
requires an empty lane. For the [old production jar](CHRONOS_WORKSHOP.md#when-comparisons-fill-the-pool)
with the new smoke driver, add `--pressure-baseline` to the scorer to
require zero recoveries. Do not pass that flag to test a fix.

`/chronos status` reports current forecast reservations and cumulative
yields. The report separates these from actual list visits skipped. Run
`/chronos off` to clear the session. Omit `forecasts` and `jobs` for the
normal workshop and default limits.

### Open a sleeping box

Use a stopped **integrated** `world` from [Ground navigation](#ground-navigation),
the two matched jars and a fresh `series` directory. This hidden client runs
the same workshop and preview replay with one player. The fixture puts the
disposable player in creative mode. Spectators can read a menu without
moving the lid or taking anything. The client opens an extra box
twice, reads slot zero, shift-clicks the stack and
closes the menu. A hopper in the next chunk supplies both stacks.

```bash
scheduled_client() {
  local name=$1; shift
  local args=()
  for setting in "$@"; do args+=(--property "lab.$setting"); done
  python3 -B scripts/chronos_client.py --run --java "$java17" --jar "$jar" \
    --smoke-jar "$smoke" --world "$world" --output "$series/$name" --xmx 20G --timeout 1200 \
    --property auramchronos.sleep=true --property auramchronos.dispatch=true \
    --property lab.scheduler=true --property lab.stationary=true --property lab.areas=2 \
    --property lab.machines=0 --property lab.villagers=0 --property lab.drops=0 \
    --property lab.stagger=true --property lab.workshop=8 \
    --property lab.rows=OPEN,LOCKED,BLOCKED,FEEDING,BOTTLES,BREW,SMOKE,CAMPFIRE,RACK "${args[@]}"
}
scheduled_client menu site=explorer boxMenu=true warmup=240 ticks=220 capture=65536 settled=false \
  combined=true mapInterval=20 mapReplay=true dispatch=true orderReplay=true \
  workshopReplay=true census=true modes=off,shadow1,apply0,apply1,apply2,apply4,off switch=true
python3 -B scripts/chronos_maps.py "$series/menu/minecraft"
python3 -B scripts/chronos_compare.py "$series/menu/minecraft" --verify-machines
python3 -B scripts/chronos_report.py "$series/menu/minecraft/3-apply1-trace.json" box.html
```

Check `boxMenu` in each window. The client requests the menu at steps 40
and 140. The server signals the client to take the stack after 16 open
ticks. Packet arrival varies, so check the animation against the server's
actual menu transitions. The scorer checks both progress fields, every list
visit and each transfer, including the player's inventory. An open menu can
have a sleeping lid. A changed inventory alone must not wake the animation.
For a new trace, select the shulker boxes in Overworld chunk `20,0` and
compare `335 98 8` with `boxMenu.intervals`. The scorer checks each interval
against actual visits. It also checks the other workshop stations separately
so an unrelated sleeper cannot cover a discrepancy.
The latency here runs from the client request to seeing the expected stack.
Do not treat this instrumented run as a speed test.

For timing, keep the stationary observer in the saved game mode and remove
the extra box, interactions, map work and probes. The recorded comparison
used a spectator. Use the [mixed scheduler](#mixed-scheduler-trial) orders:

```bash
near=(site=workshop warmup=100 ticks=380 capture=0 settled=true)
scheduled_client nearA "${near[@]}" modes=off,prior,apply0,switch0,switch1,switch2,switch3,switch3,switch2,switch1,switch0
scheduled_client nearB "${near[@]}" modes=off,prior,apply0,switch2,switch0,switch3,switch1,switch1,switch3,switch0,switch2
scheduled_client nearC "${near[@]}" modes=off,prior,apply0,switch3,switch2,switch1,switch0,switch0,switch1,switch2,switch3
python3 -B scripts/chronos_switchback.py --nearby-player --scheduler "$series"/near{A,B,C}/minecraft
```

See the [menu results](CHRONOS_WORKSHOP.md#opening-a-sleeping-box) and
[stationary timings](CHRONOS_WORKSHOP.md#nearby-player-and-sleeping-machines).

### Route comparisons and live previews

Use `scheduled_client` and the stopped integrated world from
[Open a sleeping box](#open-a-sleeping-box). Leave the player stationary.
This time 40 villagers request routes while 144 machines run. Limit the
pool to two reservations to test what happens when a preview needs both.

```bash
scheduled_client routes site=explorer walkers=20 workstations=true change=0 edits=80 \
  settled=false capture=65536 warmup=140 ticks=220 searchDemand=true poiDeadlines=true \
  routeForecasts=true jobs=2 mapInterval=10 mapReplay=true combined=true dispatch=true \
  orderReplay=true workshopReplay=true census=true modes=off,shadow1,apply0,apply1,apply2,apply4,off
python3 -B scripts/chronos_maps.py "$series/routes/minecraft"
python3 -B scripts/chronos_compare.py "$series/routes/minecraft" --verify-machines
```

Read `routePressure` for each active window. `contested` counts previews
that found at least one route reservation. `starved` counts those that
found both slots occupied and got neither. `accepted` counts only worker
answers used **beyond** the slots already free. If a new job finishes late,
the reclaimed slot saves no work. `observedYields` counts route calls that
actually came back for a displaced answer. Some predictions never get a
second call. Route decisions always stay native. Use `--pressure-baseline`
only to score [the pre-fix build](CHRONOS_WORKSHOP.md#sharing-slots-with-villager-routes).
Omit `routeForecasts` and `jobs` for ordinary preview runs. `/chronos off`
clears the session.

### Production-only preview check

Stage a [private dedicated copy](#drive-it-manually) without `--run` or
`--smoke`. In **that disposable copy only**, add this KubeJS server script
under `kubejs/server_scripts/chronos_preview.js` before starting the server.
It creates ten maps, exports the trace and switches Chronos off. This is a
functional check, not a benchmark. Stop the server after the export finishes.

```js
let previewTick = 0
ServerEvents.tick(event => {
  previewTick++
  if (previewTick < 40 || previewTick > 140 || previewTick % 10 !== 0) return
  const server = event.server
  if (previewTick === 40) {
    server.runCommandSilent('chronos apply explorer')
    server.runCommandSilent('chronos workers 1')
    server.runCommandSilent('chronos capture 4096')
  }
  if (previewTick === 140) {
    server.runCommandSilent('chronos export')
    server.runCommandSilent('chronos off')
    console.info('Finished production map run')
    return
  }
  const maps = Java.loadClass('net.minecraft.world.item.MapItem')
  const world = server.getLevel('minecraft:overworld')
  const stack = maps.create(world, previewTick * 64, 512, 2, true, true)
  maps.renderBiomePreviewMap(world, stack)
  console.info('Rendered production map ' + previewTick + ': ' + stack)
})
```

Check `chronos status` for off, the startup log for the loaded Auram version
and the exported `chronos/*.json` for 80 `EXPLORER` bands in ten lifetimes.
Each accepted span needs a `Chronos-1` prediction with the same submission,
deadline and consumption tick. Late results are allowed. Check `lane.held`,
`lane.bytes`, `lane.queue` and `lane.running` are zero at export.

## Held map survey

Use an AuramChronos build containing `SURVEY`. The original 1.0.0 release
does not include it. Start with `/chronos off`, `/chronos apply survey`,
`/chronos workers 0`, then `/chronos capture 1024`. Equip a fresh scale-0
map near the center of a loaded flat area. Move with it, then run
`/chronos export`. Change to `/chronos workers 1` and repeat with a fresh
copy of the same starting state. Export before changing any setting, then
use `/chronos off`. Try `/chronos shadow survey` to compare without applying.
Scale 2 held maps stay native even though scale 2 **previews** have a separate
site. Small or uneven scans may produce no strips at all.

Run `python3 scripts/chronos_report.py <export.json> survey.html` and open
the file locally. Each strip row times the owner's work at first use. Select
an accepted row for its worker, queue time and deadline. Select `reused`
or `matched` for the count of selected corners versus reads in one update.
Those rows have no timestamps. A blank timeline for a summary is expected.
The strip chunk marks the read that triggered selection. The update summary
uses the map center. Neither indicates ownership of a chunk.

For the [matched replay](https://github.com/AuramMods/AuramChronos/blob/main/tools/README.md#compare-held-map-strips),
use the integrated `client_run` helper and stopped save from the ground
recipe. Compare ordered geometry and pixels before measuring. The timings
omit the geometry probe and span capture. See [Phase 4](CHRONOS_WORKSHOP.md#held-map-survey)
for what the first equip and subsequent updates measure.

### Production-only survey check

Use the `pack`, `jar` and `java17` variables from the paired replay. Set
`world` to a stopped, disposable flat dedicated seed with the test area
already generated. This check replaces blocks, creates maps and summons
an item. Never run it in a player save. Stage a copy without `--smoke`:

```bash
lab=$(python3 scripts/chronos.py "$jar" --java "$java17" --world "$world" \
  --jvm=-Dmixin.debug.export=true \
  --jvm=-Dmixin.debug.export.filter=net.minecraft.world.level.biome.BiomeManager)
```

In **that copy only**, put this in `kubejs/server_scripts/chronos_survey.js`.
The script supplies inputs to the production mod. The `ServerPlayer` never
joins. This checks the binding without the lab mixins, not network play.

```js
let surveyStep = 0
ServerEvents.tick(event => {
  surveyStep++
  if (surveyStep < 40 || surveyStep > 100 || surveyStep % 10 !== 0) return
  const server = event.server
  if (surveyStep === 100) {
    server.runCommandSilent('chronos export')
    server.runCommandSilent('chronos off')
    console.info('Finished production survey')
    return
  }
  const world = server.getLevel('minecraft:overworld')
  const maps = Java.loadClass('net.minecraft.world.item.MapItem')
  const ServerPlayer = Java.loadClass('net.minecraft.server.level.ServerPlayer')
  const GameProfile = Java.loadClass('com.mojang.authlib.GameProfile')
  const player = new ServerPlayer(server, world, new GameProfile(UUID.fromString('a2e53921-9186-4d9c-a56f-c67b3101d453'), 'SurveyQA'))
  const center = surveyStep === 70 || surveyStep === 80 ? 456 : 328
  player.setPos(center, 80, 8)
  const stack = maps.create(world, center, 8, 0, true, false)
  const data = maps.getSavedData(stack, world)
  if (surveyStep === 50) {
    server.runCommandSilent('chronos apply pickup')
    server.runCommandSilent('chronos apply bottles')
    server.runCommandSilent('chronos apply survey')
    server.runCommandSilent('chronos workers 1')
    server.runCommandSilent('chronos capture 4096')
    server.runCommandSilent('setblock 335 240 0 minecraft:hopper[facing=east]')
    server.runCommandSilent('setblock 336 240 0 minecraft:barrel')
    server.runCommandSilent('setblock 335 240 2 minecraft:brewing_stand')
  }
  if (surveyStep === 60) {
    server.runCommandSilent('summon minecraft:item 335.5 241.375 0.5 {NoGravity:1b,Motion:[0.0d,0.0d,0.0d],Item:{id:"minecraft:carrot",Count:1b}}')
    server.runCommandSilent('item replace block 335 240 2 container.0 with minecraft:potion')
  }
  stack.getItem().update(world, player, data)
  console.info('Production survey ' + surveyStep + ' ' + data.centerX + ' ' + data.centerZ)
})
```

Launch the server and queue the commands at startup so both chunks tick:

```bash
(cd "$lab" && { printf '%s\n' 'chronos status' 'forceload add 335 0 336 0'; cat; } | \
  "$java17" -Xms2G -Xmx12G -Djava.awt.headless=true -Dmixin.debug.export=true \
  -Dmixin.debug.export.filter=net.minecraft.world.level.biome.BiomeManager @lab.args nogui)
```

After `Finished production survey`, enter `data get block 336 240 0 Items`,
`data get block 335 240 2 Items`, `chronos status` and `stop`. Expect one
carrot in the barrel, a potion in the stand, and Chronos off. Inspect
`chronos/*.json` for five update summaries, no dropped records and an empty
lane. Check that every accepted strip has the same submission, deadline and
use tick. Native reads at the second origin are valid. Check the actual
`getBiome` loop and source call in the [porting guide](CHRONOS_PORTING.md#reuse-a-held-map-corner):

```bash
"${java17%/*}/javap" -c -p "$lab/.mixin.out/class/net/minecraft/world/level/biome/BiomeManager.class"
```

## Workload controls

Pass `--jvm=-Dlab.NAME=VALUE` to the server or `--property lab.NAME=VALUE` to
the client. Seed 104729. Default three bases at X 328, 424 and 520, Z 8.
The fixture drives real `Sensor.tick` calls on stationary NoAI villagers with
independent sensor timers. It never calls their sort directly. Full stationary
carrot stacks cannot be picked up. Machines and controls tick in the world.
This deliberately favors stable lists. It does not measure ordinary village AI.

| Property | Default | Experiment |
|---|---:|---|
| `areas`, `villagers`, `drops`, `machines` | 3, 10, 160, 16 | Use one area for a dense base or several for spread. Set villagers and drops to zero for machine-only testing. |
| `warmup`, `ticks` | 80, 240 | Per phase. Use multiples of 20 and the same warm-up for each comparison. Reverse phase order in another process. Allow enough `--timeout` for all phases. |
| `sensorCalls` | 1 | Increase for repeated eligibility and saturation. A whole cadence is withheld during warm-up. |
| `modes` | `off,observe` | Ordered windows. `trace` observes up to 65,536 spans. `shadow4` includes cooking batches. `apply0` uses the same cache validation without workers. `stock` skips the Chronos API but leaves the mixins installed. Do not mix stock with Chronos controls. |
| `site` | original sites | Use `items` to isolate the sensor, `ground` for navigation, `poi` for villager searches, `workshop` for machine reads, `forage` for moving item sorts, `explorer` for map previews or `survey` for held map corners. In the ground lab `apply0` is lazy and `memo` builds a table on the owner. |
| `heldMap` | unset | Integrated interaction replay: one scale (0–4) or `none` per window, comma-separated. Use `mapProof=true` with `mapGeometry=NATIVE` for each window to record ordered positions and pixels. |
| `mapInterval` | 0 | Generate one new preview every N ticks, including warm-up. Use `site=explorer`. |
| `mapReplay`, `mapCensus` | false | Change the first two maps' biomes and test scale 1, or measure a second isolated reference calculation. Leave both off for timing. |
| `boxMenu` | false | [Open a sleeping box](#open-a-sleeping-box) in the integrated scheduler replay. Requires a stationary player and the order probe. |
| `poiReplay`, `workstations` | false | Check ordered native POI behavior before measurement, or place six composters per village for real positive queries. |
| `jobs` | 256 | Override the held job limit in all-site runs. Try 12 to force overload. |
| `parity`, `controls` | false | Record owner observations and cooking boundaries, or exercise permissions, command changes, export and disable. Keep both out of timed runs. |
| `disturb`, `switch` | false | With 160+ ticks replace and tag a stack, cross a chunk and repeat detector calls. `switch` closes and reopens the integrated save with the last mode active. |
| `mixedInterval` | 0 | Every N measured steps visit an Overworld or Nether chunk and exercise a zombie attack. Includes intentional synchronous generation in the fixture, not in Chronos. |
| `interact` | false | Integrated only. Select the Kitchen Sink origin, visit bases every 200 ticks, request furnace menus and make a Nether trip. Requires at least one machine. Keep separate from parity and switch tests. |
| `local` | false | Pair with `interact=true` and `areas=1` for a soak. Keep the player at the first base. Just logging in to the origin lobby does not keep a distant base loaded. |
| `navigation` | false | Dedicated cost probe. Use one villager per base, no drops or machines and `modes=off,off`. Every five ticks compare the native ground search with copying block state IDs on the server. Run `python3 scripts/chronos_compare.py DIR` without flags for CPU µs/query and route and terrain hashes. No worker touches a path evaluator. |
| `capture`, `retained` | 32768, false | Use zero spans for timings. Request collection between phases for a post-GC heap proxy. |

Use [the port guide](CHRONOS_PORTING.md) before extending coverage. Compare
[first-pass results](CHRONOS_RESULTS.md) and [ground navigation](CHRONOS_GROUND.md)
before judging performance.
