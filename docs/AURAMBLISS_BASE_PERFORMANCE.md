# AuramBliss dense-base performance

Reproduce the scene and collect frame, GPU, and CPU data with the [dense-base
benchmark](../tools/aurambliss-qa/README.md#dense-base-benchmark). The table
records the stock shader baseline at `1607fa9`. The hidden Apple M4 Max
client used Forge 47.4.10, Oculus 1.8.0, Embeddium 0.3.31, Distant Horizons
3.3.3, AuramCore 1.0.45, Iron Chests 14.4.4 and the pack's compatibility
module at 1280 × 720. Each row uses three 90-frame repeats and three
separate GPU-query repeats.

| Fixture | Frame median, ms (range) | Frame p95, ms (range) | GPU world median, ms |
| --- | ---: | ---: | ---: |
| 64 loaded crystal chests | 5.83 (5.74–5.91) | 7.64 (7.48–7.72) | 2.71 |
| 256 loaded crystal chests | 12.63 (12.62–12.87) | 13.81 (13.60–15.33) | 3.77 |
| 512 loaded crystal chests | 22.88 (22.85–23.32) | 24.53 (23.84–27.36) | 3.95 |
| 512 empty crystal chests | 5.01 (5.01–5.19) | 6.78 (6.20–7.01) | 3.03 |
| 512 opaque obsidian chests | 6.16 (6.01–6.28) | 9.32 (8.90–9.85) | 2.85 |
| Mixed base, front | 25.11 (24.58–26.15) | 27.32 (27.28–29.63) | 4.00 |
| Mixed base, oblique shadows | 24.04 (22.48–25.98) | 28.12 (24.12–29.10) | 4.27 |
| Mixed base, outdoor camera | 12.44 (12.44–12.45) | 13.32 (13.17–13.46) | 3.23 |

The fixture verified all 512 client-side crystal chest display caches before
the loaded run. Frame time grew by 17.87 ms between empty and loaded crystal
chests while measured GPU world time grew by 0.92 ms. JFR found crystal chest
items in 191 of 449 render-thread execution samples and the shadow pass in
197. The leading leaf methods included translucent quad sorting, Oculus
entity vertex packing, and tangent calculation. The outdoor angle still
included shadow submissions from the chest wall behind the camera.

The largest repeatable GLSL opportunities were voxel-light propagation and
the sky/fog passes. On the mixed front view, the GPU medians were 0.745 ms
for LPV propagation, 0.593 ms for `composite3`, and 0.468 ms for
`deferred`. Captures verified hidden and unfocused windows, live DH and
LPV texture handles, and zero OpenGL errors in the eight views. The original
outdoor baseline used the flat seed before the landmark was added. The new
outdoor test uses the same position and draws a three-tower landmark
161 blocks away, beyond the eight-chunk vanilla render distance.

## Skip lighting for cloud rays that miss the active layers

Intersect each enabled layer once and reuse the intervals when marching.
Rays with no contribution return transparent cloud color before the shared
scattering and step-budget calculations. This preserves the unclipped
interval used for the near-biased sample spacing, the terrain cutoff, and
the five-block altostratus slab.

Three alternating reload pairs used the 64-chest mixed scene with six
allays. The candidate ran under the supported `AuramBliss.zip` name, with
the same options and active compatibility paths as the directory build.

| View and metric | Stock median, ms (range) | Candidate median, ms (range) |
| --- | ---: | ---: |
| Front, `deferred` GPU | 0.551 (0.545–0.577) | 0.518 (0.459–0.524) |
| Front, `composite3` GPU | 0.684 (0.669–0.685) | 0.638 (0.614–0.638) |
| Front, uninstrumented frame | 6.270 (5.937–7.071) | 6.067 (5.906–9.097) |
| Front, uninstrumented frame p95 | 7.492 (7.002–9.596) | 10.099 (6.890–12.007) |
| Outdoors, `deferred` GPU | 0.665 (0.625–0.678) | 0.652 (0.651–0.670) |
| Outdoors, `composite3` GPU | 0.682 (0.607–0.717) | 0.689 (0.684–0.698) |
| Outdoors, uninstrumented frame | 3.428 (3.413–5.809) | 3.422 (3.334–3.554) |
| Outdoors, uninstrumented frame p95 | 6.935 (6.724–7.031) | 7.048 (6.575–7.238) |

The front-view GPU pass improvements exceeded the measured pass spread.
Frame timing differed substantially between repeats, particularly p95.
Matched captures showed chest contents, clouds, and the distant three-tower
silhouette. The measured frames reported no OpenGL errors.
The Windows source audit linked 821 graphics programs and 24 compute stages
across the 11 default, compute, and compatibility cases.

An earlier LPV prototype replaced HSV value-only conversions with RGB
scaling. The front-view LPV pass moved from 0.538 ms to 0.533 ms and the
outdoor results overlapped. This candidate did not meet the performance
threshold and was discarded.
