# AuramBench

The [AuramBench repository](https://github.com/AuramMods/AuramBench) owns the Forge mod, fixtures, recorder and tests. This checkout holds the scenario library in `performance/aurambench` and the verified mod and hidden-window helpers in `tools/aurambench/runtime`. Do not put them in `minecraft/mods` or a server distribution. The launcher bundles them and installs the mod in private copies of both sides. It needs the run directory assigned by the launcher, not a chat command or a public listener.

During a cold join, shader compilation and recipe sync can delay the client's first tick. The disposable server allows 3,600 ticks instead of 600 for Adapt to receive its normal hello. The route waits for Adapt's negotiated session before warm-up. This does not change authentication, normal Play or the headless simulation.

For GL fence, copy, shared-context and draw-call diagnostics, use the [standalone submission replay](submission/README.md). It checks output and reports per-launch timings without loading Minecraft. It does not measure gameplay FPS.

## Local development

1. Use the checked-in runtime for a normal benchmark. To change the Forge code, build in the separate AuramBench checkout with JDK 17 and `./gradlew build -PauramPack="$PACK"`. Test from a scratch copy of the pack with the new runtime. For deployment use the verified release assets and point the installer at `--mods-dir "$PACK/tools/aurambench/runtime"`. Rebuild the launcher's embedded bundle with `python3 scripts/package-benchmark.py "$PACK"` after updating the runtime or recipes.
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

## Terrain and fixtures

Use `--radius 128` for the reference disk or `--radius 256` to expand it. Pass a stopped preparation as `--snapshot` to add a second dimension, e.g. `--dimension minecraft:the_nether --radius 64`. Use the smaller route-only preparation for routine runs. `overworld.frontier` must start without a snapshot. `overworld.lod` separately requests and confirms the remote client's Voxy sections. Ordinary flybys do not claim a warm Voxy cache. Look for the required and received counts in the take's `lod.json`.

```sh
auram bench package terrain --output terrain.abworld --compare-gzip --json
auram bench import terrain.abworld --sha256 "$TRUSTED_SHA256" --output restored
auram bench fetch "$HTTPS_URL" --bytes "$SIZE" --sha256 "$TRUSTED_SHA256" --output restored2
```

The file contains a versioned stream of whole files compressed with Zstandard, not a rewritten region database. Use the size and SHA-256 from an independently trusted source. Do not distribute personal saves. The cache resumes incomplete transfers and verifies the complete object before extraction. Keep `plan.json`, `summary.json` and the stopped `world` together. Two locally generated worlds with the same seed are not identical snapshots. Compare `inputs.json` world hashes.

`endurance` mixes flying, production, portal transit, mirrors, MiniScaled, a moving Sable vessel, lightning, particles and high-FOV turns. Run individual IDs from `list` for short investigations. The miniature check counts previews on the client; the airship check combines client visibility of the sublevel with server displacement. The whiplash scene requires a first-person hand swing. Do not treat them as pixel verification.

## Record a base

Run `auram bench author my.base --pack "$PACK" --snapshot terrain --output base --accept-eula` from a signed-in launcher environment. Build the machines in the disposable world. Stand at the starting view and enter `/bench pose 0`, then `/bench capture exterior`. Move to the next view and enter `/bench pose 5000` and `/bench action sparks`. End with `/bench pose 10000` and `/bench finish`. Times are milliseconds from the start, not recorder wall time. Use `/bench clear` to reset the path without deleting builds. Stay in one dimension, finish on a whole second and put markers before the end. Wait for both processes to exit before using the snapshot.

```sh
auram bench list --recipes base/recipes --json
auram bench run my.base --recipes base/recipes --snapshot base --pack "$PACK" --output tour --hidden --accept-eula
```

Edit `base/recipes/scenes/my.base.json` to change easing or add poses. Keep an immutable copy of the original stopped world. A tour measures your build as saved; add a fixture-specific output counter before claiming a production rate.

## Reading a run

Progress goes to stderr. `--json` makes progress line-delimited JSON. Stdout carries the result. A completed run exits 0. Argument syntax errors exit 2, incomplete captures exit 3, and Ctrl+C exits 130. The runner writes `summary.json` as incomplete first. Only the final complete result counts. Keep local logs private.

The client chooses the Kitchen Sink origin. The server places the spectator and waits for terrain, meshes, the shader pipeline, JEI runtime publication and deferred startup to finish. The normal warm-up is at least 60 seconds after joining. `--warmup 3` is for smoke tests only. The client and server record a monotonic clock offset against the same machine's wall clock. `window.json` specifies the shared half-open interval in nanoseconds. Each trace records start and end for work **starting** inside it, even when the work finishes late.

Look in `take-1`, `take-2`, etc. `frames.csv` measures render events. Frame time is the interval between consecutive starts, including stalls. It is not generated FPS. `ticks.csv` measures server tick execution time, not the wait for the next tick. Rates use the whole window. Percentiles use nearest ranks; lows invert the mean of the slowest 1% or 0.1% of intervals (rounded up), with at least 100 or 1,000 intervals respectively. A missing low is not zero. Stage files and event journals show where startup stopped. A trace overflow, missing side, failed exit or missing required movement invalidates the run.

## Investigate a regression

Use the same immutable snapshot, same hardware and an otherwise idle machine. Don't run the two builds concurrently. Keep the game foregrounded for visible runs. Hidden runs deliberately use a small window and are a separate throughput test. A zero refresh reading means unavailable, not a zero-Hz display.

```sh
auram bench run factory.megabase:90s --repeat 3 --hidden --pack "$PACK" --snapshot terrain --accept-eula --output baseline --json
manifest=baseline/condition-1-r1/manifest.json
auram bench replay "$manifest" --candidate replacements --repeat 3 --pack "$PACK" --snapshot terrain --accept-eula --output candidate --json
auram bench compare baseline candidate --max-frame-ms-regression 1 --max-tick-ms-regression 0.5 --json
auram bench replay "$manifest" --profile both --pack "$PACK" --snapshot terrain --accept-eula --output cpu --json
auram bench replay "$manifest" --profile alloc --jfr --pack "$PACK" --snapshot terrain --accept-eula --output allocation --json
auram bench replay "$manifest" --profile clean --screenshots --pack "$PACK" --snapshot terrain --accept-eula --output visuals --json
auram bench compare matrix matrix --baseline-condition 1 --candidate-condition 2 --json
```

Use `report.html` for an offline summary and links to the largest stalls, actions and evidence. `analyze RUN` rebuilds it and `analysis.json` from the traces without changing the saved verdict. `status RUN` checks the lease and stages. After a crash run `recover RUN` on the individual run, not the series. It requires the same data root, exclusive ownership and stopped processes. Use `replay RUN/manifest.json --only 2` with a new output to retry just the second take. Keep partial runs separate.

Comparisons give candidate minus baseline in the original units, with each side's median, range and count. Check `matched`, `mismatches`, `notes`, changed files and per-metric `evidence` before interpreting deltas. Profiling, capture, topology and recipe changes are not interchangeable. A single exploratory run is the CLI default. Use at least three fresh repetitions per condition for a decision. With thresholds a separated regression exits 4, missing or incompatible evidence or an ambiguous crossing exits 3. Without thresholds exit 0 means the comparison ran, not that a change won.

`--profile both` uses the installed Spark sampler directly on both platforms, all threads grouped by name, 4 ms CPU sampling. `client` and `server` select one side. `alloc` records allocations instead of CPU. Never compare the two units. Sampling is primed outside the measured window. `*-profile.json` records thread presence and the stop boundary before Spark aggregates samples. Spark's embedded end time is export time (`exportMs`), not the stop boundary. The runner rejects late starts or stops beyond 5% of a take, bounded to 50–500 ms. GC logs cover the process lifetime. `*-jvm.csv` and `rss.csv` are sampled, so peaks are observed lower bounds. CPU and GC deltas cover the recorded sample span. Missing values are not zeros.

`flow.csv` comes from AuramFlow events. Codes 0/1/2 are real/generated/held swaps, 3 rendered output, 4 drop, 5 failure, 6 late, 7 fresh GPU timer. R + G excludes H. Coverage counts at most one R or G in each slot from the start of the window at the specified rate; a burst cannot repair missed slots. Source age and swap intervals are not input latency or physical scanout. A presentation is not proof the image changed. Inspect `captures.json` and paired PNGs for matching frame IDs, phases, distinct buffers, missing shots and duplicate pairs. Screenshot readback and CPU/alloc/JFR profiles belong in diagnostic replays, not scores.

`auram bench export RUN --output qa.zip` creates only a reviewed JSON subset, never uploads it and never includes raw logs, profiles, recordings, paths or images. Treat the original folder and world as private.
