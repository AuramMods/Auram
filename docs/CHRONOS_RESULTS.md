# Chronos first-pass vanilla acceptance record

Build 2057 shipped Core 1.0.421 with Chronos off. The measurements here are
historical. For the subsequent AI operation see [ground navigation](CHRONOS_GROUND.md).

**Decision: keep it off.** The server used overlapping worker answers in Auram.
That proves the call path works. It does not show that adding workers improves
ordinary server ticks. All gameplay tests used isolated copies, not live saves.
Use the [lab](CHRONOS_LAB.md) and the [offline trace](chronos-example.html) to
repeat the experiment. See [porting](CHRONOS_PORTING.md) for the internal API.

## What runs

| Site | Replaced in apply | Still native or rejected |
|---|---|---|
| Vanilla villager, nearest items | A stable order for 32–2,048 exact item entities with untagged carrot stacks. Zero workers computes on the owner. Positive workers use a prior encounter and poll at the next expected scan. Both can reuse a validated order. | Actual query, visibility, wants, pickup and brain. Check list type, exact lifetime and encounter order, coordinates, dimension, deadline, item guards and every adjacent comparison including ties. Cold, late, moved, unsupported or invalid answers use the original sort. |
| Nearest living entities | Shadow comparison only. | Keep the installed living sensor path, including Cubism. Sable can change distance semantics. Do not assume copied Euclidean distances alone are authoritative. |
| Daylight detector | Skip the body on eligible calls outside the 20-tick boundary. | Native on the boundary. No world scan, rescheduling or extra clock. This is a guard, not a wake index. |
| Vanilla hopper | Update cooldown and last tick eagerly while locked or before the transfer boundary. | Native transfer, neighbor access and unlock when due. No cached inventory state. |
| Furnace and smoker | Same bounded recipe kernel. Replace only a verified single progress write. Owner keeps burn and progress current. Shadow computes batches, never publishes future counters. | The pack resolves iron to `atum:iron_ingot`. Reject that recipe. Smoke beef with plain coal. Keep fuel, completion, XP, output, notifications and extra callbacks native. Idle furnaces still run their tail callback. |
| Other operations | None. | Random and scheduled block ticks, crops, redstone propagation, full entity ticks, pathfinding, mod machines, networks and offline progress. Aliases, services, bridges and energy are synthetic tests only. |

Visible fields, cached handlers and the installed Adapt, Psychedelicraft and Vapor
hooks rule out skipping a whole furnace tick. **No deferred live ticks** means
no wake debt to drain on save, removal, reload or disable. Treat the 100-step
examples as arithmetic and replay tests, not a 100× measured speedup. The
detector and hopper guards have no demonstrated advantage over their cheap
native bodies. No recommendation to replace those bodies by default.

## Replay evidence

December 16, 2026. Minecraft 1.20.1, Forge 47.4.10, Azul Java 17.0.21 on a
16-logical-CPU Apple M4 Max, 128 GiB. The original timing series used pack content
base `a89373fc` (Cubism `0.4.0-auram.4`, Sable `2.0.5-port.1-auram.2`, ProjectE
`PE1.0.1`). The experiments used isolated copies and reobfuscated artifacts,
not the stock jar with the same version number. Each dedicated `lab.json`
records the launch and staged hashes. The integrated harness records `run.json`.
These are lab exports outside `performance/benchmarks`, not spark profiles.

