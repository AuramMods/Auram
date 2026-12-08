# M4 Max frame pacing at the player's settings

## December 7 Overworld control

The installed full pack used AuramCore 1.0.309, Neo-Voxy 0.4.53-beta.1, Oculus 1.8.0, GLA 1.0.1 and AuramBliss with 256³ compute lighting. The 1920 × 982 framebuffer matched a gameplay screenshot from the same day. The client kept the player's three-chunk near render distance, 64-section Voxy distance, VSync and 120 FPS cap. The disposable profile omitted Dynamic FPS because its unfocused setting caps a hidden window at 5 FPS. The renderer confirmed the window was hidden and unfocused, both occupancy replay hooks ran, and the GL error count was zero.

The integrated server used a copy of an explored Overworld near 3320.5, 97, −2263.5. The camera stood still, turned 85 degrees in place, then moved 38 blocks east and 28 south while turning 80 degrees. The last window repeated the movement with two lit campfires. The copied save already had active precipitation. Server logs later showed the fixture’s vanilla weather commands failed, so the two walks do not establish a clear-versus-rain comparison. The benchmark held daylight fixed. This initial diagnostic run collected frame and pass timings together. Its single window per scene establishes the workload for subsequent comparisons.

| Scene | Frame median / p95 / p99 (ms) | Render-thread CPU median (ms) | GPU world median (ms) |
|---|---:|---:|---:|
| Stationary | 35.88 / 46.37 / 56.07 | 30.83 | 13.93 |
| Turn | 34.19 / 41.36 / 54.71 | 27.49 | 19.52 |
| First walk | 48.47 / 84.27 / 113.19 | 38.40 | 19.33 |
| Repeated walk with campfires | 48.00 / 78.55 / 97.74 | 38.54 | 20.22 |

Each game-probe window contained 300 frames. All 299 interior JFR intervals in each window exceeded 16.67 ms. Stationary Voxy geometry uploads and forced buffer drains were both zero. The Oculus shadow scope averaged 8.26 ms per stationary frame. During the two walks, the lighting-upload scope averaged 0.28 and 0.31 ms across all frames and peaked at 5.80 and 7.98 ms within an interval. The client tick averaged 14.42 and 13.53 ms across the walking frames, up from 4.17 ms while stationary. These are overlapping wall-time scopes. GPU pass timings describe the GL queries that GLA reports; Metal execution and presentation require separate timing.

The raw JFR, route, exact jar and shader-option hashes, screenshot, benchmark JSON, per-frame CSV, exporter and launch script are in the local campaign archive. The stock hashes and installed settings identify the baseline independently of changes to the active Prism instance. [Campaign archive](</Users/cyberpwn/Documents/Auram Benchmarks/2026-12-07-m4-frame-campaign>)

### Synchronous work in moving frames

In a second diagnostic run, synchronous Vapor capture ran in 141 of 299 rainy walking frames. It took 9.00 ms at the active-frame median and 32.44 ms at maximum, averaging 5.25 ms across all frames. During the walk following the clear-weather command, it averaged 7.32 ms across all frames. Local precipitation lookups still ran in that window. BiomeManager.getBiome appeared in 116 of 588 rainy render-thread method samples and 140 of 440 following the clear-weather command. Movement through loaded terrain exercises a substantial synchronous biome lookup cost.

Voxy live palette snapshots averaged 0.033 ms per rainy walking frame. Its lighting-upload scope ran in 19 frames with a 3.24 ms active median and a 4.34 ms maximum. In the same route, near shadow terrain replay averaged 1.21 ms and entity replay averaged 0.34 ms. Retaining invariant entity replay uniforms cut the measured entity scope to 0.16 ms in a separate rainy window, and from 0.92 to 0.47 ms while stationary. These first two runs saw different server tick costs, deferred startup work and overlapping host builds. Their whole-frame differences cannot establish a shipping decision.

The archive holds the two raw JFRs, method samples, interval exports and per-window summaries under the prefixes stock-stages and uniform-stages. Each diagnostic window had 299 measured interior intervals and every interval exceeded both frame budgets.

### Voxy partial upload submission

A hidden GLFW context on the same M4 Max and GLA 1.0.1 replayed the production upload plan on a synthetic translated 256³ volume with six edited cells. Each variant copied the retained regions and uploaded the same changed texels to a freshly allocated destination. After two warmups, 18 interleaved repetitions per variant measured host submission separately from packing. A blocking readback outside every timing window compared all 16,777,216 R16UI values and found zero mismatches.

| Upload source | Median host submission | Largest of 18 submissions |
|---|---:|---:|
| Strided rows from the original volume | 4.795 ms | 5.423 ms |
| Contiguous changed rows in host memory | 1.008 ms | 1.083 ms |
| Contiguous changed rows via a pixel-unpack buffer | 0.828 ms | 0.845 ms |

Preparing the contiguous buffer took a median 0.765 ms. The GL timer returned zero for these transfers. This fixture measures a single upload with a drained GPU queue. In-game publication latency and frame tails require a separate trial. The fixture source, runner and results are under lpv-staging in the campaign archive.


### Reusing biome corner offsets in Vapor

Eight interleaved 300-frame walks in one JVM exercised the live precipitation mask. The candidate reused the deterministic biome corner offsets and fetched the current biome from the live source for each lookup. The four windows per arm yielded 1,196 interior JFR intervals per arm.

