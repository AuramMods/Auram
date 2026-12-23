# GL submission replay

Run from the Auram root. These hidden GLFW tests isolate GL calls, not game FPS, swap latency or scanout. Each test uses a fresh JVM and a new output directory. Keep runs outside the pack. The script takes an exclusive `auram-fps-qa.lock` in `/tmp` or the Windows temp directory. Coordinate with other GPU users, including tools that don't take that lock. Do not run a game alongside the replay.

See [DECISIONS.md](DECISIONS.md) for the Auram graphics experiments, shipped fixes, rejected alternatives, acceptance limits, and replay evidence.

Use Python 3.11+, JDK 17 or newer (`JAVA_HOME`), and LWJGL 3.3.1. Supply the `lwjgl`, `lwjgl-glfw` and `lwjgl-opengl` JARs and their three matching native JARs. The runner doesn't fetch or distribute them. Choose `--java` to run another Java 17+ executable. The two draw suites build a small JNI library with the JDK headers; other suites don't need JNI compilation. `--build-only` builds without starting a graphics workload. Use another output directory for the real run.

## Apple silicon

Use the Xcode command line tools, Prism libraries, a working display session and your own Forge GLA jars. Below, `GLA` points to a directory with the two additional jars from Modrinth project `I8Eiesvj` (versions `3y0lo8dU`, `tCtad8jZ`). Verify their SHA-512 against the individual version files before use. Omit unneeded `--gla` pairs. The macOS agent prevents AppKit activation. GLFW requests the macOS 4.1 context and the loader supplies translated GL. Check the renderer and GL string in each `err.log`; the script compares the loaded library file's SHA-256 with that jar's embedded `libgla.dylib`.

```sh
prism="$HOME/Library/Application Support/PrismLauncher"
libs="$prism/libraries/org/lwjgl"
classpath=
for base in lwjgl lwjgl-glfw lwjgl-opengl; do
  for module in "$base" "$base-natives-macos-arm64"; do
    classpath="${classpath:+$classpath:}$libs/$module/3.3.1/$module-3.3.1.jar"
  done
done
python3 -B tools/aurambench/submission/replay.py "$(mktemp -d)/probe" \
  --classpath "$classpath" --java "$prism/java/java-runtime-gamma/bin/java" \
  --background tools/aurambliss-qa/BackgroundApplication.m \
  --gla minecraft/mods/gla-1.0.1.jar --gla "$GLA/gla-1.2.0.jar" --gla "$GLA/gla-1.3.0.jar"
```

## Native GL 4.6

Run in an interactive display session. `JARS` must contain just the six dependency JARs named above, with native classifiers for the machine (e.g. `natives-linux` or `natives-windows` on x64). Use `cc` on Linux or a matching MSVC Developer PowerShell with `cl` on Windows. Do not supply GLA or the AppKit agent here.

```sh
classpath=$(printf '%s:' "$JARS"/*.jar)
python3 -B tools/aurambench/submission/replay.py "$(mktemp -d)/probe" --classpath "${classpath%:}"
```

```powershell
$cp = (Get-ChildItem "$env:JARS\*.jar").FullName -join ';'
$run = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
py -3 -B tools/aurambench/submission/replay.py $run --classpath $cp
```

## Interpret a run

Add `--suite shared` for just the two-context reproduction, or select multiple suites (e.g. `--suite fence streams transfer`). `--repeat 3` is the default. The runner rotates translator order between repetitions. It does not clear driver caches. In `shared`, cold means no priming draw in this process, not a cold disk cache.

| Suite | Work and validation |
| --- | --- |
| `shared` | Link 48 RGBA16F programs. Issue first draws on one thread during independent SSBO atomics on another. Compare pre-drawn vs unprimed, with and without a recurring buffer update. Check a pixel after each sequence and every atomic result. `draw` is host issue time, not retirement. Inspect `stuck.*` for the last call on each thread on timeout. A timeout alone doesn't identify a lock owner. |
| `volume` (opt-in) | Race the same draws against three compute phases with seven input SSBOs, an atomic report and an RGBA8 3D image. Check all 4096 report words and voxels. See the hang reproduction below. |
| `flow` (opt-in) | Repeat the volume storage replacement race with the actual Flow particle program. Check motion, depth and type in every RGBA16F texel, plus the atomic report and 3D image. |
| `depth` (opt-in) | Compare framebuffer, shader and texture reads of a D24S8 target after each full copy and subsequent draw. See the readback reproduction below. |
| `alias` | Link five vertex shader variants with three attribute binding policies. Inspect the link status, reflected slots and RGBA8 pixel. Deliberate conflicts can produce diagnostics even in a successful run. |
| `fence` | Poll a completed sync before or after unrelated compute and 0/1/16 copies, or a new sync. Sweep map count, access, status vs zero-time waits and flush flag. Check sampled copies, atomic counts and persistent readback. New fences can already be signalled. Read the status histogram. |
| `streams` | Explicit-flush upload, GPU copies and noncoherent mapped download. Check marker, offset words and atomic count after retirement. Vary fragmentation, fence age and poll order. |
| `transfer` | Compare named and bound copies against coalescing only contiguous source and destination offsets. Check first and last words of every block, including shuffled destinations. |
| `uniforms` | Compare copy, direct subdata and aligned range binding for consecutive 1 KiB view revisions. Validate all words written by compute after the fence. |
| `indexed`, `dispatch` | Submit two ordered geometry revisions with 128/512/2048 draws each, using direct or indirect commands. Compare LWJGL, the same calls from a native loop, and batched alternatives. Validate commands, counters, material IDs, sampled depth predicates and stencil for every pixel on the final revision. Timings are per revision. Counted multi-draw runs only when advertised. |

