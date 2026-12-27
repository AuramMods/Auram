# AuramBliss isolated renderer replay

Use Python 3, a JDK with `javac` and `jar` on PATH, a native Java 17 executable, and a PrismLauncher installation that has launched Auram on this machine. The runner copies a singleplayer fixture save to `ShaderLab`, or joins an existing Forge test server with `--server 127.0.0.1:25565` in place of the save path. Run server commands through the dedicated server console during multiplayer replays. The runner sets Minecraft's master volume to zero, selects OpenAL's silent backend, disables narrator and accessibility onboarding, and creates a hidden GLFW window with a real GPU context. On macOS, Xcode Command Line Tools build a small native agent that keeps the disposable client in AppKit's background activation policy. The runner also watches the exact QA process for macOS foreground activation, stops it if activated, and records the result in `focus-audit.log`. Find the resulting launcher arguments, Oculus-transformed shaders and logs in the printed work directory.

```sh
python3 tools/aurambliss-qa/run.py "/path/to/PrismLauncher/instances/Auram" \
  "/path/to/a/disposable/cached-shore-save" \
  --shader minecraft/shaderpacks/AuramBliss \
  --java "/path/to/native/java" \
  --companion "/path/to/auramphoton-compat-0.1.0-dh333.jar" \
  --options tools/aurambliss-qa/fixtures/heavy.properties
```

For the minimal baseline use a vanilla-compatible local world and omit the options. Add `--no-dh` to run without the LOD renderer. For the complete pack add `--full --size 1280x720 --heap 20g --timeout 650` and a disposable representative save. Supply `--dh-config` with a copy configured to enable DH rendering for that test. Use the same save, frame size and options on Windows, then repeat with `--force-compat`.

A successful replay reports the selected shader, pipeline creation, world entry and, when enabled, DH renderer setup. Inspect `console.log` and `minecraft/patched_shaders` for the resulting program and diagnostics. This runner observes startup and an in-world interval. Pixel, LOD, lifecycle and performance measurements require their scenario-specific probes.

Build the optional Forge probe from the same checkout and run a texture readback.

```sh
python3 tools/aurambliss-qa/build_probe.py "/path/to/PrismLauncher/instances/Auram" /tmp/bliss-probe.jar
python3 tools/aurambliss-qa/run.py "/path/to/PrismLauncher/instances/Auram" \
  "/path/to/a/disposable/cached-shore-save" \
  --shader minecraft/shaderpacks/AuramBliss --java "/path/to/native/java" \
  --companion "/path/to/auramphoton-compat-0.1.0-dh333.jar" \
  --dh-config "/path/to/an/enabled/DistantHorizons.toml" \
  --probe /tmp/bliss-probe.jar --readback depth
```

`depth` compares the current packed target with the live source textures. Use `light` with LPV enabled to inspect the published volume, `entities` to spawn the test emitters in the disposable copy, or `perf` to collect 90 consecutive frame intervals and available GPU timings for LPV propagation. The probe writes machine-readable events to the console and the runner collects them in `readback.json`.

Use `--lifecycle tools/aurambliss-qa/fixtures/lifecycle.txt` with a cached shoreline, both additional packs supplied as `--additional-shader`, and a Bliss configuration with LPV enabled. The replay asserts the selected pack, framebuffer size, DH depth and LPV texture availability, and GL status while it resizes, reloads, and switches shaders. Use `--lifecycle tools/aurambliss-qa/fixtures/dimensions.txt` to exercise the vanilla dimensions and world re-entry. The test reads the final framebuffer into `minecraft/bliss-frames`.

Use `--full --no-dh --near-distance 4 --options minecraft/shaderpacks/AuramBliss.txt --lifecycle tools/aurambliss-qa/fixtures/voxy.txt` with the probe, Optics and an Overworld save with Voxy terrain cached around spawn (0, 0). Start with Voxy enabled. The replay uses the Voxy settings binding to toggle it off and on. It checks the live Iris pipeline and renderer state, reads distant depth before and after the toggle, then turns the camera and checks that packed depth changes. Compare `voxy-on` and `voxy-restored` for distant terrain, sky and diffuse Vapor around the campfires. Run on Windows without `--force-compat` to exercise the native compute sampler budget.

Use `--lifecycle tools/aurambliss-qa/fixtures/atum.txt` instead to check Vapor across shader reloads in Atum. Compare `atum-on`, `atum-off` and `atum-again`: the diffuse plume around the campfire should disappear and return independently of the square smoke particles. The runner also fails on `Could not prepare Bliss destination lighting`, which can occur without an Oculus fallback.