| Arm | Active capture median | Capture mean across all frames | Frame p50 / p95 / p99 | Per-window p95 range | Over 16.67 / 12.50 ms |
|---|---:|---:|---:|---:|---:|
| Installed sampler | 15.20 ms | 8.57 ms | 46.01 / 107.69 / 160.80 ms | 82.71–124.92 ms | 96.15% / 99.33% |
| Cached offsets | 6.20 ms | 3.29 ms | 44.94 / 66.99 / 86.50 ms | 62.81–69.69 ms | 100% / 100% |

The stock windows included both the fastest individual frames and the longest stalls. Server tick load varied and JEI startup continued into the early route. The stage timings support a follow-up after JEI finishes. Neither arm met the frame budgets. Across separate unscored verification windows in this replay, 543 complete 35,937-cell precipitation masks matched the reference. The GPU probe found 14,491 occupied Vapor texels at the initial checkpoint. Both snapshots reported a 1920 × 982 framebuffer and GL error zero, including after shader reload.

The rain-repeat directory, JFR, CSV and rain-repeat-arms.txt hold this result. The diagnostic AuramCore JAR has SHA-256 `78b5d93d5d2010fac57451b5395c46ed8a2e3a8ebcd16ae47838465b573525cb`. The route’s weather transitions failed on this full pack. The explicit weather control sets the integrated server rain state, applies AuramCore’s local precipitation command as the player and samples both the input Vapor receives and the shader precipitation at the camera.

### Voxy worker reconstruction and render-thread submission

The incremental worker built a second volume from the same locked cached sections and immutable client palettes. Across 69 publications, the independently rebuilt CPU volume and the published GPU texture matched all 16,777,216 texels. The copied world exercised X, Y and Z shifts, glowstone placement and removal, a teleport across zero, shader reload and a return to the original area. Up to 810 live sections and 432 cached sections were reused in a rebuild. This run measured correctness. The full rebuild and GPU readbacks both ran outside the performance trial.

A separate dry walk measured two windows per transfer method after JEI completed startup. Both the camera’s shader precipitation and the precipitation input to Vapor read zero. Each window contained 300 frames.

| Transfer source | Active upload median (ms) | Active intervals / 598 | Whole-frame p50 / p95 / p99 (ms) | Over 16.67 / 12.50 ms |
|---|---:|---:|---:|---:|
| Stock strided host memory | 6.474 | 20 | 27.31 / 46.82 / 75.09 | 92.14% / 99.67% |
| Packed host memory | 0.850 | 23 | 29.99 / 48.35 / 74.09 | 93.98% / 99.83% |
| Packed pixel-unpack buffer | 0.579 | 20 | 30.79 / 52.72 / 89.06 | 97.16% / 99.83% |

Both packed variants reduced render-thread submission on the frames that uploaded lighting. Neither produced a repeatable whole-frame gain here. The PBO arm had the worst pooled p95. The packed-host windows had p95s of 44.57 and 56.11 ms, compared with 45.45 and 48.07 ms on stock. The full-pack proof log is in voxy-proof-run. Individual timings, worker spans, publication delays and transferred bytes are in staging-ab-arms.txt and staging-ab-publications.txt.

### Reusing section data and comparing upload regions

Two dry 300-frame walks per arm used the same loaded world and 256³ lighting. P95 includes 598 frame intervals per arm. The worker ran concurrently with rendering.

| Worker change | Frame p50 / p95 / p99 (ms) | Individual p95 range (ms) | Over 16.67 / 12.50 ms |
|---|---:|---:|---:|
| Stock | 23.46 / 41.59 / 52.84 | 39.15–43.79 | 85.79% / 98.66% |
| Reuse immutable palette snapshots | 23.35 / 41.61 / 53.84 | 40.90–42.52 | 81.61% / 96.66% |
| Reconstruct changed sections and exposed regions | 22.45 / 37.89 / 49.34 | 36.72–37.90 | 83.28% / 97.83% |
| Compare unchanged rows in bulk | 22.06 / 40.91 / 52.60 | 40.39–41.77 | 82.44% / 97.99% |

Snapshot reuse alone increased median active snapshot time from about 0.60 to 0.79–0.85 ms. Incremental reconstruction cut the two windows’ median request-to-publication delays from 271 and 217 ms to 129 and 155 ms. Its cached raw LOD arrays occupied 97.3 MB at the median and peaked at 103.3 MB. The compact-cache experiment stores runs of block identifiers, the component of those arrays that the lighting reconstruction uses.

Bulk row comparison reduced worker comparison time overlapping each rendered frame from 1.63 and 0.96 ms to 0.38 and 0.19 ms. Eighteen fixture configurations produced the same upload and copy boxes. Voxy commit `17005453` contains that change. Forge tests and the production slim-JAR build passed. The archive contains the full window results in reuse-ab-arms.txt and reuse-ab-publications.txt. An independent GPU readback also verified 81 PBO and 47 packed-host publications from the preceding transfer trial.

### Wet shader passes and final framebuffer copies

The wet Overworld scene reported 1.0 for both the Vapor input and shader precipitation. Stock averaged 21.90 ms of GPU world work in the first stationary profile, including 6.62 ms in composite12 (postprocessing and precipitation) and 4.57 ms in composite3 (including fog). All four moving weather profiles confirmed both rain inputs at 1.0. Each profiled window returned 300 GPU samples with no skipped frames or GL errors.

| Shader trial | Stock pass medians (ms) | Candidate pass medians (ms) | Result |
|---|---:|---:|---|
| Skip erosion noise when fog shape is zero, stationary composite3 | 4.770, 4.172 | 4.794, 4.527 | No repeatable stationary pass saving. Moving p95 warrants a moving GPU profile. |
| Simplify original caster vertex work, stationary shadow stage | 1.659, 2.081 | 1.658, 1.762 | Moving frame p95 rose from 65.00 to 69.20 ms. Discard. |
| Sample camera precipitation in the fullscreen vertex shader, moving composite12 | 5.907, 5.856 | 5.972, 5.619 | Moving frame p99 rose from 104.58 to 117.12 ms. Discard. |
| Use rain- and snow-specific constant arguments in the plane loops, moving composite12 | 6.151, 6.504 | 6.641, 6.284 | No repeatable pass saving. Discard. |