| Capture ID | Procedure and result |
|---|---|
| `client6` | Full hidden integrated client, lab recipe with disturbances and world switch. Exit 0. All five non-off phases matched all 493 observation rows each. Reopened with all sites off and no surviving Chronos threads after 60 ticks. |
| `client6/5-apply4` | 384 item sorts: 85 accepted worker answers, 43 cached, 97 cold, 106 stale, 50 stack and 3 moved. **21 accepted overlap pairs** across workers and chunks, maximum 37.959 µs. One worker: 85 accepted and zero overlap pairs. |
| `client6/2-shadow4` | 334 item orders matched, 50 rejected stacks and 384 living orders matched. 474 cooking batches, 2,370 forecasts, 2,340 checked against the same arithmetic on matching next inputs, 30 unverified or pending. No second live effect. |
| `client6/5-apply4` | 807 detector sleeps, 48 wakes. 512 locked hopper sleeps, 8 eager countdowns, 63 native. 2,370 eager smoker writes, 15 completion and 15 interrupted. 3,127 furnace recipe rejections and 2,400 idle callbacks. |
| `pressure3` | Minimal Forge, 3 bases × 48 villagers × 512 drops per base, 200 warm-up, 160 measured, six modes as in the lab with `controls`, `parity` and `jobs=12`. All 493 rows matched each. Four workers: 12 held at peak, 602,112 estimated bytes held at end, 1,051 job-limit refusals, 38 accepted answers and 38 overlap pairs. |
| `mixedA` → `restart5` | Dedicated Auram, 3 bases, 24 villagers, 512 drops and 10 machines per base. `off,observe,apply4`, 200 warm-up, 160 measured, `mixedInterval=80`, controls, parity and disturbances. Two attack successes and two dimension visits, 23,040 sensor timer calls and 9 outputs per phase. Both candidates matched 493 rows. 120 accepted worker results and 20 overlap pairs. On restart with Chronos off: burn 641, progress 60/100, 16 beef, 25 coal, 1 cooked beef, 1 recipe use, exactly as saved. |

For these checks run `python3 scripts/chronos_compare.py DIR --verify` on each
paired directory. The original `N-mode.csv` contains 13 boundary observations and
160 × 3 per-base rows. The fixture compares machine counters and stack counts, wanted
item index and living memory positions, not a byte-for-byte world hash. Its
sensor timers tick on stationary villagers, including a withheld cadence. The
fixture drives 18 extra furnace calls per base, not a full ProjectE build.
The controls check command permissions, inspect, export, reset and disable.

`client6/0-off.csv` records one 100-step delta ending at burn 1,500 and progress
101, checked against 100 real calls. It records menu and cached-handler views on
both sides of completion, hopper extraction and unlock after 100 locked calls,
7 XP and one denied fuel event, expiry, cooling, a returned bucket, an in-place
tag edit and blocked output. Tests also cover tie stability, rejection, topology
changes, capacity, reversed completion, failure and retirement. This does not
certify arbitrary recipes, unrelated transformers or every nested callback.

`N-mode-trace.json` gives the counters and monotonic times. Overlap means the
intersection of two kernel intervals on distinct workers and chunks, **both**
consumed at their deadlines. It is not a CPU sample or time saved. In
`client6/5-apply4`, 203 submissions cost 4.879 ms copying on the owner, 9.809 ms
worker CPU (5.788 ms not credited to consumed results), 30.7 ms mean queue delay
including staging to tick end, and 2,308,096 estimated bytes held at capture.
Unused includes pending answers. The 20-tick lead is a prediction, not permission
to add calls. The longest observed quiet cooking run was 198 consecutive steps.

## Reproduce the timings

The [window data](chronos-windows.csv) is the output of
`python3 scripts/chronos_compare.py DIRECTORY --csv RUN` with one header. Run IDs
below identify directories, not releases. Use `--table` for a readable summary.
Use the [lab commands](CHRONOS_LAB.md), not a production world. For the dedicated
series, first stage a stopped seed world with no probes or machines. Each timed
process starts from another copy of that same world, not the last timed save.

```sh
run() {
  python3 scripts/chronos.py "$jar" --java "$java17" --smoke "$smoke" --run \
    --timeout 1800 --jvm=-XX:ActiveProcessorCount=4 --jvm=-Dlab.capture=0 "$@"
}
seed=$(run --jvm=-Dlab.modes=off --jvm=-Dlab.areas=3 --jvm=-Dlab.villagers=0 \
  --jvm=-Dlab.drops=0 --jvm=-Dlab.machines=0 --jvm=-Dlab.warmup=100 --jvm=-Dlab.ticks=120)
allA=$(run --world "$seed/world" --jvm=-Dlab.modes=off,observe,shadow4,apply0,apply1,apply4 \
  --jvm=-Dlab.warmup=400 --jvm=-Dlab.ticks=400 --jvm=-Dlab.areas=3 \
  --jvm=-Dlab.villagers=24 --jvm=-Dlab.drops=512 --jvm=-Dlab.machines=10)
python3 scripts/chronos_compare.py "$allA" --table
```

