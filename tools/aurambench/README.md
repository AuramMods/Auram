# AuramBench

This is a Forge module for disposable benchmarks. Do not put it in `minecraft/mods` or a server distribution. The launcher installs it into private copies of both sides. It needs the run directory assigned by the launcher, not a chat command or a public listener.

## Local development

1. In this directory, use JDK 17 and run `./gradlew build` (`gradlew.bat build` on Windows). The compile-only dependencies come from this checkout's `minecraft/mods`. The reobfuscated mod and the hidden-window agent land in `build/libs`. The macOS build also compiles the background application helper with the Command Line Tools.
2. In the Auram launcher checkout, run `cargo build --manifest-path src-tauri/Cargo.toml --no-default-features --features bench-cli --bin auram`. Use the resulting `src-tauri/target/debug/auram` or `.exe` as `auram` below. Sign in through the launcher before a client run.
3. Set `PACK` to a clean pack checkout, not a personal instance. Run from a scratch directory outside the checkout. Pass `--accept-eula` only if you agree to the Minecraft server EULA. Each output must be a new directory.

```sh
auram bench list --pack "$PACK" --json
auram bench prepare --pack "$PACK" --radius 16 --output terrain --accept-eula --json
auram bench run overworld.flyby:120s --pack "$PACK" --snapshot terrain --output flyby --accept-eula --hidden --json
auram bench run reference --pack "$PACK" --snapshot terrain --output full --accept-eula --hidden
auram bench run factory.megabase:180s --pack "$PACK" --snapshot terrain --output server --headless --accept-eula
auram bench replay full/manifest.json --only 2 --pack "$PACK" --snapshot terrain --output factory --accept-eula
auram bench run factory.megabase:90s --settings flow-off,flow-on --repeat 3 --pack "$PACK" --snapshot terrain --output matrix --accept-eula --hidden
```

`prepare` starts a dedicated server only. The radius is in chunks. The default Overworld radius is 128. Use `--dimension` and `--radius` for other destinations. Preparation scans saved NBT, requests missing FULL chunks and checks every position again after flushing the save. Resume interrupted preparation with `--snapshot` pointing at the **stopped** preparation and a new output. Never edit the input copy. A partial world is not verified terrain.

`run` starts a fresh loopback server and a real game client. The launcher budgets both heaps together. No world or game options are written back. Dynamic FPS is omitted from the benchmark client to avoid background caps. The isolated pair omits Portalix and Touch N Motion because the dedicated distribution cannot serve the corresponding channels. OpticsPortals stays installed. See `inputs.json` for the actual staged file hashes. A hidden run measures rendering throughput, not monitor scanout.

## Recipes and replays

Pass scene IDs in order, e.g. `overworld.flyby:120s portals.recursion:60s`, or select a suite. `reference` runs the flyby, a 96-line smoker factory with eight Create axles, an actual Optics crossing, then opposing mirrors in the Nether. The crossing includes the wait until the first usable destination frame. The mirror scene warms up separately. `--headless` starts only the server and measures factory output and ticks. Do not compare this with a hidden client run. `--repeat` creates a fresh pair per repetition. With multiple `--settings` the runner reverses condition order on alternating repetitions. Each `condition-N-rM` directory is a complete individual run.

`manifest.json` contains the resolved routes (including each revision), durations, topology and input hashes. `replay` uses these rather than a potentially edited recipe directory. `--only` selects a one-based take. Supply the original snapshot explicitly. Use `--candidate DIR` for **trusted local** replacements only: put files under `mods/`, `shaderpacks/` or `config/` matching staged names, e.g. `DIR/mods/Example-1.0.jar`. Use the original name even when replacing a jar with another version. Replacements apply on each side that has the file. `candidate.json` records the hashes. No executable path is loaded from a manifest.

Copy `performance/aurambench` and use `--recipes DIR` with `list` or `run` to validate and try edits. A v1 scene is `scenes/<id>.json`. Start with `overworld.flyby.json`. Keep the filename and `id` equal, increment `revision` after edits and use a common `seed` per playlist. Coordinates are absolute player feet `[x,y,z,yaw,pitch]`, angles in degrees. Start at `atMs: 0`, then strictly increase millisecond offsets. Easing belongs to the outgoing segment: `linear`, `smooth` or `hold` until the next pose. Unwrap yaw for full turns. Duration overrides clip the route or repeat it when `looping` is true; they never stretch motion. `seconds` is the default, `warmMs` the discarded rehearsal, `sampleMs` the sample period, `margin` the terrain buffer in chunks. `weather` is `clear`, `rain` or `thunder`; `time` is 0–23999. Optional `fov` is 30–110. `reset: rebuild` removes the fixture between takes. A `freshWorld` recipe runs alone.

Use `requires` for dependencies and `assertions` for minimum measured counters. Missing evidence invalidates the run. Timed `actions` have a simulation `tick` and `kind` (`swing`, `sparks`, `lightning`); `captures` have a route `atMs` and short `label`. Neither accepts scripts. Add `suites/<id>.json` with `schema: 1`, `id`, `revision` and an ordered array of scene selectors named `scenes`. Suites cannot include suites. See the shipped recipes for examples.

## Reading a run

Progress goes to stderr. `--json` makes progress line-delimited JSON. Stdout carries the result. A completed run exits 0. Argument syntax errors exit 2, incomplete captures exit 3, and Ctrl+C exits 130. The runner writes `summary.json` as incomplete first. Only the final complete result counts. Keep local logs private.

The client chooses the Kitchen Sink origin. The server places the spectator and waits for terrain, meshes, the shader pipeline, JEI runtime publication and deferred startup to finish. The normal warm-up is at least 60 seconds after joining. `--warmup 3` is for smoke tests only. The client and server record a monotonic clock offset against the same machine's wall clock. `window.json` specifies the shared half-open interval in nanoseconds. Each trace records start and end for work **starting** inside it, even when the work finishes late.

Look in `take-1`, `take-2`, etc. `frames.csv` measures render events. Frame time is the interval between consecutive starts, including stalls. It is not generated FPS. `ticks.csv` measures server tick execution time, not the wait for the next tick. Rates use the whole window. Percentiles use nearest ranks; lows invert the mean of the slowest 1% or 0.1% of intervals (rounded up), with at least 100 or 1,000 intervals respectively. A missing low is not zero. Stage files and event journals show where startup stopped. A trace overflow, missing side, failed exit or missing required movement invalidates the run.