The fog screenshots had a stock-repeat mean absolute difference of 5.44 on the 0–255 RGB scale. Across builds it ranged from 3.08 to 5.31. The matched canopy silhouette and cloud outline remained visible in all four captures. The weather animation and temporal noise continued between snapshots. Cross-build differences within the repeat range bound this test's sensitivity. Both sets of Windows-targeted exports linked 821 graphics programs and 24 compute stages each across 11 NVIDIA, AMD and Intel configurations on the Mac. The archive contains both link reports and the original sources.

The final-pass copy trial changed five framebuffer-to-texture copies per frame to direct texture-image copies in the same hidden JVM. Each method ran twice with a stationary camera and twice in motion.

| Route | Stock frame p50 / p95 / p99 (ms) | Direct copy p50 / p95 / p99 (ms) | Stock over 16.67 / 12.50 ms | Direct over 16.67 / 12.50 ms |
|---|---:|---:|---:|---:|
| Stationary | 23.71 / 42.22 / 53.00 | 21.25 / 34.94 / 46.12 | 87.12% / 98.83% | 79.93% / 98.83% |
| Moving | 30.45 / 57.15 / 77.81 | 29.79 / 47.53 / 72.69 | 93.31% / 98.83% | 97.83% / 100.00% |

During the moving windows, the observed median CPU wall time spent issuing those five copies was 0.092 and 0.096 ms/frame on stock, 0.075 and 0.070 ms/frame with direct copy. The overall moving final-pass mean was 0.257 versus 0.254 ms. The large frame-tail change cannot be attributed to time inside the copy calls. The order-reversed trial and same-frame GPU readbacks test this candidate before any production decision. The full per-window results and call counts are in final-ab-scoped-gl.json, final-static-arms.txt and final-moving-arms.txt.

### Dense shadow replay on the Mac

The fixture summoned 20 entities and used the normal Oculus caster draws for every arm. The stock, uniform-reuse and terrain-batch arms each ran two stationary and two moving windows. Each window covered 300 frames on the settled client.

| Arm | Stationary p50 / p95 / p99 (ms) | Stationary over 16.67 / 12.50 ms | Moving p50 / p95 / p99 (ms) | Moving over 16.67 / 12.50 ms |
|---|---:|---:|---:|---:|
| Stock | 27.36 / 46.26 / 58.11 | 93.98% / 99.67% | 34.59 / 56.09 / 81.31 | 96.66% / 100.00% |
| Reuse invariant entity uniforms | 36.74 / 56.93 / 79.08 | 98.83% / 100.00% | 30.22 / 50.99 / 73.51 | 95.48% / 100.00% |
| Reuse uniforms and batch terrain replay setup | 29.10 / 48.03 / 71.51 | 98.33% / 100.00% | 32.63 / 50.82 / 69.76 | 99.33% / 100.00% |

For 16 stationary terrain draws, the stock path issued 240 state reads and 32 framebuffer binds. The batch issued 16 reads while recording commands, then 48 reads and six framebuffer binds while drawing the same 16 submissions. Stationary immediate replay averaged 0.901 ms/frame on stock. Batched command capture averaged 0.031 ms/frame, and the two batched flush windows averaged 0.399 and 0.471 ms/frame. Moving replay fell from 1.121 ms/frame to 0.047 ms of command capture plus 0.480–0.528 ms of flush work. Frame p95 improved in motion and worsened in the stationary scene.

Two same-frame comparisons matched all 16,777,216 shadow occupancy cells. All six arm snapshots returned nonempty occupancy and zero GL errors. Individual images include moving entities and clouds. Some cross-build differences exceeded the single stock-repeat RGB difference, so those images cannot establish exact pixel equality. The same-frame comparison directly verifies the lighting input. Separately, two final framebuffer copy checks each observed changes in all five destinations. The direct and original copies matched across 9,427,200 destination pixels per view. The archive includes shadow-repeat-scoped-gl.json, shadow-repeat-readbacks.json and shadow-repeat-views.jpg.

### Where the Atum client spent its frame

An eight-second Metal System Trace attached to the hidden Atum JVM after four lightly instrumented windows. The trace overlapped 96 complete walking frames and 171 turning frames. Times below are median / p95 milliseconds, aligned on the trace and JFR clocks.

| Atum measurement | Walking | Turning |
|---|---:|---:|
| Frame interval | 26.14 / 39.44 | 22.70 / 36.93 |
| Render-thread CPU | 23.22 / 30.78 | 20.11 / 25.29 |
| GPU active for this client | 7.38 / 8.05 | 7.69 / 8.77 |
| Main-thread Metal command-buffer submission spans | 17.76 / 28.58 | 16.88 / 24.97 |
| Window update and swap wall time | 1.00 / 4.10 | 0.98 / 4.18 |

The median frame started 15 command buffers when walking and 14 when turning. Instruments submission spans include command encoding and can overlap other frame work. The driver recorded three explicit GPU waits totaling 0.495 ms over the trace. Main-thread memory wiring totaled 3.645 ms over 849 events. The exported Core Animation drawable-wait table contained zero rows. The captured Atum frames have substantial render-thread and command-encoding cost even with GPU execution under 9 ms at p95.