Dedicated flat seed 104729, view and simulation distance 4, 2–12 GiB heap,
569 staged jars including the fixture. Four **JVM-visible processors**, not
affinity, a CPU quota or a physical four-core measurement. The integrated
client used all 16 logical processors. No accessible 36-core host. Do not
extrapolate these numbers to either physical target. The host also ran other
work, including the integrated soak during the dedicated series. Origin preparation
and background generation continued during some nominally stationary windows.
No spike is excluded as generation without attribution.

| Run | Changes from `allA` (counts per base) |
|---|---|
| `allB` | Reverse the six modes in a fresh process. |
| `stockA` | Original pack Core jar, `stock` six times. Same fixture, no Chronos hooks. |
| `traceA` | `off,trace,apply2,apply8,trace,off`. Trace records up to 65,536 calls. |
| `idleA` | `off,observe,apply0,apply4,observe,off`. One base, 60 machines, no villagers or drops. Twenty empty, 40 active, not an empty world. |
| `itemsA`, `itemsB` | `site=items`, `off,observe,apply0,apply4` then reversed. Two bases, 32 villagers, 1,024 drops, 10 machines, 600 warm-up and 640 measured ticks. |
| `cpuA` | As `itemsA`, with Core 1.0.420, `off,apply0,apply4,apply4,apply0,off`, 360 warm-up and 440 measured ticks. Interrupted after four complete windows. |
| `navfull` | Core 1.0.420, `navigation=true`, `off,off`, two bases, one villager each, no drops or machines, 400 warm-up and 600 measured ticks. `navmin` uses `--minimal`, 16 visible processors, a fresh world and 100 warm-up / 160 measured. |
| `interact2` | Integrated interaction recipe in the lab. Four 800-tick windows with travel, combat and deliberate generation, 200 warm-up each. |
| `soak4` | Integrated `interact=true`, `local=true`, `retained=true`, `capture=0`, `mixedInterval=2000`, one base, 8 villagers, 128 drops, 12 machines, six `apply4` windows, 200 warm-up and 12,000 measured ticks each. |

**Read the units before comparing.** Each row is one window. Blank means no
measurement. `N-mode-ticks.json` contains the server's `tickTimes` in ns,
reported as nearest-rank MSPT and counts above 50 and 100 ms. Below 1,000 ticks
p99.9 is the maximum. The first tick includes fixture reset. Owner CPU and
allocated KiB are server-thread deltas per tick from the post-reset START probe
to END. Process CPU is **all** JVM threads, ms per START-to-START interval,
excluding the initial interval. It includes rendering on the integrated client.
GC ms/tick is the change in collector MXBean time during the owner window, not
a pause histogram. `Post-GC request MiB` samples used JVM heap after requesting
collection between windows. It is neither a live-set census nor proof of a leak.

Sensor time is elapsed ms/tick around the two sensors including timer checks,
queries and downstream work. The newer `Sensor CPU ms/tick` measures server-thread
CPU over the same probes. `Order checks` times only the lifetime, position and
adjacent-comparator checks on ready answers (including cached and inline). It
excludes stack eligibility, copying and list writes. `Sensor calls` in `N-mode-work.json` counts timer
invocations, **not** completed sorts. `Item sorts` and `Candidates` are actual
calls and list lengths summed from `N-mode-trace.json`. `Item sort µs/call`
includes failed predictions, capture, validation and fallback, but not the query.
`Smelts` counts final output items after starting empty. Rates use observed TPS,
which can briefly exceed 20 during catch-up. `Lookup` is an owner read. `Menu`
uses `interactions.json`, client use to observed screen, including tick scheduling.
`accepted` counts first uses only. `cached` counts revalidated reuse. Lane CPU
and copy columns are ms **per window**. Zero workers run inline. Queue time
includes staging, and held bytes are an estimate at export, before retirement.
Shadow also submits cooking batches, so lane jobs are not always sensor jobs.

## Steady-state decision

Two processes with opposite mode order (`allA` / `allB`). Each 400-tick
window delivered 57,600 sensor calls and 60 outputs (144 and 0.15 per tick).
Each instrumented window saw 1,440 real item sorts and 737,280 candidates.
No candidate count is inferred for off. The different processes did not have
identical timer phases or background loads.

