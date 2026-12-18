# AuramBench

This is a Forge module for disposable benchmarks. Do not put it in `minecraft/mods` or a server distribution. The launcher installs it into private copies of both sides. It needs the run directory assigned by the launcher, not a chat command or a public listener.

## Local development

1. In this directory, use JDK 17 and run `./gradlew build` (`gradlew.bat build` on Windows). The compile-only dependencies come from this checkout's `minecraft/mods`. The reobfuscated mod and the hidden-window agent land in `build/libs`. The macOS build also compiles the background application helper with the Command Line Tools.
2. In the Auram launcher checkout, run `cargo build --manifest-path src-tauri/Cargo.toml --no-default-features --features bench-cli --bin auram`. Use the resulting `src-tauri/target/debug/auram` or `.exe` as `auram` below. Sign in through the launcher before a client run.
3. Set `PACK` to a clean pack checkout, not a personal instance. Run from a scratch directory outside the checkout. Pass `--accept-eula` only if you agree to the Minecraft server EULA. Each output must be a new directory.

```sh
auram bench prepare --pack "$PACK" --radius 16 --output terrain --accept-eula --json
auram bench run overworld.flyby:120s --pack "$PACK" --snapshot terrain --output flyby --accept-eula --hidden --json
```

`prepare` starts a dedicated server only. The radius is in chunks. The default Overworld radius is 128. Use `--dimension` and `--radius` for other destinations. Preparation scans saved NBT, requests missing FULL chunks and checks every position again after flushing the save. Resume interrupted preparation with `--snapshot` pointing at the **stopped** preparation and a new output. Never edit the input copy. A partial world is not verified terrain.

`run` starts a fresh loopback server and a real game client. The launcher budgets both heaps together. No world or game options are written back. Dynamic FPS is omitted from the benchmark client to avoid background caps. The isolated pair omits Portalix and Touch N Motion because the dedicated distribution cannot serve the corresponding channels. OpticsPortals stays installed. See `inputs.json` for the actual staged file hashes. A hidden run measures rendering throughput, not monitor scanout.

## Reading a run

Progress goes to stderr. `--json` makes progress line-delimited JSON. Stdout carries the result. A completed run exits 0. Argument syntax errors exit 2, incomplete captures exit 3, and Ctrl+C exits 130. The runner writes `summary.json` as incomplete first. Only the final complete result counts. Keep local logs private.

The client chooses the Kitchen Sink origin. The server places the spectator and waits for terrain, meshes, the shader pipeline, JEI runtime publication and deferred startup to finish. The normal warm-up is at least 60 seconds after joining. `--warmup 3` is for smoke tests only. The client and server record a monotonic clock offset against the same machine's wall clock. `window.json` specifies the shared half-open interval in nanoseconds. Each trace records start and end for work **starting** inside it, even when the work finishes late.

`frames.csv` measures render events. Frame time is the interval between consecutive starts, including stalls. It is not generated FPS. `ticks.csv` measures server tick execution time, not the wait for the next tick. Rates use the whole window. Percentiles use nearest ranks; lows invert the mean of the slowest 1% or 0.1% of intervals (rounded up), with at least 100 or 1,000 intervals respectively. A missing low is not zero. Stage files and event journals show where startup stopped. A trace overflow, missing side, failed exit or missing movement invalidates the run.