Before Instruments attached, Atum p50/p95/p99 were 18.55/25.04/28.02 ms standing, 22.00/28.07/34.47 turning, 26.20/40.03/49.14 on the first walk and 24.17/39.18/59.28 on its repeat. A separate Overworld control measured 22.58/35.15/48.64 standing, 28.28/51.79/74.00 turning, 27.86/55.64/74.65 on dry movement and 35.91/56.03/70.75 with both rain inputs confirmed wet. These runs still issued one LPV timer query per scored frame. The combined controls omit that query to measure its influence.

A 12-second native sample captured 819 Overworld render-thread stacks during diagnostic setup and wet movement. The outermost named GLA entry points included 47 stacks in glDrawElements, 36 in glMultiDrawElementsBaseVertex, 24 in glClear, 13 in glTexSubImage3D and eight in glBufferSubData. Sixty-nine stacks included Metal command-buffer submission. The largest group of 619 samples had another or unresolved outer entry. The archive contains the trace, raw native sample, aligned frame CSVs, atum-short-driver-report.txt and overworld-light-native-report.txt.

### Repeated wet biome lookups and Vapor mask upload

Eight settled walks with both precipitation inputs at 1.0 compared the seeded-corner cache against caching the winning corner as well. The latter still resolves the biome at that corner from the current world. Four more walks isolated the CPU cost of packing the open-block mask for the compute shader.

| Trial arm | Median active CPU work (ms) | Frame p50 / p95 / p99 (ms) | Per-window p95 range (ms) | Over 16.67 / 12.50 ms |
|---|---:|---:|---:|---:|
| Seeded corners | 4.676 | 33.74 / 50.43 / 66.04 | 49.40–52.87 | 99.41% / 100% |
| Cached winning corner | 1.787 | 32.08 / 48.61 / 67.73 | 47.07–52.77 | 99.75% / 99.92% |
| Scalar open-mask packing | 0.854–0.863 | 31.12 / 47.57 / 63.54 | 46.41–49.66 | 99.50% / 99.83% |
| Bulk open-mask packing | 0.291–0.294 | 31.99 / 46.19 / 59.78 | 46.19–46.45 | 99.83% / 100% |

Wet capture across all frames averaged 2.472 ms with the seeded corners and 1.210 ms with the winning corner. Every one of the 519 full 33³ reference masks matched, including 430 with positive biome-query counts. The visual fixture observed 21,896 occupied Vapor texels through changed cover and 15,119 after shader reload. Cross-arm screenshot RGB mean absolute differences ranged from 3.88 to 9.86 against 10.52 for the stock repeat.

The open-mask GPU upload itself took about 0.09 ms with either method. Each of 309 GPU readbacks matched all 549,250 reference words. The production implementation supports native little-endian bulk transfer and the existing scalar layout on big-endian buffers. The regression test exercises both byte orders, sparse and empty masks, and adjacent guard data.

The three AuramCore source commits are 9490c7d6, b27e968b and 77be77bf. Their combined pre-release reobfuscated JarJar has SHA-256 b8a7898370090982fac4727eea9200f39360b2660bf4b8dcfcddf497e18514f5. The archive contains winner-ab.jfr, winner-ab-sampler-arms.txt, winner-ab-upload-details.txt and winner-ab-upload-arms.txt. These are individual trial results at the existing settings.

### Stock control without the per-frame LPV timer

The same stock client ran both routes with the normal LPV GPU query disabled. Each scored window below has 299 interior intervals. A separate diagnostic trace attached after all four Atum gameplay windows. All scenes exceeded the 16.67 ms and 12.50 ms targets at p95.

| Scene | Frame p50 / p95 / p99 (ms) | Over 16.67 / 12.50 ms |
|---|---:|---:|
| Overworld stationary | 20.45 / 32.94 / 38.31 | 64.5% / 88.3% |
| Overworld turning | 21.87 / 34.93 / 43.40 | 72.9% / 95.3% |
| Overworld dry walk | 23.93 / 49.18 / 90.21 | 84.6% / 98.0% |
| Overworld rainy walk | 34.38 / 53.16 / 62.10 | 100% / 100% |
| Atum stationary | 16.73 / 22.61 / 23.99 | 50.8% / 100% |
| Atum turning | 21.02 / 28.96 / 37.55 | 88.6% / 100% |
| Atum first walk | 22.35 / 35.11 / 42.36 | 84.9% / 100% |
| Atum repeated walk | 23.34 / 35.12 / 41.94 | 82.9% / 100% |

Instruments overlapped 114 complete Atum walking intervals and 152 turning intervals on the repeated trace. Walking medians were 26.73 ms between frames, 23.03 ms of render-thread CPU, 7.17 ms of GPU activity and 17.90 ms overlapping main-thread command-buffer submission. Turning medians were 20.96, 18.69, 7.60 and 15.97 ms, respectively. The driver reported zero explicit GPU waits on the main thread. Window-update and swap wall time was 1.02 ms at the walking median and 1.59 ms at p95. These measurements reproduce the earlier CPU/driver split with one fewer issued query per frame. A Gradle build overlapped the second scored Atum walk and the subsequent diagnostic trace. The first scored walk finished before that build started.

The stock Overworld client reported wet inputs of 1.0 for Vapor and 0.984 for the shader. Post-score Java sampling found 150 of 452 wet-motion render-thread samples in the vanilla biome lookup as leaf. A 12-second native sample observed Metal submission in 95 of 854 render-thread stacks. The animated-atlas scope averaged 1.57 ms and reached 17.01 ms at p95 in the scored rainy walk. The raw archive includes stock-a-summary.json, combined-stock-a-overworld-methods.txt, combined-stock-a-overworld-native-report.txt, combined-stock-a-atum-aligned.csv and noquery-short-driver-report.txt.