| Mode | Tick p95, ms | Ticks >100 ms | Owner CPU ms/tick | Process CPU ms/tick | Item site elapsed ms/tick | Both sensors elapsed ms/tick |
|---|---:|---:|---:|---:|---:|---:|
| Off | 67.26 / 114.65 | 8 / 34 | 21.21 / 21.20 | 276.90 / 145.24 | — | 2.05 / 3.31 |
| Observe | 69.05 / 72.03 | 3 / 8 | 19.04 / 20.88 | 285.54 / 157.71 | 1.107 / 1.231 | 3.13 / 3.10 |
| Shadow, 4 | 51.76 / 82.37 | 7 / 12 | 20.71 / 22.82 | 218.42 / 163.59 | 1.415 / 2.213 | 2.78 / 3.95 |
| Apply, inline | 68.60 / 90.11 | 5 / 8 | 20.50 / 20.29 | 188.70 / 195.50 | 0.809 / 0.896 | 2.48 / 2.83 |
| Apply, 1 | 75.97 / 100.53 | 13 / 21 | 19.41 / 21.31 | 160.23 / 346.62 | 0.831 / 0.833 | 2.44 / 2.78 |
| Apply, 4 | 58.45 / 89.93 | 3 / 15 | 19.45 / 22.90 | 173.75 / 249.62 | 0.963 / 1.324 | 2.68 / 3.12 |

The item column is `stats.ITEMS.nanos / 400 / 1e6`, server thread. In
`allA/1-observe` the other sites cost 0.062 (furnace), 0.042 (hopper), 0.038
(smoker), 0.038 (living sort) and 0.005 (detector) ms/tick. Those are inclusive
site times, **not** wholly replaceable work. Even eliminating every observed
detector call could not justify a separate wake index. Locked hoppers and
detectors already have constant-time guards. The 1,185 shadow batches per run
cost 15.43 / 15.66 ms of worker CPU per window, without replacing a write.

One worker reduced measured item-site time relative to observe by 0.275 / 0.399
ms/tick. Inline reuse was faster in A and slower in B. In `allA/5-apply4`, 166
orders came from workers, **1,058 from cache**, 72 were cold and 144 stale.
In `allB/0-apply4` a copy-budget refusal added one cold call. Four workers
did not consistently beat even observe at the site. End-to-end process CPU
changed direction and the reverse run fell to 14.83 TPS with four workers
versus 16.96 off. Neither the 25 ms p95 target nor the spike or CPU targets
were demonstrated. No host gets a default worker recommendation.

**Overhead controls.** `stockA` alone ranged from 39.12 to 61.90 ms p95 and
16.64 to 20.45 ms owner CPU/tick. The two off windows above both used about
21.2 ms owner CPU. Do not claim zero disabled overhead from these different
processes. In `traceA` the two 20,934-span captures used 24.38 and 17.36 ms
owner CPU/tick versus 23.84 and 16.93 in the adjacent off windows. The 2- and
8-worker windows both accepted 170 orders and reused 1,054. Neither met the
tick target. In `idleA`, off p95 itself fell from 44.71 to 11.63 ms across the
run. Both apply modes exceeded 25 ms. Comparing only the first and last windows
would mistake warm-up for a scheduling improvement.

## Dense item-only runs

`itemsA` and `itemsB` reversed phase order in fresh processes. Each window
delivered 81,920 sensor timer calls and 60 outputs in 640 ticks. Each enabled
window handled 2,048 item lists with 2,097,152 candidates. All modes sustained
about 20 TPS. Unlike `allA/B`, only the item operation was enabled.

| Mode | Item site µs/call, A / B | Both sensors ms/tick, A / B | Server p95 ms, A / B |
|---|---:|---:|---:|
| Off | — | 2.85 / 3.50 | 56.66 / 52.47 |
| Observe | 397.96 / 456.02 | 3.02 / 3.27 | 51.52 / 51.51 |
| Apply, inline | 250.42 / 298.77 | 2.16 / 2.77 | 40.34 / 60.21 |
| Apply, 4 | 287.58 / 324.15 | 2.55 / 2.95 | 51.10 / 79.84 |

