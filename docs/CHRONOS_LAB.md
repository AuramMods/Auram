# Chronos lab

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

Use a separate checkout of this pack and AuramCore. For the paired replay,
build the matching runtime and smoke jars from the same Core source. For manual
experiments, the published AuramCore 1.0.421 jar works without the smoke jar.
Use the project's Gradle JDK and a
Java 17 executable for Forge. The Python runner requires 3.11+, the pack's
`server/libraries` and, for dedicated Auram, the local `text2speech-1.17.9.jar`
from Prism (override with `--narrator /path/to/text2speech-1.17.9.jar`).
Commands below start in the pack root. Do not use a live instance as the lab.

```sh
pack=$PWD
core="$HOME/development/workspace/AuramMods/AuramCore"
java17=$(find "$HOME/.gradle/jdks" -path '*/Contents/Home/bin/java' -path '*jdk17*' -print -quit)
(cd "$core" && ./gradlew -x deployToModpack reobfJarJar reobfSmokeTestJar \
  :test --tests 'art.arcane.auram.chronos.*')
version=$(sed -n 's/^mod_version=//p' "$core/gradle.properties")
jar="$core/build/libs/auram-$version-all.jar"
smoke="$core/build/libs/auram-$version-smoke-test.jar"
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

Set `java17` directly if you use a different JDK location. `--minimal` runs the smaller Forge
isolation case with required dependencies. Each invocation makes a new temporary
directory. `lab.json` records the pack commit, seed, exact command and SHA-256 of
every staged mod. `mods/Auram.jar` replaces every jar declaring mod ID `auram`.
The fixture is `mods/chronos-lab.jar`. The dedicated filter follows the pack's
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
(cd "$core" && python3 tools/memory_client_smoke.py --mode chronos --pack "$pack" \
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

Run `python3 scripts/chronos_compare.py "$client/minecraft" --table`.
`interactions.json` records use-to-menu times in nanoseconds on the client,
including client tick scheduling. Check for `not-ready` and `timeout` before
comparing. `Lookup` is a separate server-side block entity and output-slot read,
not the time a player waits for the menu.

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
`detector`, `hopper`, `furnace`, `smoker` or `ground`. Without a site the
active modes leave `ground` unchanged. Bare `off` clears every site.
`workers 0` selects synchronous computation, `1` through `32` set pool size.
`capture 0` means counters only; maximum 65,536. Select a mode before changing
workers or capture. Each configuration change or `reset` clears statistics,
invalidates predictions and begins a fresh session. Export first. `/chronos off`
retires all work without waiting. There is no outstanding machine debt or new
save format. Restart also defaults to off. For complete rollback, stop the copy
and restore the original jar. No launcher update or public release is needed.

## Ground navigation

Read the [coverage and performance decision](CHRONOS_GROUND.md) before experimenting.

Build both jars from the new Core source using the paired replay instructions.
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
the native census. Shadow compares but never replaces. In apply, zero workers
with memo false scans just the requested prefix; memo true builds the whole
table inline. Positive workers always use the lane. The worker count is shared
across active sites. Use a fresh session with no other sites for timings.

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
  for setting in "$@"; do args+=(--property "lab.$setting"); done
  (cd "$core" && python3 tools/memory_client_smoke.py --mode chronos --pack "$pack" \
    --java "$java17" --jar "$jar" --smoke-jar "$smoke" --output "$series/$name" \
    --timeout 1200 "${args[@]}")
}
unset world cores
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
jar=${stock_jar:?original pre-ground all jar} client_run native "${timed[@]}" modes=stock,stock,stock,stock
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
without running the game. The report pairs the **first** `--series` file only.
Give every launch a unique `Run` label. Add independent controls as later
files so they remain visible without implying a match. Select a run in
**Gate closures** to inspect its full windows, including window 0. A missing
repeat in any launch leaves the overall drift unavailable.

### Ground controls

Run these serially after the Bash recipe, with the same `world`. The stock
control needs an independently built **pre-ground** Core jar (see the
[artifact record](CHRONOS_GROUND.md#artifacts)), not the candidate renamed.
Use the same smoke jar for both. `stock` bypasses the Chronos control API.

```bash
jar=${stock_jar:?set stock_jar to the original all jar} client_run stock-client \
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
| `modes` | `off,observe` | Ordered windows. `trace` observes up to 65,536 spans. `shadow4` includes cooking batches. `apply0` uses the same cache validation without workers. `stock` skips the Chronos API for a dedicated run with the original jar; do not mix stock with Chronos controls. |
| `site` | original sites | Use `items` to isolate the sensor or `ground` to opt into navigation. In the ground lab `apply0` is lazy and `memo` builds a table on the owner. |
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