### First combined clean builds

The intermediate build used AuramCore’s seeded biome corner offsets and Voxy’s unchanged-row comparison. The next build added the cached winning biome corner and bulk open-mask packing. Each build ran both routes in fresh clients against the pinned stock game, using the same probe and camera path. Each cell reports p50 / p95 / p99 in milliseconds followed by the percentages of intervals above 16.67 / 12.50 ms. These are single-launch comparisons.

| Scene | Intermediate build | All three Core changes + Voxy |
|---|---:|---:|
| Overworld stationary | 19.47 / 30.42 / 34.40 · 65.2% / 93.0% | 19.63 / 34.03 / 41.30 · 67.6% / 97.3% |
| Overworld turning | 21.07 / 34.22 / 40.94 · 85.6% / 98.0% | 22.42 / 39.92 / 50.24 · 81.6% / 99.0% |
| Overworld dry movement | 24.31 / 44.44 / 63.21 · 82.9% / 99.7% | 24.16 / 46.22 / 67.73 · 83.3% / 96.3% |
| Overworld rainy movement | 35.80 / 48.93 / 55.78 · 100.0% / 100.0% | 34.22 / 50.83 / 63.88 · 100.0% / 100.0% |
| Atum stationary | 16.86 / 21.91 / 22.98 · 54.2% / 100.0% | 16.89 / 22.52 / 24.54 · 53.8% / 100.0% |
| Atum turning | 20.15 / 25.96 / 31.12 · 89.6% / 100.0% | 19.74 / 26.41 / 45.42 · 94.3% / 100.0% |
| Atum first walk | 20.97 / 36.99 / 65.80 · 74.2% / 100.0% | 21.32 / 33.10 / 41.10 · 76.9% / 100.0% |
| Atum repeated walk | 20.43 / 32.13 / 36.31 · 68.2% / 99.7% | 19.68 / 30.86 / 36.69 · 64.5% / 100.0% |

In rain, the combined build reduced mean render-thread CPU from 25.95 to 21.17 ms per frame. Inclusive Vapor tick wall time fell from 7.37 to 1.84 ms, client tick from 11.93 to 9.78 ms, and rendering rose from 17.14 to 19.10 ms. Wet movement still missed the 60 FPS frame budget in every interval. The first and repeated Atum walks improved from stock p95s of 35.11 and 35.12 ms to 33.10 and 30.86 ms. Overworld turning p95 rose from 34.93 to 39.92 ms. The repeat controls and exact-file comparisons determine how much of each change persists across launches.

The active AuramBliss shader tree and quality settings matched stock. The all-three-Core input JAR was b8a7898370090982fac4727eea9200f39360b2660bf4b8dcfcddf497e18514f5 and Voxy was 5d490044fd846c673d5a74ede4e1e7e79cab0914fe0380c64c5011f4dbc92134. The archive keeps full-resolution images, packed-depth measurements, raw and comment-free property values, and per-window CPU observations alongside the combined-core-voxy and combined-bulk-corners runs.

### Fenced textures for animated atlas uploads

When the stock GLA renderer has three pending staging textures, it falls back to an upload per sprite region. Eight settled rainy walks alternated the stock limit with a twelve-page limit. Both paths preserved upload order, source pixels and fences. The extra pages consume at most 9 MiB of texture storage, allocated on demand.

| Measurement | Three pages | Twelve pages |
|---|---:|---:|
| Atlas wall time per frame, range of four window means | 1.27–1.60 ms | 0.31–0.36 ms |
| Atlas wall time per frame, range of four window p95s | 9.65–18.14 ms | 0.66–0.78 ms |
| Whole frame p50 / p95 / p99 | 33.79 / 51.49 / 72.62 ms | 32.85 / 48.48 / 63.72 ms |
| Window p95 range | 51.05–52.52 ms | 46.58–51.08 ms |
| Over 16.67 / 12.50 ms | 99.58% / 100% | 99.58% / 99.92% |

Counters from complete one-second intervals inside the four stock walks recorded 45 exhausted-page batches and 225 single-region fallback copies. The expanded pool used one of the extra pages on 55 occasions with zero fallback copies in its matched intervals. After timing, 210 GPU readbacks verified the destination region against the original staged RGBA pixels. The post-reload snapshot confirmed the active pipeline at 1920 × 982 with zero GL errors.

Retained in Voxy commit 4a2fc7ba. The Forge client tests and slimJar task passed. The clean pre-release artifact containing both Voxy changes has SHA-256 ebd91fc18311a00a7844657ff21959b62f6a46032a57e750982c7c1a0adf5124. The archive contains atlas-pages-ab-arms.txt, atlas-pages-ab-counters.txt, the actual console with parity observations and the scored JFR.

### Wet-biome boundary and settled rain repeat

In a second set of four interleaved walks per arm, the seeded-corner sampler reduced active precipitation capture from 12.96 to 4.39 ms at the median. Stock frame p50/p95/p99 were 35.02/54.72/72.25 ms. The candidate recorded 31.20/47.32/57.72 ms. Stock missed the 60/80 FPS budgets in 98.41%/100% of intervals and the candidate in 99.83%/100%. The percentage near the 60 FPS threshold moved independently of the median and slow-frame tail.