`fixtures/full-pack.txt` uses a copied shoreline save facing water. Supply a labPBR pack with `--resource-pack` to cover material loading, both tone curves, Thaumaturge fog and the Aether. The fullscreen fixture targets an attached 1920 × 1080 auxiliary display named `Auram QA Display` and checks that the GLFW window stays hidden and unfocused. The Astral fixture asks the mod’s calendar for the next matching solar and lunar events.

To reproduce the scrolling shoreline benchmark, use the same source save, `--readback perf --camera-motion 22,-8,32 --seconds 12` and `LPV_ENABLED=true`, `LPV_SIZE=7`, `LPV_VL_FOG_ILLUMINATION=true`. The three motion values are the X displacement, Z displacement, and yaw turn in degrees over 90 frames. Repeat with `--cold-dh` and a config with `chunkGeneratorMode = "FEATURES"` to run during new LOD generation. The option skips DH databases when copying the save.

## AuramFlow motion blur

With `moderngl` and `numpy` installed, run `python3 tools/aurambliss-qa/flow_motion.py` from the pack root. It runs the packaged AuramFlow presentation shader and Bliss includes in an offscreen OpenGL context. A synthetic pan checks blur strength across changing depths and materials at real and generated phases. Static pixels, zero exposure, hands, portals, precipitation and the HUD should stay sharp. The test supplies the graded image and motion field directly, so it does not exercise in-game frame synthesis.

## GPU pass profiling

Add `--profile-passes --max-fps 260 --size 1280x720 --seconds 25` to the replay command with the rebuilt probe JAR. Pass profiling enables the frame timing readback. Use the same cached save and camera for each run. For a rendering-only benchmark, use a DH fixture with `generatorPlan = "DISABLED"`. The runner also accepts the existing `--camera-motion` option for a moving replay.

`readback.json` contains frame intervals and a `render_pass_timing` event with 90 samples. The GPU timings use elapsed queries whose results are collected after completion. The report includes:

- `draw/<program>` for each fullscreen shader draw and `compute/<program>` for pack compute dispatches when the GPU runs them.
- `stage/shadows`, `stage/dh`, `stage/dh-deferred` and `stage/lpv-propagation` when those stages run. Nested work is counted under the more specific label. With profiling enabled, LPV propagation appears here.
- `world/other` for the rest of the timed world render, including ordinary terrain and entities. `world` totals all intervals per frame.

Sort the named passes by GPU median and compare median and p95 frame times across repeated baseline and candidate runs. The draw names match the program files in the pack's dimension directory. For example, AuramBliss's `draw/composite3` runs the volumetric fog and cloud code included by `world0/composite3.fsh`. Compare screenshots from the same pose, time, and weather to verify that an optimization preserves the effect. A feature toggle can estimate a pass's cost.

## Crystal-chest benchmark

Generate a fixed clear-weather world fixture with `python3 tools/aurambliss-qa/chest_fixture.py /tmp/bliss-chest-scenes`. Pass its `lifecycle.txt` to the runner with the QA probe, the compatibility JAR, and Iron Chests via `--mod`. The replay needs a disposable Overworld save with the platform area clear around X 29–66, Y 73–89, Z 23–52. Use `--case small --rounds 1` for a quick check. The full fixture alternates the two backends for empty, 64 loaded, 512 loaded, and mixed-model cases. It also changes an inventory, moves the camera, and reloads resources. The `render_pass_timing` event reports average entity and world vertex-buffer draws and the number of item models served by the experimental cache. Direct chunk and Voxy submissions are timed in their own GPU spans.

Add Flerovium with the pack’s `flerovium.json` to exercise the full pack’s item renderer on the same scene. Test a second bank at Z 42 with `refresh-chests 42` and `verify-chests 512,512,0 42` in the lifecycle.

Use `--no-dh` and repeat `--mod /path/to/mod.jar` for Neo-Voxy, AuramCore and, on macOS, GLA and its Forge loader dependencies. Use `--config /path/to/voxy-config.json` to copy a fixed Voxy configuration. The probe reports render-thread CPU time with frame intervals. Named GPU stages include LPV occupancy replay and Neo-Voxy shadows when those features run.

