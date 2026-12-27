# Grass replay for AuramRender 1.0.10

A moving light was the largest repeatable CPU cost. Sway also caused redundant terrain jobs. Neither mechanism explains every drop while standing still. This report covers local macOS runs. The RTX 4090 desktop and RTX 5090 laptop still need the [same replay](README.md#dense-grass-replay).

## What changed

* Sway 2.4.5 sends identical-state block notifications as contact changes and recovers. MC2 Interactive Foliage 2.3.0 already reads the force map directly for plants it owns. AuramRender skips the redraw only after GPU readiness and terrain handoff are both established. Real edits and the fallback path still rebuild.
* Lucent 1.5.5 repeatedly invalidates sections around moving light sources. MC2 normally rebuilds the geometry on the render thread. AuramRender coalesces the light requests, resamples eligible meshes in a bounded render-thread queue and uploads only changed sections. Mixed foliage, ambient occlusion, emissive faces, sublevels, changed geometry and incomplete or unconfirmed uploads retain the regular path.
* The 1.0.8 implementation recognized four-quad vanilla crosses. Auram automatically loads Os’ Colorful Grasses (Mix). Sampled lower and upper variants had 12 and 20 quads, and some faces sampled an adjacent block. Version 1.0.9 records the actual flat quad light locations during meshing and groups consecutive vertices with the same plant and sample. It preserves the selected model, the plant state, and the light lookup used by Minecraft.
* The full client still rebuilt after that patch. AsyncParticles 2.4.0-beta.3 queues the nested section redraw for later execution on the client thread. By then the light-only marker had expired. An in-memory diagnostic counter on MC2’s dirty set recorded 262 additions from that queued call and 10 from boundary changes during a torch crossing. Version 1.0.10 moves the renderer call and its marker together onto the client thread when AsyncParticles is present. It skips stale work after a level change and leaves Lucent plugin callbacks on their original thread.

## Matched rendering runs

The rendering subset used Auram build 2312, Apple M4 Max, GLA 1.0.1, Forge 47.4.10, Java 17, MC2, Sway, Lucent, AsyncParticles, Embeddium 0.3.31, Oculus 1.8.0, AuramAtmos 1.0.2, AuramBliss at 0.80 scale and Os’ grass models. The isolated clients ran one at a time with VSync and Flow off, unlimited FPS, 1280×720 output, five chunks, fixed noon, clear weather and seed 104729. The field contained 9,984 plants with both halves. The real player faced south, pitched down 15 degrees. The within-section walk moved 10 blocks from Z 3.5. The crossing moved 12 blocks from Z 8.5. Movement is linear per frame, giving equal distance and frame counts.

Each run used 320 real render intervals. Three pairs alternated AB, BA, AB. Planted scenes were repeated BA, AB, BA. The table includes all intervals, 960 per version on bare ground and 1,920 per version on each planted route. Timings use frame end to frame end, with current render-thread CPU time measured separately. No GPU timer queries ran in these comparisons. All times are milliseconds. SD is population standard deviation. The 1% low is FPS from the mean of the slowest 1% of intervals.

| Scene | Render | Median | p95 | p99 | SD | Render CPU median | 1% low |
|---|---|---:|---:|---:|---:|---:|---:|
| Bare | 1.0.7 | 3.18 | 4.71 | 6.13 | 0.73 | 2.74 | 145.49 |
| Bare | 1.0.10 | 3.30 | 4.84 | 6.61 | 0.82 | 2.89 | 124.92 |
| Still | 1.0.7 | 6.60 | 24.36 | 50.11 | 9.61 | 5.43 | 14.37 |
| Still | 1.0.10 | 6.85 | 30.20 | 102.09 | 17.76 | 5.70 | 7.26 |
| Within | 1.0.7 | 7.41 | 37.82 | 99.06 | 17.66 | 5.87 | 7.38 |
| Within | 1.0.10 | 6.89 | 35.61 | 90.06 | 16.16 | 5.56 | 8.31 |
| Crossing | 1.0.7 | 6.85 | 25.33 | 55.57 | 12.32 | 5.59 | 10.56 |
| Crossing | 1.0.10 | 7.44 | 39.41 | 106.40 | 17.75 | 5.79 | 7.41 |
| Crossing with torch | 1.0.7 | 13.06 | 119.20 | 204.20 | 39.39 | 11.58 | 4.28 |
| Crossing with torch | 1.0.10 | 7.28 | 45.47 | 108.24 | 19.25 | 5.76 | 7.32 |

The torch crossing improved in every matched pair. Its pooled median dropped 44% and median render-thread CPU time dropped 50%. The first three pairs gave 10.59 to 5.04 ms. The reverse-order series under much heavier load gave 22.25 to 11.87 ms. One original-version torch run reached 71.01 ms median. Absolute timings and especially tail percentiles are sensitive to this contention.

Unlit results were mixed. The within-section median improved by 0.52 ms. The pooled medians rose by 0.12 ms on bare ground, 0.25 ms at rest and 0.59 ms on a boundary crossing. Unlit crossing p95 increased 14.08 ms. The stationary and boundary median differences changed sign between the two series. The captured MC2 foliage and shadow vertex shaders were byte-identical between versions. No repeated contact redraw occurred at rest in the settled diagnostic run.

Other applications and GC varied during testing. Inactive clients were suspended between runs, so server catch-up warnings on resumption cannot quantify ordinary tick delays. The machines reported by players need an independent check of the remaining unlit slowdown.

## Verification with Flow enabled

The full client used the pack’s normal resource loader and Flow settings, the same five-chunk distance and no Distant Horizons. A test-only script selected Kitchen Sink for AuramShaderLab in a copied save. Only verified Overworld frames count. Each row is a single 240-frame sample from 1.0.10, excluding generated frames. The same complete fixture ran on 1.0.8 and 1.0.9. System load differed across launches, so these are smoke checks.

| Scene | Render | Median | p95 | p99 | SD | Render CPU median | 1% low |
|---|---|---:|---:|---:|---:|---:|---:|
| bare | 1.0.10 | 11.89 | 17.88 | 18.93 | 2.89 | 8.97 | 42.17 |
| short | 1.0.10 | 11.25 | 15.22 | 17.14 | 1.88 | 6.96 | 53.59 |
| short-cross | 1.0.10 | 12.86 | 18.67 | 26.31 | 8.14 | 8.49 | 14.96 |
| tall | 1.0.10 | 10.19 | 13.95 | 15.74 | 1.85 | 5.98 | 54.02 |
| tall-cross | 1.0.10 | 12.00 | 17.24 | 28.59 | 9.77 | 7.25 | 13.15 |
| tall-within | 1.0.10 | 10.21 | 13.81 | 15.35 | 1.70 | 5.50 | 64.42 |
| torch-cross | 1.0.10 | 13.84 | 19.22 | 35.29 | 6.45 | 8.64 | 17.28 |
| storm | 1.0.10 | 11.89 | 16.69 | 19.64 | 4.82 | 6.53 | 24.89 |
| storm-cross | 1.0.10 | 12.02 | 18.12 | 35.68 | 6.80 | 6.84 | 16.99 |
| canopy | 1.0.10 | 11.16 | 15.53 | 16.28 | 2.40 | 6.12 | 44.62 |
| canopy-cross | 1.0.10 | 12.20 | 17.93 | 30.25 | 5.63 | 6.41 | 20.30 |

The unlit and torch crossings were 11.96 / 20.33 ms on 1.0.8, 14.97 / 30.08 ms on 1.0.9 and 12.00 / 13.84 ms on 1.0.10. A separate 1.0.10 trace showed zero AsyncParticles lighting additions to the dirty set and the same 10 boundary additions as on 1.0.9. In another 18-second recording of repeated torch walks, meshSection appeared in 12 of 358 render-thread execution samples and the new light update in 28. Chunk rendering workers still handled terrain jobs, including Lucent lighting. This fix does not eliminate those tasks. The replay returned GL error code zero in all 11 scenes.

## Attribution and correctness

* Temporary counters in a vanilla-model control found 352 Sway marks, 314 Embeddium jobs, 312 results handed to upload and 6,389,760 pending upload bytes during a 320-frame walk within one section. Suppressing the displacement redraw reduced jobs to zero while preserving active force cells. A 200-frame boundary crossing still scheduled 74 jobs and 10 foliage remeshes, down from 516 jobs and the same 10 remeshes.
* With the original vanilla crosses, 1.0.8 reduced the moving light workload from 423 MC2 remeshes per 200 frames to 10. Three pairs against 1.0.7 gave 11.23 to 4.37 ms median with a torch. The full pack exposed the limitation of that result. An 18-second JFR during torch movement on 1.0.8 included MC2 meshSection in 331 of 601 render-thread execution samples and tesselate in 304. These are inclusive counts from jdk.ExecutionSample, not milliseconds or GPU times.
* On Os’ tall grass a diagnostic build limited to same-block samples still rebuilt 256 sections in a 240-frame torch walk. Including the adjacent samples reduced that to 10. All 49 sections used the optimized path. One section differed during the first fill. Six subsequent tall comparisons matched full rebuilds across all 57,213,120 bytes, including settled runs after shader reload with and without the torch. Short grass, shaderless grass and mixed canopy comparisons also matched. The two settled mixed runs optimized 24 of 49 sections. A torch in mixed leaves can still trigger expensive remeshing.
* The tests exercised player and cow contact, force decay, Biomes O’ Plenty dead grass, changing weather, plant removal, travel away and back and shader reload. Matched images retained the dense field. Both transformed MC2 terrain and shadow programs contained MC2 displacement and Bliss waving. No shader, density, shadow, draw distance, wind setting or thread policy was changed.
* Adding AsyncParticles to the isolated renderer reproduced the full-pack failure. Three 200-frame torch walks in 1.0.9 triggered 255, 210 and 202 remeshes. The same walks in the 1.0.10 candidate triggered 10 each, matching unlit crossings. The candidate’s class files matched the clean release build. After breaking a plant, all 49 sections matched forced rebuilds with the torch lit and after removal (57,211,200 bytes per pass).

## Earlier controls

Without AsyncParticles, six pairs of 1.0.7 and 1.0.9 runs with Os’ models gave torch medians of 14.04 and 7.97 ms. These did not predict the installed pack because the asynchronous handoff was absent. Unlit crossing p95 rose from 15.50 to 38.55 ms in those pooled runs and a repeat reversed the direction of the median. One crossing recorded 19.58 ms median wall, 6.97 ms median render CPU and 12.80 ms median per-frame difference. That gap includes driver and scheduler waits. This evidence cannot isolate a CPU scheduling defect.

## Animation controls

A separate client with 1.0.10 toggled MC2 waving, MC2 weather wind, Sway and Bliss WAVY_PLANTS together. In all six runs MC2 was active with shader support and 25 nearby sections handed over. The generated plant displacement call appeared only in the animated variant. The field and camera stayed fixed. Each shader reload was followed by a delay and a 320-frame warm-up. The first two rows pool three 320-frame samples each (AB, BA, AB). The last is one animated sample at 0.50 internal scale.

| Scene | Render | Median | p95 | p99 | SD | Render CPU median | 1% low |
|---|---|---:|---:|---:|---:|---:|---:|
| on | 1.0.10 | 12.10 | 26.41 | 51.66 | 10.05 | 5.90 | 13.76 |
| off | 1.0.10 | 4.86 | 15.14 | 24.04 | 4.35 | 3.75 | 30.88 |
| reduced | 1.0.10 | 5.72 | 13.81 | 27.17 | 4.13 | 4.92 | 31.53 |

This series missed both animation targets. The observed median difference was +7.25 ms and p95 was +11.27 ms. Individual animated medians were 5.53, 17.03 and 15.50 ms, compared with static medians of 4.48, 4.62 and 6.02 ms. Separate asynchronous GL timers over 320 frames measured median foliage draw time of 0.28 ms and foliage shadow time of 0.51 ms (p95 of 0.38 and 1.54 ms). These timers cover selected GPU commands and cannot attribute all frame waits.

Earlier isolation with Os’ models on 1.0.9 gave consecutive medians of 25.00 and 13.00 ms for MC2 movement alone, 11.01 and 11.45 ms for neither, 15.94 and 11.59 ms for Bliss alone, 13.18 and 17.42 ms for both and 19.82 and 22.14 ms for neither again. A flight recording overlapped part of that diagnostic sequence. The reversal and host load make it unsafe to assign the whole difference to either shader.

With the shader held fixed, Bliss plant motion disabled and no reloads between samples, three interleaved 320-frame runs per mode gave 5.87 ms static, 6.70 ms with MC2 waving alone, 5.63 ms with Sway alone and 4.72 ms with both. The combined result was faster than the control in this sequence. These observations do not establish a causal animation cost. The 1 ms median and 2 ms p95 targets remain unverified. The next useful test is the same route at native resolution on the affected GPUs with concurrent GPU busy time and render-thread wait stacks, followed by a repeat at reduced internal scale.