The separate fixture matched 612 full erosion masks during movement, changed cover, rain restart and reload. The client confirmed neighboring desert and plains biomes after the server replaced them. A second boundary trial with the winning-corner cache matched 89 full masks and 2,599,566 live biome lookups. Active Vapor remained present after cover changed. Matched screenshots showed the same terrain, overcast lighting, visible rain and campfire plume; particle positions varied. RGB MAE was 7.38 between stock repeats, 3.70 between candidate repeats and 5.46–9.46 across arms. Two of four cross-arm pairs exceeded the stock-repeat value. The archive holds both raw route logs and rain-settled-views.jpg.

The production AuramCore worktree completed its full Gradle build with the tested pack’s AuramAdapt 3.0.4 dependency. All 273 Core tests and the bootstrap test passed. Using the default dependency on this machine failed compilation against an older Adapt API. The build property auramAdaptJar selects the dependency used by the actual game.

### Distant shadows and lighting invalidations

The Voxy far-shadow experiment bounded a coverage lookup using the submitted near terrain. Across two trials per arm, the stock far-shadow GPU pass took 2.72 and 3.38 ms at the median, versus 3.11 and 3.19 ms with bounds. The near-shadow pass measured 0.66–0.76 ms independently. Whole-frame stock p50/p95/p99 were 29.61/47.53/62.98 ms and bounded were 29.09/40.84/60.13 ms. All intervals exceeded both budgets. The stock window p95 ranged from 36.50 to 53.33 ms. Both bounded depth buffers matched the second stock buffer byte-for-byte at the first sun angle. The second angle varied within each arm. The experiment produced no reproducible savings on the intended GPU pass, so the original shader stays in the pack. The archive includes all eight float depth buffers and distant-shadow-ab/depth-comparison.json.

A separate Voxy trial filtered lighting invalidation requests outside the current volume. In the complete seconds inside all four filtered timing windows, the filter rejected zero requests. Each walking window, including both stock controls, still published eight times with 16 changed regions. Post-score edits and a vertical teleport did exercise the filter. The 256³ volume at the elevated position reported 102,819 occupied cells, 28 emitting cells and zero GL errors.

| View | Stock frame p50 / p95 / p99 | Filtered p50 / p95 / p99 | Stock over 16.67 / 12.50 ms | Filtered over 16.67 / 12.50 ms |
|---|---:|---:|---:|---:|
| Stationary | 17.05 / 28.44 / 34.25 | 17.07 / 29.27 / 33.24 | 53.01% / 86.96% | 52.34% / 85.79% |
| Moving | 21.94 / 39.13 / 54.17 | 21.06 / 37.65 / 55.96 | 78.93% / 94.65% | 77.76% / 94.98% |

The filter did not avoid work inside the sampled walking windows and moving p99 increased. Keep the existing invalidation behavior. The counter joins and frame distributions are archived as invalidation-ab-counters.txt and invalidation-ab-*-arms.txt.

### Compact section reuse for the 256³ Voxy lighting volume

The worker can reuse a region of the published volume when its source blocks, live-versus-LOD ownership and clipped bounds still match. The compact representation stores runs of block IDs for cached LOD sections. A palette snapshot on the render thread remains independent of later chunk mutations. One raw-cache arm instead retained complete section voxel words. Two moving gameplay windows per arm used the same client.

| Arm | Frame p50 / p95 / p99 (ms) | Over 16.67 / 12.50 ms | Median request-to-publication in each window |
|---|---:|---:|---:|
| Full rebuild | 21.11 / 40.02 / 55.00 | 77.76% / 96.82% | 294.6 / 196.8 ms |
| Reuse with raw section words | 20.76 / 35.02 / 44.65 | 75.25% / 95.32% | 124.4 / 110.7 ms |
| Reuse with compact runs | 20.16 / 35.00 / 54.46 | 75.92% / 95.82% | 141.3 / 134.7 ms |

Compact runs retained 7.26–7.30 MB of encoded section data at the window medians and peaked at 7.60 MB, versus 96.47 MB median and 103.28 MB peak for raw words. These counts exclude map entries, client palette snapshots and the fixed 128 KiB encoding scratch buffer. One compact publication took 549.5 ms, compared with a stock maximum of 563.5 ms. The improvement is clearest in typical publication latency. Stock’s last timing window ran after the compact arm and its QA instance still held the previous arm’s unused arrays. The production full-rebuild control contains no such cache.

Across 86 separate publications the worker output matched a full oracle and GPU readbacks matched all 16,777,216 texels each time. The route covered axis shifts, negative coordinates, edits, return travel and shader reload. Voxy commit c1857f7f retains the compact path for the measured 256³ volume. Smaller volumes keep direct reconstruction. The Forge build includes a regression test for long runs, maximum 20-bit IDs, alternating IDs and independent changes to light and biome bits. The clean JAR combining all three Voxy changes is 7e254453c1467a00191d49a714eef7166669849704c671c5b2ea192b940160ea.

### Final framebuffer copy and near-shadow submission

Reversing the direct framebuffer-copy trial removed its apparent moving-frame gain. The moving p95 went from 35.35 ms on stock to 37.79 ms with direct copies. Median time for the five copy calls differed by about 0.001 ms. Same-frame GPU parity passed. The production pack keeps the existing copy implementation.

The retained companion groups compatible terrain occupancy draws on macOS and reuses frame-invariant entity uniforms. In a sampled batch it retained all 16 draws, reduced state reads from 240 to 64 and framebuffer binds from 32 to 6. Two same-frame occupancy checks matched all 16,777,216 cells. With the same intermediate Core and Voxy builds, companion off/on p95 was 30.42/27.08 ms stationary, 34.22/28.94 turning, 44.44/38.79 walking in clear weather and 48.93/45.81 walking in rain. The game exercised the real terrain and entity hooks. All 83 uncompressed entries of the pack-built companion matched the tested artifact. Pack commit 926be68f contains the source and jar.

