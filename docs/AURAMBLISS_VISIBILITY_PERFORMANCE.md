# AuramBliss visibility benchmarks

The starting pack was `681368a`. The live Spark recording covered 54 seconds
on the client render thread. Oculus shadows appeared in 33.2% of sampled
time, voxel-light occupancy replay in 7.5%, terrain occupancy replay in
6.1%, and Vapor staging and upload in 0.12%. These paths overlap.

Use the [QA runner](../tools/aurambliss-qa/README.md#dense-base-benchmark)
for the fixtures. The macOS client ran on an Apple M4 Max at 1280 × 720.
The minimal renderer used Forge 47.4.10, Oculus 1.8.0, Embeddium 0.3.31,
Distant Horizons 3.3.3, AuramCore 1.0.45, and the shipped compatibility
module. The client verified a hidden, unfocused GLFW window.

## Dense base baseline

The probe counted all 512 crystal chests with loaded client display caches.
The base also contains glass, banners, allays, colored candles, and lit
campfires. The outdoor camera faces a three-tower landmark outside the
vanilla render distance. Frame intervals use three separate 90-frame
repeats per view. GPU pass queries use a separate timing window.

| View | Frame median, ms (spread) | Frame p95, ms | GPU world median, ms |
| --- | ---: | ---: | ---: |
| Front | 31.11 (30.61–32.11) | 36.86 | 4.11 |
| Oblique shadows | 28.26 (27.88–28.74) | 33.49 | 4.35 |
| Outdoors | 5.76 (4.78–6.86) | 8.81 | 3.02 |

JFR found the shadow path in 250 of 561 front-view samples and crystal
chest item rendering in 276. The GPU shadow median was 0.76 ms in that
view. Measure occupancy replay separately to distinguish its cost from
the original shadow draw and colored-light propagation.

## Terrain replay bounds

The first candidate checked each Embeddium region before replay, with
padding for compact vertices and the center-of-block offset. It rejected
zero submissions over the three recorded camera positions. The front
camera submitted 3 batches and 72 draws per frame in both modes. The
region-boundary cameras submitted 5 batches and 70 draws. Occupancy
texture checksums matched at all three cameras.

The front-view frame median was 25.39 ms with stock replay and 25.24 ms
with the region guard. The three terrain replay GPU medians were
0.092, 0.078, and 0.078 ms for stock and 0.110, 0.095, and 0.080 ms for the
candidate. The standalone guard did not earn a shipping change. The
section test adds shadow-casting terrain outside the voxel-light volume
to measure the benefit and bookkeeping cost at the finer granularity.

The section filter uses the exact Embeddium command ranges, with
conservative bounds for the compact vertex format, block-center offset
and camera fraction. It keeps the original order of surviving commands
and submits the normal shadow draw before applying the filter to its
occupancy replay. It uses the original replay if the section ranges do
not match the native batch. The standalone region check was removed.

In the minimal client, alternating the filter on and off rejected
46 of 184 draws per frame in front of the chests, 57 of 160 west of
the region edge and 50 of 153 east of it. All 18 occupancy readbacks
matched their counterparts. Replay GPU medians were 0.105 to 0.088 ms
at the front, 0.392 to 0.337 ms at the west edge and 0.393 to 0.355 ms
at the east edge. Front-view frame median and p95 improved from
37.06 / 43.67 to 35.06 / 41.40 ms. Region-edge frame intervals varied.

### Full Auram comparison

The full-pack test used the shipped companion for the original run
and the exact rebuilt companion for the candidate run. Each client
loaded the same world fixture and shader options and took three
90-frame repeats per view. The shader sources were identical.

| View | Original frame median / p95, ms | Candidate frame median / p95, ms | Original → candidate replay GPU median, ms |
| --- | ---: | ---: | ---: |
| 512-chest front | 13.58 / 18.08 | 15.66 / 19.32 | 0.109 → 0.084 |
| Vanilla to DH | 16.03 / 19.42 | 15.85 / 19.33 | 0.044 → 0.052 |
| Extended shadow terrain | 16.68 / 21.07 | 12.39 / 15.90 | 0.107 → 0.046 |
| Embeddium region edge | 7.05 / 10.83 | 4.94 / 7.38 | 0.243 → 0.114 |

The candidate culled 46 of 163 replay draws per frame with extended
terrain and 33 of 136 at the region edge. The occupancy checksums
matched in all six original/candidate readback pairs. The regular
front-view median varied from 12.85 to 17.44 ms with the candidate,
and the median GPU world time fell from 4.68 to 4.23 ms. The repeatable
win is on the replay path when shadow terrain extends outside the light
volume. Whole-frame results depend on the scene.

The DH depth probe found over 273,000 visible opaque LOD pixels in both
runs and matched all 921,600 active packed-depth pixels. The field probe
found the same 208 active RF cells and route checksum in each render.
It measured `(0.3, 0, 0)` wind on both CPU backends. The glass-view
Vapor readback contained 5,853 cells and matched in both runs. Full
captures cover open space, glass and solid shutters, the wall edge,
colored voxel lighting and shadows, and the water reflection.

Crystal chest rendering remains the largest sampled CPU path in the
full front view. JFR found `IronChestRenderer` in 103 of 179 stock
render-thread samples and 104 of 172 candidate samples.

The full macOS runs used a hidden, unfocused window with master volume
at zero, narrator off and accessibility onboarding disabled. The
Windows source audit linked 821 graphics programs and 24 compute
stages across 11 NVIDIA, AMD and Intel cases. The shipped AuramCore
Vapor and Wind compute programs also compiled separately.

The tested pack-local companion is
`auramphoton-compat-0.1.0-dh333.jar` with SHA-256
`cc8431aba77cc83ed95fdde1af05a6a99f105f590905c186a0f5fad97ebe95cb`.
The full-pack run used the existing AuramCore 1.0.45 release.

## Vapor and RF fixture

The field replay builds two Tinkers' smelteries and fills their real tanks
with molten iron through the fluid handler. The denser layout uses larger
smeltery interiors and 16 RF routes. The sparse layout separates its
smelteries and uses one route. The probe reports RF through AuramCore's
route API every server tick. It reads the actual Vapor texture before the
measured windows.

The first open-view validation formed both smelteries and filled each
tank with 500 mB. It found 3,551 Vapor cells across the two interpolation
snapshots and a live RF texture. The capture shows plume and streaks
over the test base.

### Vapor behind opaque blocks and glass

The three dense-fixture repeats per view kept the Vapor field at 3,551
cells and a current-density checksum of 3777738315 across all 27 runs.
Oculus retained the active LPV and DH textures across reloads. The stone
shutter hid the plumes. The glass capture shows haze around both
smelteries, which disappears when Vapor rendering is disabled.

| View and shader | Frame median, ms (spread) | Frame p95, ms | GPU composite / composite2 / deferred, ms |
| --- | ---: | ---: | ---: |
| Opaque, stock | 7.39 (4.36–7.89) | 17.41 | 0.132 / 0.376 / 0.629 |
| Opaque, Vapor disabled | 4.65 (4.40–7.21) | 6.50 | 0.000 / 0.464 / 0.612 |
| Glass, stock | 6.95 (5.62–7.14) | 10.28 | 0.671 / 0.262 / 0.617 |
| Glass, Vapor disabled | 7.70 (7.09–7.76) | 11.86 | 0.584 / 0.261 / 0.596 |
| Open, stock | 8.30 (7.38–9.55) | 19.59 | 0.130 / 0.219 / 0.605 |
| Open, Vapor disabled | 7.20 (7.08–7.34) | 12.66 | 0.129 / 0.211 / 0.600 |

The apparent opaque wall frame-time difference did not recur in the
affected draws. Composite2 got slower on its median and the GPU frame
range overlapped between variants. Removing Vapor only from the deferred
lookup changed its median by about 0.01–0.03 ms, within the spread of
stock runs. Keep the lookup's Vapor contribution to reflections and
lighting. The repeatable 0.087 ms cost in the glass transition draw
depends on visible Vapor and justifies checking empty-space skips.

### Empty-space skips

The trial marked empty 4 × 4 × 4 bricks in the existing Vapor texture's
alpha channel. A one-cell border and both interpolation snapshots
contributed to each marker. The shader reused each marker while the
march stayed inside that brick and kept the original sample positions.
The GL readback checked all represented neighborhoods against both
quantized density channels. It found 29 known-empty bricks in the sparse
layout and 13 in the dense layout. The second trial left the texture
format alone and rejected empty interpolated samples before fetching
the solid-cell mask.

| View and shader | Frame median / p95, ms | Glass draw median, ms |
| --- | ---: | ---: |
| Sparse glass, stock | 7.30 / 12.17 | 0.626 |
| Sparse glass, brick mask | 8.44 / 14.96 | 0.638 |
| Sparse glass, density first | 6.59 / 11.63 | 0.623 |
| Dense glass, stock | 7.14 / 12.47 | 0.678 |
| Dense glass, brick mask | 6.83 / 10.53 | 0.695 |
| Dense glass, density first | 6.52 / 11.99 | 0.744 |

The brick test made the targeted draw slower at both densities, even
with the mask already available in the same sampler. The density-first
ordering also raised its cost in the dense test. Both candidates were
discarded. The brick producer stayed in the disposable CPU test probe,
so the experiment required no AuramCore release or shader sampler.

### CPU Vapor upload

The probe timed staging separately from the OpenGL upload call over six
windows per density. At 20 updates per second, the sparse layout
uploaded 18,848 bytes per update. The dense layout uploaded 37,440
bytes. Its median window averaged 19.4 µs packing and 25.9 µs uploading
per update, including driver calls. One dense window averaged 209 µs
in the upload call, but packing still averaged 16.7 µs in that window.

Median staging and upload together accounted for 0.066% of elapsed
time with sparse Vapor and 0.092% with dense Vapor. This agrees with
the low staging cost in the live Spark capture. Moving staging to
another thread would add a buffer handoff to save roughly 20 µs per
dense update. The experiment did not warrant a change to AuramCore.

### RF bloom and sharp streaks

The dense replay produced 208 RF voxels with traffic. The bloom-only
and streak-only toggles preserved the RF texture, including its route
checksum. On the M4 Max, GPU queries often attributed work to the draw
immediately after the one that traces RF. Summing the adjacent draws
per frame made the independent toggles visible.

| Dense open test | Bloom draws, ms | Streak draws, ms | GPU world, ms |
| --- | ---: | ---: | ---: |
| Stock | 0.366 | 0.349 | 4.351 |
| Bloom trace disabled | 0.039 | 0.346 | 4.158 |
| Sharp trace disabled | 0.359 | 0.003 | 3.764 |
| Field bounds checked before scene depth | 0.348 | 0.358 | 4.502 |

Both exact candidates kept vanilla and DH depth clipping. Checking
the RF volume before fetching those depths raised whole-world GPU time.
The single-route path reused the packed rates for cells with at most
one inlet and one outlet. An exhaustive check found identical pulse
inputs across all 4,096 face masks. The sparse fixture's two RF draw
groups fell from 0.143 to 0.118 ms. Its frame median rose from 6.11 to
6.93 ms and its p95 rose from 8.78 to 12.13 ms. The dense
fixture's RF draw groups were effectively flat at 0.665 and 0.667 ms.
Both candidates were discarded.

The bloom and sharp passes trace rays through different subpixel
positions and sample their own scene depth. Sharing a finished
pixel trace would affect filament sharpness or occlusion at edges.
