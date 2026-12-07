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