For repeated same-client measurements, add `measure label` or `profile label` to a lifecycle file. The runner waits for the frame sample, and `profile` also waits for the per-pass GPU sample. Both write their results to `benchmarks.json`. Set `--java-option=-Dauram.bliss.qa.frames=180` to increase each sample from 90 to 180 frames. Use `light-volume label` to save the RGBA8 light texture, including its handheld palette, to `minecraft/lpv-label.rgba8`. Use `capture label` for the matching screenshot.

Append `dx,dz,yaw` to a measurement for a repeatable camera move. Reset the player's pose before each repeated path. In the disposable Overworld fixture, `rf-routes count` reports bent routes through AuramCore's RF API at 100 million RF/t, starting near `33 75 34`. Use `rf-routes 0` to stop reporting those routes.

After the routes have appeared, use `freeze-shader-time 37.25` to hold shader animation and the uploaded RF circuit phases across matched captures. Resume animation with `freeze-shader-time off` before timing or changing routes. Use `rf-volume label` to sample active RF cells and face rates, and `packed-depth label` to sample the packed depth format, LOD coverage, and depth checksum.

## Dense base benchmark

Use a disposable Overworld save with clear space around X 29–66, Y 73–89 and
Z 23–52 and space for the landmark at Z 208–226. A flat creative save works.
Use the same seed and DH configuration with distant generation disabled.
The fixture runs locally and places its own platforms, chests, lights and
entities. It visits and builds the distant landmark before returning to the
outdoor camera, 161 blocks away.

```sh
qa=tools/aurambliss-qa
instance="/path/to/PrismLauncher/instances/Auram"
work="/path/to/scratch"
python3 "$qa/build_probe.py" "$instance" "$work/probe.jar"
python3 "$qa/base_fixture.py" "$work/scene" --runs 3
python3 "$qa/run.py" "$instance" "/path/to/disposable-flat-save" \
  --shader minecraft/shaderpacks/AuramBliss --java "/path/to/native/java17" \
  --lifecycle "$work/scene/lifecycle.txt" --options "$qa/fixtures/dense-base.properties" \
  --dh-config "/path/to/cached-DH-config.toml" \
  --companion "$instance/minecraft/mods/auramphoton-compat-0.1.0-dh333.jar" \
  --probe "$work/probe.jar" --probe "/path/to/AuramCore.jar" --probe "/path/to/IronChests.jar" \
  --profile-passes --size 1280x720 --max-fps 260 --seconds 1 --timeout 600 \
  --java-option=-XX:ReservedCodeCacheSize=384m \
  "--java-option=-XX:StartFlightRecording=name=DenseBase,settings=profile,dumponexit=true,filename=$work/run.jfr" \
  --work "$work/run"
java "$qa/CpuSamples.java" "$work/run.jfr" > "$work/cpu.tsv"
python3 "$qa/base_report.py" "$work/run/profiles.json" --cpu-samples "$work/cpu.tsv" > "$work/result.json"
```

The defaults test 64, 256 and 512 loaded crystal chests, then 512 empty crystal
chests and 512 opaque obsidian chests. The mixed base adds banners, animated
allays, tinted glass, colored candles and lit campfires. Its three camera
positions show the chest wall, shadows from an oblique view, and the outdoor
horizon. Use `--case loaded-256` or `--case mixed` for a faster run. Counts for
each mixed-base feature are configurable through `base_fixture.py --help`.
Use `--case entities --chests 256 --entity-counts 0 24 96` to vary animated
entities while keeping the camera, chest contents, glass and lights fixed.

The probe verifies that the actual Iron Chests display caches match the
expected contents before timing. Each measured group contains 90 frame
intervals with named GPU pass queries inactive and a second 90-frame pass
capture. The first window still reports the LPV timer when LPV is active.
`profiles.json` keeps the individual runs and UTC brackets for JFR. The
report summarizes medians and their observed range across repeated runs.
Matched screenshots are under `minecraft/bliss-frames`, with focus, window
visibility, DH texture, LPV texture, and OpenGL checks in `lifecycle.log`.
Use the same save and fixture configuration for baseline and candidate runs.
For full-pack comparisons, add `--full` and use a disposable copy of the
save with the landmark already present in Distant Horizons' database. The
minimal mixed replay can build that cache before the full-pack runs.

## Compare terrain occupancy replay

Generate the dense scene with `base_fixture.py --terrain-replay --runs 3`.
Supply the candidate compatibility JAR with `--companion` and rebuild the
probe with `build_probe.py`. The fixture alternates the stock replay and the
region check in the same process. `terrain_readback` events report batch
attempts, submitted draws, and a checksum of the actual occupancy texture.
The GPU report has a separate `stage/lpv-occupancy-terrain` entry.