Inline saved 0.69 / 0.73 ms per tick across both sensors versus off. Four
workers saved 0.30 / 0.55 ms, but cost 0.39 / 0.18 ms more than inline. They
provided 150 / 149 new orders and reused 1,706 / 1,705. In A, 192 submissions
cost 4.84 ms of owner copying and 16.76 ms of worker CPU over the **whole**
window. In B those costs were 42.89 and 19.06 ms. Even a free worker sort
would not eliminate validation, cold native sorts or copying. For stable lists,
test `apply items` with **zero** workers first. Do not infer a server-wide
gain: changing the order reversed the p95 result and the host was busy.

`cpuA` added server-thread CPU measurements. It overlapped an integrated client
launch and was interrupted before the reverse inline and off windows. The CSV
keeps the four completed windows only. Each delivered 56,320 sensor calls and
40 outputs in 440 ticks. Sensor CPU was 2.044 ms/tick off, 1.823 inline, then
2.148 and 1.794 with four workers. The two worker windows each accepted 147
orders and reused 1,069. Checking 1,344 ready orders took 53.37 and 55.90 ms
on the owner (39.7 and 41.6 µs/check). Worker computation cost another 14.69
and 16.34 ms of CPU per window. The two worker windows differed more than the
apparent inline saving. This is a cost breakdown, not a balanced replication.

## Next candidate: ground navigation

`navfull` compares a real server-thread `PathFinder` with `WalkNodeEvaluator`
(256 visits, range 24, tolerance zero) to a **partial** copy. A villager must go
six blocks east around a wall. The fixture measures one request per base every
five ticks and alternates which measurement runs first. Both windows returned
the same 13-node relative route (hash −444930909) on the same 1,445 cell IDs
(hash 1483709629). `navmin` got those hashes too. To reproduce the table, run
`python3 scripts/chronos_compare.py DIR` and read `navigation` for each window.
Times are owner CPU µs/query, not elapsed tick time. Client startup overlapped
these probes. Do not compare the two configurations as a mod overhead estimate.
`navfull` wrote both windows and its completion marker but stalled at
`Saving worlds` during shutdown. The server thread was in `managedBlock` with
no Chronos thread. I stopped that disposable process after collecting a thread
dump. These are search measurements only, not a clean shutdown or save test.

| Capture | Queries per window | Search mean | Search median | Copy mean | Copy median |
|---|---:|---:|---:|---:|---:|
| `navmin` | 64 | 434 / 424 | 398 / 397 | 152 / 116 | 155 / 101 |
| `navfull` | 240 | 733 / 709 | 683 / 656 | 112 / 104 | 116 / 93 |

This is enough work per search to investigate a **copied ground graph** next,
not enough evidence to move it. The 17×17×5 copy contains only block state IDs.
It cannot certify all visited cells, shape and fluid reads, entity-specific
costs, mod callbacks, tie order or revision coverage. It excludes region setup,
validation and the worker search itself. The fixture knows the destination in
advance. A real request may not. Keep live navigation native.

There is also no evidence here for how frequently this matters in ordinary play.
For context only, two earlier spark CPU captures had no sampled `PathFinder`,
`WalkNodeEvaluator`, `PathNavigation`, `NearestItemSensor`, `NearestLivingEntitySensor`
or `AcquirePoi` frames on `Server thread`. These were #99
`idle_capture_3/server.sparkprofile` (2,367 ticks) and #104
`idle_capture_3/repeat/server.sparkprofile` (2,413 ticks). Absence from the
sample is not zero cost. They are not baselines for this lab. Reproduce with
`performance/perf inventory`, `performance/perf ingest --only idle_capture_3`,
`performance/perf report idle_capture_3`, then for each ID in that index:

```sh
performance/perf info "$id"
performance/perf top "$id" --thread '^Server thread$' --by total --per tick \
  --grep 'PathFinder|WalkNodeEvaluator|PathNavigation|NearestItemSensor|NearestLivingEntitySensor|AcquirePoi'
```

## Travel and interaction

