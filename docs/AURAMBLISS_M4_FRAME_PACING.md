# M4 Max frame pacing at the player's settings

## December 7 Overworld control

The installed full pack used AuramCore 1.0.309, Neo-Voxy 0.4.53-beta.1, Oculus 1.8.0, GLA 1.0.1 and AuramBliss with 256³ compute lighting. The 1920 × 982 framebuffer matched a gameplay screenshot from the same day. The client kept the player's three-chunk near render distance, 64-section Voxy distance, VSync and 120 FPS cap. The disposable profile omitted Dynamic FPS because its unfocused setting caps a hidden window at 5 FPS. The renderer confirmed the window was hidden and unfocused, both occupancy replay hooks ran, and the GL error count was zero.

The integrated server used a copy of an explored Overworld near 3320.5, 97, −2263.5. The camera stood still, turned 85 degrees in place, then moved 38 blocks east and 28 south while turning 80 degrees. The last window repeated the movement in rain with two lit campfires. The benchmark held daylight fixed. This initial diagnostic run collected frame and pass timings together. Its single window per scene establishes the workload for subsequent comparisons.

| Scene | Frame median / p95 / p99 (ms) | Render-thread CPU median (ms) | GPU world median (ms) |
|---|---:|---:|---:|
| Stationary | 35.88 / 46.37 / 56.07 | 30.83 | 13.93 |
| Turn | 34.19 / 41.36 / 54.71 | 27.49 | 19.52 |
| Walk in clear weather | 48.47 / 84.27 / 113.19 | 38.40 | 19.33 |
| Walk in rain | 48.00 / 78.55 / 97.74 | 38.54 | 20.22 |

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
