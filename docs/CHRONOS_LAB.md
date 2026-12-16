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
`detector`, `hopper`, `furnace` or `smoker`. Without a site they affect all sites.
`workers 0` selects synchronous computation, `1` through `32` set pool size.
`capture 0` means counters only; maximum 65,536. Select a mode before changing
workers or capture. Each configuration change or `reset` clears statistics,
invalidates predictions and begins a fresh session. Export first. `/chronos off`
retires all work without waiting. There is no outstanding machine debt or new
save format. Restart also defaults to off. For complete rollback, stop the copy
and restore the original jar. No launcher update or public release is needed.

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
| `site` | all | Use `items` to isolate the sensor in enabled windows. |
| `jobs` | 256 | Override the held job limit in all-site runs. Try 12 to force overload. |
| `parity`, `controls` | false | Record owner observations and cooking boundaries, or exercise permissions, command changes, export and disable. Keep both out of timed runs. |
| `disturb`, `switch` | false | With 160+ ticks replace and tag a stack, cross a chunk and repeat detector calls. `switch` closes and reopens the integrated save with the last mode active. |
| `mixedInterval` | 0 | Every N measured steps visit an Overworld or Nether chunk and exercise a zombie attack. Includes intentional synchronous generation in the fixture, not in Chronos. |
| `interact` | false | Integrated only. Select the Kitchen Sink origin, visit bases every 200 ticks, request furnace menus and make a Nether trip. Requires at least one machine. Keep separate from parity and switch tests. |
| `local` | false | Pair with `interact=true` and `areas=1` for a soak. Keep the player at the first base. Just logging in to the origin lobby does not keep a distant base loaded. |
| `navigation` | false | Dedicated cost probe. Use one villager per base, no drops or machines and `modes=off,off`. Every five ticks compare the native ground search with copying block state IDs on the server. Run `python3 scripts/chronos_compare.py DIR` without flags for CPU µs/query and route and terrain hashes. No worker touches a path evaluator. |
| `capture`, `retained` | 32768, false | Use zero spans for timings. Request collection between phases for a post-GC heap proxy. |

Use [the port guide](CHRONOS_PORTING.md) before extending coverage and
[the evidence log](CHRONOS_RESULTS.md) before judging performance.