### Rainy movement on Metal

The stock minimal-probe run recorded 236 complete rainy walking frames within the Instruments trace. Median frame interval was 39.43 ms, render-thread CPU 34.65 ms, GPU active time 25.43 ms and main-thread command-buffer submission overlap 32.81 ms. Median client tick time was 17.56 ms. These clocks overlap. Explicit GPU waits occurred in eight trace-wide events totaling 75.19 ms. Their per-frame median and p95 were zero, with 11.10 ms at p99. The trace exported zero drawable-wait rows. Under these conditions, eliminating explicit waits alone cannot recover the frame budget. In contrast, the repeated Atum walk measured 7.17 ms median GPU activity and 23.03 ms render-thread CPU.

GPU interval exports and frame-by-frame intersections are archived under minimal-stock-a-overworld-metal-* and minimal-stock-a-overworld-aligned.csv. Instruments ran during a separate diagnostic window after the four scored scenes. Before Instruments started, the scored stock rainy walk measured 34.54 / 48.11 / 93.48 ms p50 / p95 / p99. Both local weather inputs were wet, and a subsequent 256³ readback reported 1,470,772 occupied cells, 2,663 emitting cells and zero GL errors.

### Production delivery

AuramCore 1.0.310 and Forge Voxy 0.4.54-beta.1 were published from their production branches. The Prism instance received the downloaded runtime jars. The respective SHA-256 digests matched the builds, GitHub release assets, installed files, campaign checkout and replay inputs. The pack-owned companion uses its existing filename.

| Component | Retained source cycles | Release source | Pack commit | Installed file and SHA-256 |
|---|---|---|---|---|
| AuramCore | 9490c7d6, b27e968b, 77be77bf | 82cd9825 | 4c12947d | AuramCore-1.0.310.jar · `9cc0e4526c8a03c23bae47d1f1fb54f38da853f699ebf07e24be5fe895c6900a` |
| Forge Voxy | 17005453, 4a2fc7ba, c1857f7f | 4edf3d20 | 6e7127e6 | neo-voxy-0.4.54-beta.1.jar · `1c23846a17e05f4c46fb7ed35bcdc90783c64f719ee3fed3f204a7a601e7e70d` |
| Companion | 926be68f | 926be68f | 926be68f | auramphoton-compat-0.1.0-dh333.jar · `bbb87022ce9af1eb3d3a4914bcf11cababd9e501049346f54876e4671a6caf73` |