`interact2` opened all 60 menus, 15 per window. Each window delivered 57,600
sensor timer calls, 120 outputs, four attack successes and four generation visits.
Menu p95 in order was 1,130.04, 177.84, 195.53 and 122.41 ms. With 15 probes
that is the slowest request. Tick p95 was 135.57, 93.33, 80.21 and 68.51 ms.
The last off window beat both four-worker windows. Maxima of 4.52–8.15 seconds
include forced travel and generation. Do not claim an interaction win.

Rebuild the [example](chronos-example.html) with
`python3 scripts/chronos_report.py 2-apply4-trace.json example.html --excerpt --baseline 3-off-ticks.json`
from the pack root using the paths in `interact2/minecraft`. The first 4,096
recorded calls contain 75 accepted orders, 24 overlapping pairs (18.50 µs max),
72 stale answers and 15 wakes. The remaining 27,638 calls contributed counters
only. The excerpt selects representative ticks and retains the capture totals.
The complete window used 79 worker answers, not 75.

## Long run

`soak4` ran for 4,074 seconds including startup and shutdown. All six 12,000-tick
windows finished. Each produced 136 outputs, 192,000 sensor calls, 4,800 item
lists with 614,400 candidates, six successful attacks and six dimension visits.
All 1,794 menu probes opened, with window p95s from 58.41 to 94.57 ms.
Each window accepted 19 orders, reused 4,757 and rejected 16 stale results.
All 24 submissions finished per window. Peak held jobs stayed at eight and
estimated bytes at each window end stayed at 106,496. Post-collection-request
heap ranged from 9,868 to 10,302 MiB. The fixture resets the lane between
windows. This tests repeated retirement, not an hour of uninterrupted retention.

The client shared the host with the dedicated series and other work. Tick p95
ranged from 17.35 to 43.02 ms, with 197 ticks above 100 ms across 72,000 ticks.
The slowest tick was 8.20 seconds. Visits intentionally exercise generation. We
did not attribute every spike or measure a separate off soak. Earlier attempts
without a nearby player lost their fixture tickets and are excluded, not wins.

## Replay on Core 1.0.420

Pack content base `4a7f8435`, Core base `f863bd03`. The extra probes cover
100 wheat random ticks and the next RNG value, a scheduled lamp turning off
and a nested smoker invocation during fuel cancellation. `client7` failed in
the loading overlay before entering a world. The same binaries reached the
world and reopened successfully in `client8`, but **failed** the first row of
the paired comparison. All 494 subsequent rows matched. The outdoor wheat
control changed age and RNG cursor even in observe mode.

The transformed `BlockBehaviour.BlockStateBase.randomTick` calls Serene Seasons
`SeasonalCropGrowthHandler.onCropGrowth`. Out of season, it can cancel the call
using the level RNG **before** the crop consumes its supplied RNG. The revised
fixture uses vanilla glass two blocks above the wheat, clear of the lamp. The
greenhouse alone passed minimal Forge (`glassmin`), but in `client9` Crop
Critters replaced growing wheat with `cropcritters:crawl_thistle` during the
**off** phase. The probe then tried to read a wheat age from a thistle.

The transformed `CropBlock` increases the chance of weeds with crop age. The
final control plants age-zero wheat before each of 100 calls, not one plant
grown to maturity. It calls the transformed method, fails on replacement or no
growth, and compares all 100 ages and the next random value. No mod settings,
world RNG or production code changed to force a match. This does not certify
outdoor seasonal growth or mature crops.

In minimal Forge (`seedling`), all five comparisons matched 495 rows each.
One and four workers each supplied 72 orders. Four workers produced 31
overlap pairs. `client10` stopped after the off window when the test session
was interrupted. It provides no paired result.

## Release build 1.0.421

Core commit `dc033af15cab419e688bd9896553b891cdb968ba` passed a clean bundled
build, reobfuscation and all 338 tests, including 13 Chronos tests. All 28
pack tests passed. The runtime archive differs from the `seedling` build only
in its manifest and `mods.toml`. The smoke fixture is not in the runtime jar.

`release421min` used the six-mode lab recipe with `--minimal` and
`--jvm=-Dlab.disturb=true`. All five comparisons matched 495 rows each. One
and four workers each supplied 81 orders, with 66 overlapping pairs on four
workers. A second process opened the stopped save with Chronos off. The smoker
still had 641 burn ticks, progress 60/100, 16 beef, 25 coal, one cooked beef
and one recipe use.