`replay.json` pins launch order, Java version, platform, commands and file hashes. Inspect each `command.json`, `out.csv` (ns), `err.log`, `timing.json` and `exit.txt`. Regenerate per-launch reports with `python3 -B tools/aurambench/submission/report.py RUN_DIRECTORY`. Reports use microseconds and nearest-rank quantiles. Keep launch spread; don't pool all samples. `total` ends after a GPU drain, not at the last issued call. Readbacks for validation follow the timer. The reporter fails incomplete launches or divergent digests, but still writes valid cases for diagnosis. Do not compare partial cells as winners. Keep paths, device details, dumps and native binaries private.

## Reproduce a shared-context hang

Append `--suite shared volume --repeat 1` to the platform command. Use a disposable session: `volume` can hang the driver inside the test JVM. Each suite first completes one compute iteration. A second thread then draws with its own context while the first continues independent dispatches. No GPU object under test is written from both contexts. Each `warm` arm draws all programs before starting that race. `cold` skips those draws, not shader linking.

In `volume`, compare no updates (`cold`, `warm`), replacement of one input store per iteration (`refillcold`, `refillwarm`) and writes to the same range (`subdatacold`, `subdatawarm`). The simpler `shared` control updates 12 words in place in its `refill` arms. The runner records an eight-second process timeout, attempts to capture Java and native stacks, kills the child and continues. A timed-out run **must** exit nonzero. Check the last completed program in `out.csv`, both threads in `stuck.threads` and, on macOS, `stuck.sample`. Look for concurrent `glDispatchCompute` / buffer load and `glDrawArrays` / pipeline creation waits. Distinguish that signature from slow startup or an unrelated timeout. Repeat with fresh JVMs before assigning causality.

## Test the Flow workaround

Add the AuramFlow runtime jar that implements `Refinement.prime()` and JOML 1.10.5 to the classpath. Use the same jar for both arms. Run `--suite flow` in a disposable session with the same timeout precautions as `volume`. For example, replace the classpath argument in the Mac command with:

```sh
--classpath "$classpath:$FLOW_JAR:$prism/libraries/org/joml/joml/1.10.5/joml-1.10.5.jar" --suite flow
```

The probe constructs the production refinement passes and invokes their priming method with an empty scissor only for `refillwarm`. It bypasses the vendor choice on purpose. It never installs a mod or changes settings. Check the loaded jar and priming time in `err.log`. Both arms issue the same unclipped 16x16 particle draw during buffer replacements. All 256 output texels must equal `(0.0625, 0.03125, 0.625, 10)`. A timeout in the cold arm still fails the report. Save both stack traces and the warm result. This tests the first draw, not normal frame pacing or motion quality in a game.

## Check depth and stencil after a copy

Append `--suite depth --repeat 3`. No game or Flow jar is needed. Each JVM alternates six full `glCopyImageSubData` writes with six draws into the same D24S8 target. Source depth alternates between 0.25 and 0.625, draw depth is 0.375 and each write has a distinct stencil reference. Compare `small` (64×64) with `full` (2570×1498). The `sample` suffix runs the shader and bound texture checks before the packed reads. The other order takes the packed reads first, after barriers and `glFinish`.

Inspect every `out.csv`, even on a nonzero report. After `pixels`, columns count errors against the expected value from `glReadPixels` (`attachment`), packed `glGetTextureImage` (`dsa`), two `texelFetch` shaders (`shader`) and float `glGetTexImage` (`bound`). Stencil must match exactly and the normalized depth tolerance is 0.000001. `different` compares the two packed paths bitwise. `previous` counts DSA words identical to the preceding uniform draw on a later copy. `untouched` tests the DSA destination sentinel. Every count must be zero. A stale CPU texture read does not by itself show that water, depth tests or samplers saw stale pixels. This probe uses synchronization and readback for diagnosis only.

On the M4 Max with GLA 1.0.1, 1.2.0 and 1.3.0, all 36 JVMs finished but failed the pixel check. For copies 2 through 6, `dsa`, `bound`, `different` and `previous` each equaled `pixels` in both orders. The packed texture read matched the preceding draw exactly. All other counts were zero, including every count on the first copy and after each draw. Recheck this result before using CPU texture reads as evidence of a rendering regression on another driver.

## Reproduce an input-slot collision

Append `--suite alias`. The mesh declares locations 0, 1 and 3. The extra input is absent, declared but unused, multiplied by zero, used, or explicitly placed at 7. Request no binding, the occupied slot 3, or the free slot 8 before linking. Compare all 15 rows. On GLA 1.0.1, 1.2.0 and 1.3.0 the zero-product and live conflicts failed to link on the test Mac. Other compilers can eliminate dead inputs. The explicit shader location must win over an API request. The probe never draws a failed program or supplies two active values through one location. A successful unambiguous draw should yield `ff00ffff` without the extra contribution and `ffffffff` with it. This isolates a binding conflict, not the validity of a particular game's transformed shader.