## Compare Vapor view passes

Generate matched shader variants and a local smeltery scene.

```sh
python3 tools/aurambliss-qa/field_fixture.py "$work/field" \
  --density dense sparse --view opaque glass open \
  --diagnostics minecraft/shaderpacks/AuramBliss \
  --shaders AuramBliss AuramBliss-VaporOff AuramBliss-AtlasVaporOff
```

Use the dense-base runner command with the generated lifecycle. Add
the installed Tinkers' Construct and Mantle JARs via `--probe`. The
runner copies each diagnostic archive into the disposable instance
as `AuramBliss.zip` before reloading it. This keeps the same options
and the compatibility renderer active. Allow enough time for the
repeated shader reloads with `--timeout`.

The diagnostic variants disable Vapor in the camera and lookup draws or
in the lookup draw alone. The fixture samples the actual Vapor texture
and reports density and occupied cells outside the timing windows. Use
these readbacks to check that the shutters and shader changes leave
comparable workloads. Inspect the captures through glass and from the
open view before interpreting timing differences.

Rebuild the probe before using `field-readback`. The old 64³ Vapor
allocation is too small for the 260³ texture in Atmos 1.0.1 and can
crash the client. The event reports `vaporBytes` and `rfBytes` for the
complete transfers, including the extra RF clock slice. Expect 70,304,000
and 4,259,840 bytes respectively with that version.

For RF, use `--shaders AuramBliss-Baseline AuramBliss-RfBloomOff
AuramBliss-RfSharpOff` with the same `--diagnostics` source. This reloads
each variant under the same ZIP name. The field readback counts voxels
with live traffic and hashes the route slice data separately from the
clock slice. Inspect the individual `draw/composite6` and
`draw/composite11` timings along with the next draw in each sequence.
The profiler also reports sums of those pairs for each sampled frame.
Use `--upload-timing` to record CPU packing time, upload time and bytes
per Vapor update in the same replay.

## Windows shader source audit

Prepare the NVIDIA, AMD and Intel matrix and generate transformed GLSL on any supported host with Oculus 1.8.0. The test builds actual shader-pack programs with a Windows OpenGL 4.6 environment, then passes the resulting stages to `glslangValidator` for linking. Use a disposable client with the test probe from above.

```sh
python3 tools/aurambliss-qa/windows_audit.py prepare minecraft/shaderpacks/AuramBliss /tmp/bliss-windows
python3 tools/aurambliss-qa/run.py "/path/to/PrismLauncher/instances/Auram" "/path/to/test-save" \
  --shader minecraft/shaderpacks/AuramBliss --java "/path/to/native/java" --no-dh \
  --probe /tmp/bliss-probe.jar --lifecycle /tmp/bliss-windows/lifecycle.txt \
  --java-option=-XX:TieredStopAtLevel=1 --timeout 300
python3 tools/aurambliss-qa/windows_audit.py verify /tmp/bliss-windows
```

The export includes the device defines, image declarations, and GLSL for DH, fullscreen composite, sky, terrain, shadow, and compute stages across the three vanilla dimension programs. The checks cover default, feature-heavy compute, and forced compatibility. A device run uses the regular runner with native Java and the same scene, options, and DH configuration. Add `--force-compat` for a second run.

For the shared RF shader path, supply the rebuilt compatibility JAR with `--companion` and add `--java-option=-Dauram.bliss.qa.auditPreparedRf=true` during export.

## Source inventory

Generate the control inventory with `python3 tools/aurambliss-qa/inventory.py minecraft/shaderpacks/AuramBliss /tmp/bliss-options.json`. The output lists profile values, menu paths, source lines, suggested scene checks, dimensions and texture declarations.

## Overworld weather replay

Use a disposable Overworld with a flat staging area. First run a lifecycle file with `server-batch /absolute/path/to/weather-terrain.txt` from the fixtures directory. Save that copy and use it as the input to `--lifecycle tools/aurambliss-qa/fixtures/weather.txt`. The fixture builds nine blocks of grass-topped terrain with a desert strip, forest, a river, and jungle, plus foliage and two depth landmarks. The replay adds a roof and bed.