`client421` loaded the same runtime and smoke hashes in full Auram. All five
comparisons matched 495 rows each. One worker supplied 70 orders with no
overlap. Four workers supplied 70 orders with **16 overlapping pairs** across
chunks. Of 384 item sorts, 44 more reused a cached order. The rest fell back
to native: 98 cold, 119 stale, 3 moved and 50 stack rejections. All 217 jobs
completed. The client reopened the world with all sites off, checked it after
60 ticks and exited successfully.

## Artifact ledger

SHA-256 of the tested reobfuscated files. Version strings alone cannot identify
an experimental build. Dedicated copies use `mods/Auram.jar` and `mods/chronos-lab.jar`.
Integrated copies use `mods/AuramCore-memory-fixture.jar` and `mods/auram-memory-smoke.jar`.
The original timing build used Core base `a8989389`. Pack commits during the
series changed the lab tools, not Minecraft content. Smoke changes added player
setup and menu probes, not runtime code.

| Artifact | SHA-256 |
|---|---|
| `minecraft/mods/AuramCore-1.0.419.jar` (`stockA` only) | `3fa4b7da8a6716dbd3e70fc95dc1871a40839dc821f8bd05829096c0abf3c03f` |
| `build/libs/auram-1.0.419-all.jar` (other original runs) | `886fa0d03dad72716dc9290a1002bdef70077d84bd09a1b3e8d7cf8599159b27` |
| `build/libs/auram-1.0.419-smoke-test.jar` (`pressure3`, seed) | `3ef6719970574232a6958c4e9656a5b48cee0fdd5ef623aec272dbfa9c8354de` |
| Same smoke path, `mixedA` | `95a151b5e8127c94ca41a552593f66350c8cb69021a7f02a919f32e29901d583` |
| Same smoke path, `client6`, `idleA` | `dcb6402a14c141f03bcc9689c5e5fb84ca99dae6a4ad81298857b9a65034435d` |
| Same smoke path, `restart5`, `interact2`, `soak4`, `traceA`, `stockA`, `allA/B`, `itemsA/B` | `e79b847721ee63481fdc6bd3e68358457fd9f119c04ee3e499f1ee0a16be9e82` |
| `build/libs/auram-1.0.420-all.jar` (`client7/8`) | `54a61e92c7f788d41527f171193e0aa95087725063b1afefa92d1fb2ab3d3159` |
| `build/libs/auram-1.0.420-smoke-test.jar` (`client7/8`) | `6d789ddc519c2726aa799df99fad293586b11099b98bb8ca6630449327c671c7` |
| Core 1.0.420, `navmin`, `navfull` | `6b000153ca3209157de38c05e4c02a65c051f35eff3b34b921b86eda4f5271cf` |
| Smoke 1.0.420, `navmin`, `navfull` | `de0d790ff8cd7aeffaddfac58ddcae105150c8e33bb23ab6a89b836489019a1a` |
| Core 1.0.420, `glassmin`, `client9`, `cpuA` | `19992dc6889ffede0506212e25673e1455a03f6666ea9166d1c82cc3dc32f85f` |
| Smoke 1.0.420, `glassmin`, `client9`, `cpuA` | `4aecee3b2f0d501a261f408f9db787ca7847eca923b4d35ae885569ccd93bbc0` |
| `build/libs/auram-1.0.420-all.jar` (`seedling`, `client10`) | `7c9919e2483aba6e1beea96a8d78bfbf8a64ba89d5275d78388bd0fb5b1feaef` |
| `build/libs/auram-1.0.420-smoke-test.jar` (`seedling`, `client10`) | `366f5a21475507d506b729564d3f85e08fcfb5dd29b725ffb630ecaf95efd052` |
| `build/libs/auram-1.0.421-all.jar` (`AuramCore-1.0.421.jar`) | `76d3028c46cb660ee8f951db45ae67b9eee899dbed56feb293ad9834250e503d` |
| `build/libs/auram-1.0.421-smoke-test.jar` (test only) | `d04775fd719a01c43f4b610de860024ebb740633579f96449f91896b211c417c` |