The prior installed filenames were AuramCore-1.0.309.jar and neo-voxy-0.4.53-beta.1.jar. The Core production build ran all 274 tests, including its bootstrap test. The Voxy Forge build passed 123 tests and skipped the adjacent-column write benchmark. All code entries in the release jars matched the game-tested candidates. Core differed in its manifest and mod metadata. Voxy differed in mod metadata and in line ordering of its 20-line access transformer file. The same 20 lines were present. Both repositories and the pack accepted fast-forward pushes; the scoped commits are on the production branches. Voxy retained its prerelease designation. The pack content update did not publish a launcher build. [AuramCore release](https://github.com/AuramMods/AuramCore/releases/tag/1.0.310) · [Forge Voxy prerelease](https://github.com/AuramMods/voxy/releases/tag/v0.4.54-beta.1) · [Pack delivery](https://github.com/AuramMods/Auram/commit/6e7127e6)

### What remains on the installed build

The released files ran the separate rainy Metal capture successfully. Across 239 aligned walking frames, median interval was 34.41 ms, render-thread CPU 22.76 ms, client tick 6.29 ms, GPU activity 29.96 ms and main-thread submission overlap 26.42 ms. Stock medians on the matching diagnostic were 39.43, 34.65, 17.56, 25.43 and 32.81 ms respectively. These are independent launches, and the submission, CPU and GPU spans overlap. On the released build, 93.3% of traced frames contained more than 16.67 ms of GPU activity and 79.9% contained more than 16.67 ms of render-thread CPU.

Explicit GPU waits affected 26 of the 239 release frames, with 9.77 ms of wait overlap at p95 and 20.07 ms at p99. Among the 213 frames with zero explicit waits, the frame interval was still 33.98 ms median and 57.73 ms p95. No drawable-wait rows were exported. Across independent launches, the final wet GPU readbacks on stock, selected and released profiles all reported 2,663 emitting cells, 251 emitting palette entries and GL error zero. Total occupied cells varied between 1,470,643 and 1,470,772. The same-frame cell-by-cell oracles are documented above.

For Atum the remaining practical target is fewer CPU/driver submissions for the same draws. In the wet Overworld a CPU-only fix cannot explain a path to 60 FPS on these captures. GPU work also exceeds the budget, especially in the timed precipitation/postprocessing and fog passes. The measured shader rewrites and direct framebuffer copy did not establish a repeatable saving that closes that gap.

### Stock and installed distributions at the player's settings

Each cell summarizes 299 interior frame intervals from a warmed 300-frame window. The four launches per dimension ran in stock, selected, installed, stock order, with fresh save copies. The selected and installed binaries had identical class files. The tables use the nearest-rank percentile (rank rounded up). The individual diagnostic windows.txt quick summaries round the zero-based index to the nearest observation, so a displayed percentile can differ by one sorted frame. Miss percentages use all 299 intervals and the exact 1000/60 and 1000/80 ms cutoffs.

The stock range covers both minimal-probe control launches. The retained range covers the selected build and its first installed replay. Stock and retained profiles had identical shader-tree digests and normalized shader, Oculus and game options. Both dimensions ran on the integrated server. Light and depth readbacks occurred outside gameplay timing windows. The separate wet Instruments windows are excluded.

#### Overworld

| Scene | Stock A p50 / p95 / p99 ms | Installed p50 / p95 / p99 ms | Stock A–B p95 range | Retained p95 range | Installed over 60 / 80 (%) | Installed p95 gap to 60 / 80 (ms) |
|---|---:|---:|---:|---:|---:|---:|
| Stationary | 19.92 / 31.48 / 39.78 | 14.91 / 24.24 / 25.72 | 27.86–31.48 | 24.24–28.36 | 23.75 / 85.62 | 7.57 / 11.74 |
| Turn | 22.03 / 34.33 / 40.27 | 17.86 / 28.11 / 37.42 | 30.59–34.33 | 28.11–35.15 | 65.89 / 96.99 | 11.44 / 15.61 |
| Dry walk | 24.57 / 46.39 / 74.04 | 23.11 / 42.20 / 67.54 | 41.78–46.39 | 40.53–42.20 | 76.59 / 93.31 | 25.53 / 29.70 |
| Rainy walk | 34.54 / 48.13 / 93.61 | 35.58 / 59.11 / 68.44 | 48.13–48.39 | 46.69–59.11 | 99.67 / 100.00 | 42.44 / 46.61 |

final-dry RGB mean absolute error was 1.24 between stock repeats and 1.63–2.14 across stock and retained builds (0–255 scale).
final-wet RGB mean absolute error was 1.48 between stock repeats and 1.26–1.41 across stock and retained builds (0–255 scale).

#### Atum

| Scene | Stock A p50 / p95 / p99 ms | Installed p50 / p95 / p99 ms | Stock A–B p95 range | Retained p95 range | Installed over 60 / 80 (%) | Installed p95 gap to 60 / 80 (ms) |
|---|---:|---:|---:|---:|---:|---:|
| Stationary | 16.98 / 22.45 / 23.30 | 14.94 / 20.79 / 25.05 | 22.45–22.48 | 16.51–20.79 | 36.45 / 100.00 | 4.12 / 8.29 |
| Turn | 19.74 / 25.29 / 55.55 | 19.58 / 28.75 / 44.50 | 24.97–25.29 | 21.33–28.75 | 77.93 / 100.00 | 12.08 / 16.25 |
| First walk | 20.24 / 29.67 / 39.19 | 20.70 / 32.24 / 41.64 | 29.67–30.24 | 27.12–32.24 | 71.91 / 100.00 | 15.57 / 19.74 |
| Repeated walk | 16.45 / 26.21 / 37.55 | 17.79 / 31.62 / 41.59 | 26.21–29.73 | 30.55–31.62 | 56.19 / 96.66 | 14.96 / 19.12 |

final-atum RGB mean absolute error was 0.56 between stock repeats and 0.37–0.57 across stock and retained builds (0–255 scale).

The selected Atum stationary window reached 16.51 ms p95 once. On the production-file replay the same view measured 20.79 ms. The repeated Atum walk had longer p95 in both retained launches than in either stock launch. Rainy movement also varied substantially. The largest reliable savings are in the individually verified CPU stages and lighting publication latency. Across these launches, the strongest whole-frame improvement was in stationary Overworld and dry walking. Measured external CPU load varied, and the host observations are too sparse to adjust these results for it.

The screenshot pairs preserve the Overworld treeline, clouds, shadowed roof, wet canopy visibility and Atum silhouettes. HUD timings, rain streaks and smoke particles differ. The earlier independent stock dry repeat had RGB MAE 4.97. In both wet and dry captures, independent-launch depth CRCs can differ even between stock repeats. All final packed-depth targets retained their resolution and format and reported GL 0. The same-frame full-volume oracles give the stronger correctness check for the changed lighting paths.

#### Independent repeat with the installed Overworld files

The first production replay had a longer rainy tail than both stock controls. After the reverse stock pair, a further fresh-world replay used the same installed hashes and ordinary four-window route. The rainy p95 fell from 59.11 to 45.38 ms, compared with 48.13 and 48.39 ms for stock. The repeat establishes that the longer rainy tail was not consistent. It also leaves insufficient evidence for a repeatable rainy p95 gain. Dry walking medians were 22.80 and 23.11 ms on the released files versus 24.10 and 24.57 ms on stock.

| Overworld | Second installed p50 / p95 / p99 (ms) | Both installed p95s (ms) | Second installed over 60 / 80 (%) | Second p95 gap to 60 / 80 (ms) |
|---|---:|---:|---:|---:|
| stationary-1 | 16.36 / 29.97 / 38.61 | 24.24 / 29.97 | 48.49 / 73.91 | 13.30 / 17.47 |
| turning-1 | 20.64 / 33.47 / 41.18 | 28.11 / 33.47 | 81.27 / 97.99 | 16.80 / 20.97 |
| walk-clear-1 | 22.80 / 41.55 / 73.36 | 42.20 / 41.55 | 73.91 / 95.32 | 24.88 / 29.05 |
| walk-rain-1 | 30.49 / 45.38 / 51.99 | 59.11 / 45.38 | 100.00 / 100.00 | 28.71 / 32.88 |

Neither installed launch sustained the 60 or 80 FPS target at p95 in any tested scene. The raw per-launch distributions, hashes, Metal exports, parity checks, trial patches and reproduction commands are archived under [the campaign directory](</Users/cyberpwn/Documents/Auram Benchmarks/2026-12-07-m4-frame-campaign>). REPLAY.md gives the launch commands and LEDGER.md records the cycle decisions. The release evidence is under delivery/.
