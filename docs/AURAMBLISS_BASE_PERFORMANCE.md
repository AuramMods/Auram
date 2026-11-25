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

## Animated entity scaling

The minimal-client entity sweep held 256 loaded crystal chests, 32 banners,
36 glass blocks, 16 colored candle clusters, and four campfires fixed. Each
row uses three repeats of the same front camera on the cloud update.

| Allays | Frame median, ms (range) | Frame p95, ms (range) | GPU world median, ms |
| ---: | ---: | ---: | ---: |
| 0 | 13.75 (13.56–13.77) | 14.87 (14.60–14.98) | 3.81 |
| 24 | 14.28 (14.15–15.09) | 15.78 (15.47–16.40) | 3.82 |
| 96 | 20.15 (20.06–20.31) | 25.81 (24.30–25.95) | 3.89 |

The frame median grew by 6.40 ms while measured GPU rendering grew by
about 0.08 ms. The 24-allay scene still fit within 16.67 ms at p95 on all
three repeats. The 96-allay scene exceeded it on every repeat.

## RF streaks and Vapor under load

An RF prototype intersected the active RF bounds before fetching scene
depth in the two streak draws. A local AuramCore route ran at 100 million
RF/t through a bend. The scene also had four lit campfires and colored
candles. All six runs confirmed active RF and Vapor textures. Daylight and
rainy-night captures showed moving streaks and illuminated Vapor.

The prototype moved the `composite6` GPU median from 0.036 ms
(0.034–0.037) to 0.033 ms (0.030–0.035). Median frame time was 9.76 ms
(9.57–10.15) with the original shader and 9.82 ms (9.18–10.61) with the
prototype. The ranges overlap and the gain in the target pass was 0.003 ms.
The prototype was discarded.

## Shadow tangent prototype

The prototype omitted entity tangents during shadows when none of the
linked shadow programs consumed that vertex input. A test shader that
consumed the attribute restored regular tangent calculations. The minimal
512-chest median moved from 23.72 ms (22.92–24.42) to 22.21 ms
(22.18–24.55). Median p95 moved from 24.75 to 23.10 ms.

In the full pack, the paired front comparison with the cloud shader held
fixed measured 13.06 ms (12.34–15.40) with regular tangents and 17.38 ms
(12.90–17.57) with the prototype. Median p95 increased from 17.10 to
22.25 ms. The full pack uses Flerovium's model submission path and the
measured gain from the minimal scene did not transfer. The prototype was
discarded.

## Packed translucent sort prototype

Two local probes sorted packed distance and index keys in place of the
separate key and index sorts. They matched the exact index order of the
original vanilla and Embeddium sorters on five array sizes from 1,024 to
131,072, including ties, signed zero, infinities, and NaN handling. The
minimal replay exercised a 78,336-quad batch. The full pack exercised the
vanilla path with a smaller observed 3,072-quad batch.

| Replay | Original frame median, ms (range) | Packed frame median, ms (range) | Original → packed p95, ms |
| --- | ---: | ---: | ---: |
| Minimal, 512 loaded crystal chests | 22.72 (22.37–23.50) | 21.67 (21.29–22.61) | 24.34 → 22.93 |
| Full pack, mixed 512-chest front | 22.72 (19.37–23.62) | 22.63 (21.49–23.23) | 30.61 → 30.00 |

Four alternating pairs showed a 1.05 ms improvement in the minimal scene.
The full-pack medians differed by 0.09 ms and the within-pair changes varied
in both directions. The prototype was discarded.

## Cyclic sound scans

The live-base recording attributed 33 of 219 render-thread samples to Cyclic
sound handling. Cyclic 1.13.6's `SoundmufflerBlock` and `BlockSoundRecorder`
each call `BlockstatesUtil.findBlocks` during Forge sound events. Auram's
configured search radii are six and eight blocks. A client index of the
matching block positions per loaded section could reduce those searches.
It would need to handle chunk unload, block edits, and the existing lookup
order. The muted test fixture did not reproduce the live sound workload.

## Final full-pack comparison

The full Auram pack at `1607fa9` used the existing compatibility JAR and
reloaded the original shader and the cloud update in the same hidden client.
Each view had three warm repeats per shader. The seed included the same DH
landmark cache for both shaders. The trial sort was disabled during these
measurements.

| View and metric | Original median, ms (range) | Cloud update median, ms (range) |
| --- | ---: | ---: |
| Front frame | 19.75 (18.73–19.81) | 19.63 (19.02–20.16) |
| Front frame p95 | 24.73 (24.44–25.52) | 28.06 (23.19–28.25) |
| Front GPU world | 4.85 (4.81–5.17) | 5.14 (4.98–5.25) |
| Outdoors frame | 27.47 (25.31–28.29) | 27.03 (24.86–28.12) |
| Outdoors frame p95 | 33.43 (31.82–37.22) | 35.42 (28.05–35.97) |
| Outdoors GPU world | 4.39 (4.26–4.40) | 4.36 (4.26–4.61) |
| Outdoors GPU DH | 0.125 (0.123–0.129) | 0.126 (0.123–0.128) |
| Outdoors GPU `deferred` | 0.653 (0.646–0.656) | 0.627 (0.585–0.628) |
| Outdoors GPU `composite3` | 0.644 (0.632–0.683) | 0.682 (0.629–0.702) |

The full-pack median frame differences were smaller than the repeat spread.
Frame p95 was higher in two of three front-view pairs. The outdoor deferred
pass improved, while the full-pack fog pass and front GPU total did not
reproduce the minimal replay gains. The change is a measured win in the
targeted GPU passes and scene. The full-pack measurements do not establish a
frame-rate gain.

The final full-pack captures showed the chest contents, tinted glass,
colored light, shadows, campfire Vapor, and the distant towers in both
versions. Depth readback found 273,096 original and 273,583 updated pixels
with only opaque DH depth. The packed depth channels matched all 921,600
source pixels in both shaders. Launcher-state assertions returned
`visible=0 focused=0 gl=0`.

A separate macOS reflection replay compared the original shader and the
cloud update over a water pool by day and during rainy night. Both showed
sky reflections, moving RF streaks, and lit campfire Vapor. The probe
confirmed live RF and Vapor textures for all four captures.

The full-pack CPU reprofile during the shadow trial still found crystal
chest item rendering in 1,189 of 2,826 render-thread execution samples and
Oculus shadows in 903, with overlap. The leading specific costs included
Embeddium `MergeSort` (165 leaf samples) and Oculus's model-to-entity vertex
serialization (133 leaf samples). Those paths are the strongest remaining
opportunities. The 6.40 ms entity-scaling result also supports investigating
submission and buffering as entity count rises. Voxel-light propagation
and fog were the largest measured shader costs in the original minimal
mixed front view. Native rendering ran on macOS. Windows coverage came from
the transformed-shader source audit.