Add the AuramCore runtime jar with `--mod` along with the dependencies needed by the tested build. Run with `--no-dh`. Repeat with Neo-Voxy, GLA and its loader dependencies on macOS, and pass `--near-distance 3`. The river and raised landmarks cross the three-chunk boundary. The probe obtains the weather line from the real F3 overlay and records it as `QA_WEATHER` in the client log. Check the matched captures for rainfall, denser clouds, reversed streak direction, local clear, and rain outside the roof.

## Dense grass replay

See the [measurements and limitations](grass-results.md) for the matched local runs.

Use a fresh creative, cheats-enabled Java 1.20.1 superflat save with seed 104729, structures off and the preset below. Spawn near the origin and save. The runner copies the save before editing it. The fixture expects the top grass blocks at Y=63 and moves the real player at ground level. Use a new work directory for every run.

```text
minecraft:bedrock,125*minecraft:stone,minecraft:dirt,minecraft:grass_block;minecraft:plains
```

For an RTX comparison, run the following in PowerShell from the pack root with JDK 17, Python 3 and the GitHub CLI on PATH. Set the first two paths to the local Prism instance and the disposable save. Keep the same driver, power mode and resolution throughout. The two Render releases can be tested without replacing anything in Prism.

```powershell
$instance = (Get-Location).Path
$world = "$instance/minecraft/saves/GrassTest"
$lab = Join-Path $env:TEMP ("grass-" + [guid]::NewGuid())
New-Item -ItemType Directory $lab
python tools/aurambliss-qa/build_probe.py $instance "$lab/probe.jar"
foreach ($v in @("1.0.7","1.0.10")) {
  gh release download "v$v" --repo AuramMods/AuramRender --pattern "AuramRender-$v.jar" --dir $lab
}
$i = 0
foreach ($v in @("1.0.7","1.0.10","1.0.10","1.0.7","1.0.7","1.0.10")) {
  $i++
  $params = @($instance, $world, "--java", (Get-Command java).Source,
    "--no-dh", "--shader", "minecraft/shaderpacks/AuramBliss",
    "--options", "minecraft/shaderpacks/AuramBliss.txt", "--probe", "$lab/probe.jar",
    "--mod", "$lab/AuramRender-$v.jar", "--lifecycle", "tools/aurambliss-qa/fixtures/grass.txt",
    "--resource-pack", "minecraft/oresourcepacks/Os' Colorful Grasses (Mix).zip",
    "--size", "1280x720", "--max-fps", "260", "--near-distance", "5",
    "--heap", "10g", "--timeout", "600", "--command-gap", "0.5",
    "--java-option=-Dauram.bliss.qa.frames=320", "--java-option=-Dauram.bliss.qa.rawFrames=true",
    "--work", "$lab/$i-$v")
  foreach ($pattern in @("mc2_interactivefoliage-*","sway-*","AsyncParticles-*","AuramAtmos-*","auramphoton-compat-*","lucent-*")) {
    $params += @("--mod", (Get-Item "minecraft/mods/$pattern.jar").FullName)
  }
  foreach ($f in @("sway.json","mc2_interactivefoliage.json","lucent-client.toml")) {
    $params += @("--config", "minecraft/config/$f")
  }
  python tools/aurambliss-qa/run.py @params
  if ($LASTEXITCODE) { throw "Replay failed in $lab/$i-$v" }
}
```

For the reverse-order repeat, run the second loop again with 1.0.7 and 1.0.10 swapped in its array and keep the same counter. Keep the work directories.

Confirm the resource reload log includes Os’ Colorful Grasses and the mod list includes AsyncParticles. Omitting either changes which lighting path is exercised. Check the two screenshots, player teleports, both tall-grass half checks and the generated MC2 terrain and shadow programs.

In each profiles.json, compare the same label across all runs. frameNs contains wall intervals measured at the end of world rendering and renderThreadCpuNs contains current-thread CPU intervals. Compute the 1% low as 1e9 divided by the mean of the slowest 1% of wall intervals. For a separate GPU attribution run use profile in place of measure and omit the rawFrames option.

On macOS include the pack's GLA jar. The minimal comparison omits Flow. For a full-pack smoke test, use a separate flat save with an origin already selected for the QA user AuramShaderLab and an Overworld spawn. A fresh profile enters the Origin screen in auram:zero. That screen invalidates gameplay measurements. Repeat with the installed version and --full, omitting the explicit mod, config and resource pack arguments. The pack loads the grass models automatically. Repeat at the affected display resolution and view distance before drawing hardware-specific conclusions.
