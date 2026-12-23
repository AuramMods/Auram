# Auram graphics submission experiments, December 20–23, 2026

Keep the standard Flow transport, the player's pacing settings and the portable GL backend. The tests found bugs in resource ownership and first use. They did not establish a 2x or 4x speedup or stable 60 FPS.

## Shipped changes and rollback

Each runtime change has a separate pack commit. The version tag points to the release build in the corresponding AuramMods repository. The build, downloaded release asset and pack blob matched for each release. No pack release or launcher change.

| Runtime | Source fix | Tag and build | Auram commit | Runtime SHA-256 |
|---|---|---|---|---|
| Neo-Voxy | `voxy` `11761e42` | `v0.4.87-beta.1` `d1f24d32` | `ef13e072` | `6d0c1e6569d427c7fb65be46ad2beedb9ddd93e59e3959fd6de2c114ef1264f7` |
| AuramRender | `1b6e9d9` | `v1.0.5` `6b33b90` | `fc635033` | `28cec499f4cdd457063f4e8860a2e3a3d98692c3e724f1abefff0dedd0aac25e` |
| AuramFlow | `a258c18` | `v1.0.12` `c41944d` | `147eb658` | `646e169a8ab8c594e621549c38fc37d83be5a2d5d566f21a1905a38fccce5426` |

To isolate a regression, revert just the corresponding jar replacement in a disposable copy of the tested revision. Keep one jar per mod. Do not reset the whole instance, replace a newer release or change the player's options. Confirm the old hash and loaded classes before repeating the same route.

| Previous runtime | SHA-256 | Risk of rollback |
|---|---|---|
| Flow 1.0.11 | `216ba5359d1a0c2020a69396b1c199276ca13f93080b85ce302244fa488904ee` | First-use hangs on shared contexts |
| Render 1.0.4 | `98d9e760238a712e4ff861db9e5bc7270b9c5e32c2b0bdbb3811b4b2528d0633` | Missing rotating instances on GLA and duplicate deletion on reload |
| Neo-Voxy 0.4.86-beta.1 | `f23c58d7c3e71efb0db71aeda26544a90f786c6d21bd0b6e64d1bcb4add00936` | Reuse of live upload ranges |

## What the numbers mean

These are Mac diagnostics, **not visible gameplay benchmarks**. The only display was an occupied or sleeping 1920x1080 panel. The background-window experiment stayed unfocused and yielded no drawable callbacks. No hardware scanout, compositor coverage or input-to-photon result is available. Do not compare an occluded or constrained window against a foreground game. No NVIDIA, AMD or Intel host was available.

The fixture cloned a stopped world and the full pack into separate directories, one client at a time. The first control was `ce6d15b3`, Neo-Voxy 0.4.86-beta.1, Flow 1.0.11, Render 1.0.4, Core 1.0.443, Atmos 1.0.0 and GLA 1.0.1. Apple M4 Max, 40 GPU cores, 128 GB, macOS 27.2.1, GLA GL 4.6 over Metal, Java 17.0.15, 26 GiB heap. No global cache deletion. Initial launch and driver cache histories varied. Other Java workloads and runnable delays affected early screens. Do not pool their frames or rank jars on those screens.

With a 3024x1762 drawable, verify the linked final program, 85% internal scale and TAA, motion target 2, pre-grade 7, the five Flow exports and one final grade. Check near 3, simulation 2, Voxy 64 **sections**, Bliss effective shadow distance 64 **blocks** after the Voxy directive hook, caster range 768, shadow viewport 1024² and LPV 256³. Keep RF, Vapor, weather, moving plants, portals and motion blur. Spectator at `-244 114 142 20 32`, fixed noon and dry weather, 60 seconds of warmup. Throughput diagnostics alone used cap 260, VSync off, Dynamic FPS disabled and distant and idle generation off. Null audio. The sleeping-display fixture disabled the Forge early window after a monitor failure. These changes apply only to clones.

Count one fresh outer source for a balanced render, one outer return and final draw, not one per nested view or loop start. The initial probes lacked an independent outer-return timestamp. Divide validated renders by elapsed time through the final GL drain, including any presenter catch-up. Per-frame intervals use successive loop starts with both boundaries charged, not individual GPU durations. Separate fence runs observe completion no earlier than the signal. A missed budget means an interval over 16.67 ms. Non-CPU time includes runnable, blocked and unsampled time.

Join each publication to successful swap returns by source ID, view epoch, render start and timestamp order. Count a nonrepeat reference once, even if first exposed by a generated sample. Report carry-in, never referenced, repeat-only and failed separately. A worker revision or a swap is not proof the user saw a new source. For example `current01`'s generated camera step had 32 source references but 18 were repeat-only. Its two assisted windows produced 890 and 917 swaps for just 150 sources each. Input means time from the camera sample to the first matched return. Queue age starts at submission. Neither measures physical latency. Keep readbacks, timer queries, tracing, debug overlays, forced failures and diagnostic fences out of throughput windows.

## Where the time went

### 1. Where the next command stopped

`direct01` drained 180 steady renders at 10.928/s. Mean interval 91.508 ms, p50/95/99 76.293/157.357/336.808 ms, render CPU 42.745 ms, swap 15.766 ms, 19.92 world ticks/s. The first trace disturbed this run. In a separate 178-frame diagnostic, `screen03`, 4,415 Metal command buffers matched GPU intervals. Median swap 15.31 ms included 12.98 ms of GPU work. Median 16.87 ms world head overlapped only 0.129 ms. The longest idle gap was 166.14 ms with 122.9 ms parked in SoundEngine. Another 106.62 ms gap had 102.52 ms runnable. The next work was not encoded. No recurring app compiler events. The CPU owner has the worker evidence.

The render thread averaged 33.45 ms running, 38.33 ms runnable, 15.61 ms waiting and 3.47 ms unobserved per frame. Across 1,424 GPU gaps the JFR intersections totaled 20.62 ms of safepoint starts, 64.66 ms of VM operations and 250.86 ms of parks. No recorded GC or GC pause intersected these gaps. These totals overlap, including across threads. They are not additional frame costs.

No fully encoded successor waited for commit at that head. Across 72 such swap gaps, the sum of the lesser of successor service and precommit idle was 0.035 ms/frame. In `visible01`, one pre-swap flush cost 13.043 and 13.396 ms inside 15.251 and 16.737 ms swaps. Stationary lean, observed, flush, flush, observed, lean produced 11.116, 11.086, 11.312, 9.595, 8.024, 10.212 renders/s. Other JVMs used roughly ten cores. This moved waits and did not establish a stable observer cost or win. Keep normal submission. Reopen if a visible trace shows completed encoders stranded before commit for several milliseconds.

The CPU owner's `clean-01` gave an independent check. All 190 gaps of at least 3 ms across 135 sources matched by command buffer and GPU start. Encoding had started for 141 and not begun for 49. None had finished. For sources 7455 and 7460 the last encoder ended 23.541 and 16.209 ms after the preceding GPU tail. GPU service spanned only 0.329 and 0.0035 ms. Moving the commit cannot recover time before the command is ready.

### 2. Translator polls and copies

Modrinth project `I8Eiesvj`, Forge 1.20.1. Each downloaded jar matched the recorded release SHA-512. Each loaded library matched the native entry in that jar. None of the alternate GLA jars ships with this change.

| Version | Modrinth ID | Jar SHA-256 | Loaded `libgla` SHA-256 |
|---|---|---|---|
| 1.0.1 | `NbMH9A4j` | `b8a798b7aa7941c160ccb69e8fdbb246f1affe78029dbf89defc4738be86ced6` | `b8f0e31a0761b0a8fddb654dd09fc2664269d67d07a22e9774d0234301b87038` |
| 1.2.0 | `3y0lo8dU` | `aa93f8d9612d243305a8e4a1ad38c112528c795f893468b089bce3f7267b1063` | `f2d96fc326b65f9afbb7cf0a6ceb230601b57bdd7cf2d5a1dc37c61d2aba9970` |
| 1.3.0 | `tCtad8jZ` | `3a162d206473b971f2b62a7d7e843bb365c9262918f1e24d2d593a8ec536743c` | `1afd9ae69a42684ffa29067810c6d1d132788136dac6b6815b2411796a641f8f` |

Use the [portable runner](README.md) with `--suite fence streams transfer uniforms indexed dispatch shared --repeat 3` and the versions below. The original split runs `portable01` and `portable02` validated 90 JVMs and 63,882 rows. Each triplet below gives separate launch statistics. Check the loaded library against the jar, not the mod list.

| GLA | Largest median old-fence poll after copies, µs | 512 pieces each way, ms | 32 pieces each way, ms |
|---|---|---|---|
| 1.0.1 | 19.125 / 11.042 / 12.042 | 25.128 / 26.180 / 28.943 | 1.906 / 2.147 / 2.106 |
| 1.2.0 | 10.000 / 23.125 / 17.833 | 1.624 / 1.341 / 1.385 | 0.706 / 0.601 / 0.610 |
| 1.3.0 | 20.417 / 13.083 / 11.833 | 1.926 / 1.533 / 1.514 | 0.924 / 0.685 / 0.652 |

The transfer cells include 8 MiB in each direction, unrelated compute, a completed older fence checked last, and retirement. Two-piece totals overlap. On stock, merging 128 adjacent 64 KiB uploads cut 2.740/7.183/4.497 ms to 0.262/0.730/0.431 ms. Real streaming did not have those adjacent pairs. Keep the polling API and never recycle pending mappings. Reopen for repeatable millisecond polls on actual read mappings or sustained fragmented uploads in a matched game trace.

The Voxy handoff audit found 1,834,323 packed words out of 3,849,860 differing between attachment and texture reads. The latter matched an earlier water draw. `--suite depth --repeat 3` reproduced this without the game in all 36 processes on the three GLAs. After copies 2 through 6, packed DSA reads returned the previous draw on every pixel, even with a barrier and finish. Bound float reads were also wrong. Attachment reads and shader depth and stencil fetches were correct throughout. A subsequent draw restored agreement. Do not add a wait, skip a copy or change water rendering on this evidence. For D24S8 use attachment and sampler witnesses until the replay passes. This result does not cover the separate RGBA32F color probe.

#### First use on shared contexts

The 1.3.0 client stopped between `VaporCompute.advanceVapor` and `Refinement.search`. A separate 1.0.1 client stopped between Living Horizon's `GlBake.resume` and `Finish.grade`. The latter paired a framebuffer bind with a pipeline label lookup. Repeated binds alone did not reproduce it. Neither faster buffer copies nor moving `glLinkProgram` ahead of the handoff prevents a first draw from creating a pipeline.

Two more 1.0.1 controls on `9f05185e` stopped just after enabling generation. In `latest06` and `latest08` the render thread was inside Voxy's translucent counted indirect draw, waiting in `GLDTextureRec::load`. The presenter was in `Warp.draw` and `Refinement.solve`, respectively, waiting during `buildPipelineState`. Both paths ended at mutex waits in all 113 and 123 respective native samples. Two JVM dumps six seconds apart showed the same stacks and unchanged CPU times. Both clients timed out and were stopped. These are failed launches. They contribute no timing scores. The stacks identify the blocking calls without establishing which thread owned either lock.

In the storage replacement reproduction, both Java threads stopped inside GL. Native stacks showed mutex waits during buffer load and pipeline construction. The first 19 cold tests covered particle draws across three GLA versions and all seven refinement programs on 1.0.1. All 19 cold tests stalled and all 19 pre-drawn controls passed. Both Warp targets, hands, both debris targets, the linked pack grade and the final window program reproduced the same issue. Preparing a window program only on an RGBA8 offscreen target still hung. Use `--suite volume flow` and examine the stacks as well as the exit codes. These are deliberate races, not estimates of how often a client hangs.

Prepare the exact GLA pipelines on the window context while the render thread still owns it. Use an empty scissor, temporary matching attachments and the actual default framebuffer. Skip real-only startup. Revisit the grade and window program after a new successful link even when the shader text has not changed. Do not advance the shutter, swap a synthetic frame or add a per-frame wait. The isolated implementation took 94 to 100 ms for motion including links and 26 to 27 ms separately for the post program including its link. An already linked direct post took 6.36 ms and a re-link of identical text 3.87 ms. This trades first-use cost for eliminating a reproduced hang, not a steady-state FPS gain.

The release builds passed 79 Flow tests and 52 Render tests. The shipped Flow jar differed from the final test build only in the manifest. `motion01` compared the same 1,062 poses against 1.0.11. The pixels and all 13 PNG strips matched. A double edge at a portal boundary also appeared in the control. The fixture does not establish visual parity in live portal travel.

In `released01` the client loaded all seven changed Flow classes and both Render mixins from the expected jars. It linked 25 Flywheel programs. All 1,944 outer renders had distinct nonrepeat returns, with no reported drops, failed swaps or GL errors in the windows. Five successful post links had five preparations on the render thread with the window current. First use cost 39.606 ms. Later preparations took 0.510 to 1.709 ms. The viewport returned to 3024x1762 and the probe found no live scratch target. The client recovered from two forced post failures. Both shader reloads completed, the factory turned eight shafts before and after reload, and the carriage moved and reversed. The test included a pause, resize, live generation changes, disconnect and shutdown. It did not cover fullscreen or a real focus transition.

All four F2 screenshots matched the pre-swap RGB bytes at full size, including during motion and while paused. In the separate `flow` race using the same published 1.0.12 jar on GLA 1.0.1, all three runs that deliberately skipped preparation hung. All three prepared runs passed the motion, type, depth and compute checks. Preparation of the refinement programs alone took 11.486, 11.668 and 11.177 ms. This removes one reproducible cause of a hang. It does not prove that all driver hangs are gone.

### 3. Keep the direct path

`rail01` confirmed full bypass, one current context, zero Flow macros and 22.266 steady renders/s. Its shaders differ. Direct with generation off still has two contexts. In 356 instrumented frames four server waits cost 0.015 ms and four context changes 0.034 ms on average. They are not four CPU stalls.

`screen03` tested a producer-local finish with copies, then synchronously borrowed the current target 7 and motion side of 2 before Iris copy-back. The worker consumed only a finished immutable image with retirement fences. Each window below covered 120 renders in the same JVM, in chronological order.

| Arm | Still / turn renders per second | Still p95 ms | Mean input proxy ms |
|---|---|---|---|
| Producer finish | 12.051 / 10.762 | 117 | 79.2 |
| Borrow | 12.297 / 10.121 | 131 | 78.0 |
| Bounded real worker | 10.653 / 14.720 | 238 | 116.0 |
| Bounded offscreen | 17.376 / 16.341 | 80 | no swap |
| Closing direct | 15.576 / 14.257 | 90 | 61.3 |

The first direct still ran at 6.182/s and the second at 14.394/s. Large drift rules out an isolated speedup claim. All displayed arms joined 120/120 nonrepeat returns in these windows. Six frozen outputs per direct path matched replay, independent copies and captured post. Default framebuffer RGB matched but alpha already differed in the control. The one-context `single01` retained all exports, passed reload and RGB checks, but had 1,316,925 differing alpha samples. Its two stills were 11.311 and 13.861/s. Keep the original final pass, native fallback, exposure, depth cleanup, HUD and screenshot paths. Reopen with exact output, safe live transitions and a repeatable end-to-end benefit.

### 4. Keep the queue and assisted output policy

The real worker worsened still tails and age. In a separate 1920x986 constrained crossover, render-ahead 3/2/1/0/0/1/2/3 yielded measured fence depths 2/2/2/1/1/2/2/2. Mean input proxies 20.331/19.519/19.174/18.460/19.101/18.629/18.649/20.172 ms. Terrain debt varied. Leave the setting alone.

`bounds02` matched 880 worker swaps and 363 fully covered source windows to Metal. Mean interval 19.431 ms. GPU service union 9.318 ms, main 6.910 ms, presenter 3.243 ms, overlap 0.889 ms. No app GPU work for 10.113 ms. Render wait overlapped presenter service by 0.420 ms and presenter swap by 0.428 ms. Fully encoded delayed successors offered 0.001 ms/frame. Three swaps took at least 15 ms. Shared blocking remains possible but is not proven to dominate. Never add overlapping spans.

`endpoint01` tested exact source, history, time, exposure, program and target keys. Reusing an unwarped finish target without shutter differed in 13 of 24 pixel checks. Reject. A retained positive-shutter grade matched 16/16 RGBA checks across reload. Assisted turn changed from 8.814 to 8.154 renders/s, p95 from 224.095 to 258.897 ms and input proxy from 133.275 to 144.701 ms. The run later failed a weather-text assertion and did not complete shutdown. Keep cadence and all output work. Reopen for a visible recurring presenter bottleneck with better source coverage, age and tails at equal assisted quality.

### 5. Defer alternate Mac output until a visible bottleneck is measured

Inspected Slipstream 0.3.0 for Forge 1.20.1, version `fi8hLLSZ`, upstream `71c1c182`. Flow's swap redirect is still installed in bypass. Do not stack them. A three-slot IOSurface pool can return without a surface. Callback lifetime, resize, private QuartzCore entry points and alpha changes need actual display feedback. No trace justified a bridge. To reopen, first show material serialized visible present, then run mutually exclusive bypass controls with and without Slipstream. Check displayed IDs, starvation, color, fullscreen, HDR, refresh changes and input latency. Retain standard GLFW recovery.

### 6. Ownership and physical work

Neo-Voxy `11761e42` fixed an actual lifetime error. Two 16-byte ranges followed by 32 bytes in a 64-byte arena, retiring only the first frame, produced offsets 0,16,0 on .86 and 0,16,32 on .87. The last allocation overlapped live data on .86. Under pressure the old allocator could also recycle a queued source before any copy. The packaged-jar reproducer used controlled fences, not timing. The Forge build passed 151 tests, one opt-in benchmark skipped. Both changed class hashes matched in the game.

| Resource and version | Producer, consumer and retirement rule |
|---|---|
| Raw or copied Voxy upload range | Flush mapped writes even for raw-only commits. Consumers bind ranges or copy in order with existing barriers. Fence the submitting frame, not a previous frame. Under pressure reclaim only submitted work. Reopen sizing on actual exhaustion. |
| Scene color and motion | Iris flips, current view and reload epoch define the revision. Flow snapshot, fallback, shutter, GUI and F2 still consume these. Do not lend targets to a worker. |
| Voxy depths | Observed opaque Hi-Z, FarDepth before/merge/after and final. Merge reads translucent depth. Reflective `intoVoxy` can write both depths even though it did not execute in these captures. Keep separate storage per view through all portal and shader consumers. |
| Delayed particle depth | Two matching copies in 108/108 outer frames with four intervening binds. Lodestone flushes both layers and allows other uniform readers. A separate portal copy is distinct. The second copy cost 0.077 to 0.184 ms median. No proof of an empty consumer. |
| Veil and portal targets | A real draw uses the Veil intermediate. Treat nested masks, history, resolves, shadow depth and readback as dependencies. No speculative invalidation or barrier removal. |
| Flywheel instancing | Use the explicit vertex locations for the two GLA instancing pipelines. The Oculus shader owns its program for that pipeline epoch. Invalidate the borrowed Flywheel handle on release without deleting the owner's name. |

The original factory turned eight shafts and made 192 products, but both rotating programs failed to link. The debug stream counted 3,961 invalid operations even though the final drain read zero. Never rank that faster or slower against a working scene. An isolated layout fix showed two duplicate program deletions on reload. Render `1b6e9d9` fixed both. In `render01`, all 25 main and shadow programs linked. All 16 rotating draws changed depth and 84 of 97 sampled draws across the factory and carriage did. Both reloads together closed 17 live programs and invalidated 17 wrappers, seven before the owner closed and ten after. Eight programs in the final pipeline were not tracked past context destruction. The train moved, reversed and remained visible after reload. No invalid operations. Slot 11 was unbound with vessel clipping off, so split-vessel rendering remains unverified. Startup still had one vanilla proxy-texture error and 19 Psychedelicraft uniform lookups through Veil. These precede the measured scenes.

`visible01` traced 5,172 call sites, 327 transformed classes, no transform failures. Main streams complete, one presenter record missing, no bake-thread records. No emergency finish or pixel readback observed in these windows. Streaming median 21 Voxy uploads/frame, 38,976 bytes and zero adjacent pairs. Portal median 25.5 copies/frame included small adjacent records. Pass and wasted-load flags produced no usable records. Lack of records does not prove zero traffic.

Intrusive tracing suggested expensive Vapor polls. A narrow stock vs no-flush crossover in `hot01` instead found primary flight means 0.008 to 0.013 ms and p95 at most 0.060 ms. No failed waits. Reject the change. A three-page persistent ring for 1,072-byte view uniforms verified 152 byte comparisons and 512 bound ranges. Moving setup fell from 0.280/0.163 to 0.026/0.033 ms. Flight stock/page/page/stock was 17.537/19.538/18.590/19.946 renders/s. Reject added range ownership across recursive views for this ceiling. Reopen if sustained per-view counts, real copies or transfer time grow materially.

#### Field probe safety

Auram `19a8e27a` repairs the QA tool, not the renderer. Rebuild it before a `field-readback`. A native crash in the Voxy integration run exposed an undersized destination. The old tool allocated 1,048,576 bytes for a 70,304,000-byte Vapor texture. `field01` measured the bound storage in the deployed pack on GLA 1.0.1. Two smelteries and 16 RF routes produced 45,573, 45,750 and 46,264 active Vapor cells on successive reads including a shader reload. Each read transferred 70,304,000 Vapor bytes and 4,259,840 RF bytes without a GL error. All three RF results had 208 occupied cells and identical checksums excluding the clock slice. The earlier timing routes did not request this readback. Never run the undersized version as a control.

### 7. Keep GL dispatch and defer a separate backend

With 512 individual indirect draws, the indexed packet took 22.804/18.587/27.181 ms through LWJGL and 23.000/18.569/27.084 ms through a native loop. Same-buffer multi-draw took 0.848/0.849/1.089 ms, counted 1.209/1.174/1.949 ms. Material revisions, depth, stencil, compute, counters and final pixels matter. The actual foliage runs had 16 adjacent draws of 22 and 0.4 to 1.6 ms median total under instrumentation. They are not 512 interchangeable draws. Keep existing indirect submission. Reopen batching only for long compatible runs with identical bindings, hazards, order and draw-index semantics.

No measured 5 to 10 critical milliseconds of unavoidable optimized GL translation, tile or presentation loss justified a native scene port. If that changes, compare a complete equivalent indexed view with real consumers and visible presentation. Require about 25% end-to-end improvement without quality or latency loss before considering migration. Do not build a GL round trip.

## Combined validation

### What changed between launches

| Arm | Pack and substitutions | What the comparison tests |
|---|---|---|
| `original` | `ce6d15b3`, identical `minecraft/` tree to `579c85d4` | Reference before these changes |
| `current` | `ce6d15b3` with just Neo-Voxy .87 | Upload lifetime versus `original` |
| `translator` | `current` with GLA 1.2.0 only | GPU copy alternative, not a deployment |
| `latest` | `9f05185e` | Contemporary baseline before Render and Flow |
| `preflow` | `1a95321f` | Just Render 1.0.5 versus `latest` |
| `deployed` | `147eb658` | Just Flow 1.0.12 versus `preflow`, both fixes versus `latest` |

`original` to `deployed` is a whole-pack comparison, not a causal estimate. The 269 changed `minecraft/` files through `9f05185e` include Neo-Voxy, seven other mod upgrades including Atmos, shader visibility changes in `fd9f88bd`, configuration and quests. Compare the Git trees as well as the launch manifests. The latter cover jars, selected settings and world and route inputs, not every shader file. All names denote pinned revisions, not whatever is on `main` today.

Each launch used a fresh JVM and private pack and world clone. The driver kept its normal shared cache history. The route used the same cameras for each arm.

1. Direct `steady`, `turn`, `retire` with fences, `steady2`, `baselineStep` and `baselinePixels`.
2. Generation on for `genstill`, `genturn`, `genStep` and `genPixels`. Back to direct for `restored`.
3. First flight `flyOut`, cached `flyHot`, new terrain `stream`, `rain`, `portal`, `crossing`, recursive `mirrors`, `atum`, `back` and `create`.

Ordinary windows requested 150 renders except `crossing`, which requested 48. Exclude `retire`, the 32-frame camera steps and the six-frame pixel checks from timing comparisons. The separate player-setting route left generation on through `steady`, `turn`, `retire`, `steady2`, `playerStill` and `playerTurn`, with 64 renders each. It kept the configured VSync, cap, background generation, Dynamic FPS and 35 ms policy. `QA_OPTIONS` records the Minecraft cap. The Dynamic FPS target in `QA_OUTPUT` measures a different setting.

### How to read the comparisons

Compare a scene only when both launches had the same pose, route, settings and observer, the expected runtime and linked program, and a successful nonrepeat return for every completed source. Assisted comparisons also require worker revisions, a nonzero generated phase and the same observed Flow target. The target changed between 120 and 240 with the display environment. A sample of another JVM using at least one core on average over that window excludes the pair. Host observations were five seconds apart. A short window can have no sample. Other processes, driver cache state, load and wake history still vary.

Exclude a whole launch for confirmed missing terrain, and `original04` for extreme host contention and divergent visibility in Atum. Exclude the broken factory controls. Three player or integration trials overflowed a private observer at 2,176 swaps. Retain their failures, discard the incomplete comparisons and repeat with a growable event log tested through 10,000 ordered events. No scored pair mixed observers. Stalled controls and the two unpaired player launches remain outside the timing tables.

For each eligible pair divide the trial's drained rate by its control's. A whole direct route requires the 13 ordinary direct windows left after excluding the factory. A whole player route requires all five ordinary assisted windows. Report no ranking below three eligible pairs. The private scorecard and accompanying CSVs list each launch, pair, exclusion, tail and return count. Descriptive statistics include poor results and windows that missed pairing criteria.

### Complete paired routes

Each column lists successive eligible pairs in block order. Within each pair the rate is the total number of validated outer renders divided by the total drained duration of the selected windows. `oldplayer` and `player` use the same builds as `preflow` and `deployed`, respectively, with player settings restored.

| Trial / control | Control renders/s | Trial renders/s | Individual ratios |
|---|---|---|---|
| current / original | 18.389 / 16.551 / 19.206 | 22.010 / 14.577 / 16.958 | 1.197 / 0.881 / 0.883 |
| translator / current | 22.010 / 14.577 / 16.958 / 20.595 | 20.242 / 11.353 / 15.107 / 19.449 | 0.920 / 0.779 / 0.891 / 0.944 |
| preflow / latest | 17.945 / 18.089 / 14.944 | 18.727 / 17.729 / 19.730 | 1.044 / 0.980 / 1.320 |
| deployed / preflow | 20.167 / 18.727 / 20.723 / 17.729 / 19.730 | 19.143 / 20.253 / 18.675 / 18.622 / 21.840 | 0.949 / 1.081 / 0.901 / 1.050 / 1.107 |
| deployed / latest | 17.945 / 18.089 / 14.944 | 20.253 / 18.622 / 21.840 | 1.129 / 1.029 / 1.461 |
| deployed / original | 18.389 / 16.551 / 13.813 / 17.821 | 19.143 / 20.253 / 18.622 / 12.248 | 1.041 / 1.224 / 1.348 / 0.687 |
| player / oldplayer | 22.375 / 23.259 / 22.406 | 23.149 / 13.864 / 23.682 | 1.035 / 0.596 / 1.057 |

The combined fixes measured 1.029–1.461× against the contemporary baseline, median 1.129×. The comparison with the original varied from 0.687 to 1.348×. The individual changes also moved in both directions. Keep the fixes for their verified failure modes. Faster fragmented transfers on GLA 1.2.0 did not translate into a faster route in any of four pairs. Retain 1.0.1. Reconsider a translator update when both shared-context stability and matched game results support it.

Player block 07 deserves particular attention. The steady rate fell from 23.724 to 11.063/s and the input proxy p95 rose from 83.208 to 286.122 ms. Other CPU use averaged 657% in the control and 1,010% in the trial. Keep the pair. Host load and the other two pairs make a causal attribution uncertain. Do not use the 1.035× median to dismiss this tail.

### Descriptive timing by scene

The first eleven rows cover all seven deployed throughput launches. The last two cover all nine paired launches of the new player build, including the bad vista and the two windows with drops. Rates use total completed renders over total elapsed time. Times are means of launch statistics, including the individual p50, p95 and p99. CPU is render-thread time. Other time includes waits and runnable delays. Input ends at a nonrepeat return. Queue age ends at swap entry. Values are in milliseconds.

| Scene | Renders/s | p50 / p95 / p99 | CPU / other | Input / queue p95 |
|---|---:|---|---|---|
| Warm steady | 22.12 | 42.6 / 64.5 / 85.0 | 24.8 / 20.4 | 61.7 / 0.0 |
| Turn | 17.58 | 50.1 / 95.0 / 150.7 | 27.5 / 29.4 | 93.1 / 0.0 |
| First flight | 10.40 | 68.0 / 295.5 / 533.1 | 40.4 / 55.7 | 289.4 / 0.0 |
| Cached flight | 17.30 | 53.9 / 82.0 / 113.7 | 31.0 / 26.9 | 77.5 / 0.0 |
| Streaming | 14.99 | 61.9 / 97.5 / 146.2 | 38.9 / 27.8 | 96.7 / 0.0 |
| Rain | 13.87 | 64.2 / 111.7 / 157.9 | 24.1 / 48.0 | 110.4 / 0.0 |
| Portal | 20.35 | 47.6 / 66.3 / 85.7 | 25.5 / 23.6 | 64.5 / 0.0 |
| Recursive mirrors | 14.04 | 66.9 / 110.5 / 156.3 | 43.4 / 27.8 | 108.1 / 0.0 |
| Atum | 40.54 | 24.4 / 27.4 / 30.6 | 12.0 / 12.7 | 27.1 / 0.0 |
| Create | 18.76 | 51.5 / 65.7 / 87.5 | 24.2 / 29.1 | 65.1 / 0.0 |
| Assisted steady | 12.63 | 50.1 / 180.5 / 283.2 | 24.2 / 54.9 | 221.4 / 49.4 |
| Player still | 23.85 | 39.8 / 60.3 / 89.0 | 22.3 / 19.6 | 94.9 / 40.4 |
| Player turn | 20.15 | 46.3 / 70.7 / 110.0 | 28.4 / 21.2 | 102.4 / 42.1 |

### Source coverage and peaks

Across seven `deployed` launches, 16,086 ordinary outer renders had 16,086 distinct nonrepeat swap returns. There were 29,951 swaps including 13,370 repeats and 137 carry-in events. Those categories can overlap. A generated return first referenced 525 sources. Of 883 generated swaps joined to the window, 629 had nonzero phase. All assisted still and turn windows had nonzero-phase samples. No drops, failed swaps or unexplained returns. The peak from publication to first return was two. Of 15,862 eligible comparisons, no N+2 view started before the first return for N. In the separate retirement windows all 1,050 fences signalled, with peak depth two and mean observation delay by launch of 35.63–50.65 ms.

Of the 16,086 intervals, 16,083 exceeded 16.67 ms and 2,400 exceeded 66.67 ms. The worst first flight (`deployed06`) fell to 3.173/s with p95 1,551.347 ms and a 3,001.913 ms maximum. Render CPU averaged 66.609 of 315.128 ms and other host CPU use averaged 1,342%. The worst assisted still (`deployed03`) ran at 3.489/s with p95 955.783 ms and 13.36 world ticks/s. Keep both. Neither trace proves a specific graphics change caused or could recover the missing time.

World tick estimates spanned 13.36–21.67/s and client estimates 12.65–20.48/s. Short-window boundaries can exceed 20. End-of-window heap was 11,597–22,114 MiB, sampled RSS about 23–34 GiB. Mesh counts reached 1,433 on exit from a window and later fell. Final drains took 0.02–55.61 ms. The measurements do not establish sustained 20 TPS, bounded memory over long sessions or leak-free shutdown.

### Player policy, latency and images

Across the nine complete player blocks, 1.0.12 had 2,878 distinct nonrepeat returns for 2,880 ordinary sources, with two drops. The corresponding 1.0.11 controls had 2,880 of 2,880. Generation first referenced 2,233 sources on 1.0.12 and 2,271 on 1.0.11. Both had peak two and no observed N+2 before first swap entry. N+2 began before first return four times on 1.0.12 (up to 30.179 ms) and five on 1.0.11 (up to 7.230 ms). This is not a strict return bound. All 5,760 intervals exceeded 16.67 ms. The p95 input proxies spanned 79–286 ms on 1.0.12 and 78–287 ms on 1.0.11. A 35 ms policy does not cap total time from input to return. The data do not establish unchanged pacing or latency.

In the separate camera steps, the changed pose reached a nonrepeat return in 29.7–39.1 ms direct and 70.3–118.6 ms assisted. Of 224 sources in each mode, 44 assisted sources had repeat-only references and none did in direct. All 42 direct frozen replays agreed on RGB through independent copies, the captured post, attached texture, mirror and default window. Window alpha differed on stock too. Blocking readback changed worker behavior. Only 41 of 42 assisted pixel-probe sources matched returns, all marked real. Maximum RGB differences were two levels without a camera step and 161–178 at the step, versus 163–168 for the step on `preflow`. These checks cannot establish synthetic frame parity.

### Integration with the newer pack

Auram `459cec18` adds only Atlas 1.0.3 and Neo-Voxy .88 to the game files at `147eb658`. Voxy `8532d41f` contains the upload fix and a separate GLA shadow specialization. The installed and pack .88 jar matched the published SHA-256 `f8876da8dfde2ef4038678738caf633e9986db7b1d88163097ef9f3877e5771d`. This follow-up used production settings throughout the full route. Keep it separate from the paired estimates.

The unmodified Forge early window failed to find a primary monitor. Four complete hidden launches with the early window disabled yielded 3,520 outer renders including the retirement windows. Of these, 3,515 had nonrepeat returns. Two dropped and three had repeat-only references while streaming. No N+2 view preceded first swap entry. Two preceded first return by up to 12.917 ms. The worker generated 4,627 matched nonzero-phase swaps. One rain window lacked a nonzero phase. The two drops occurred during an 83.53 ms swap in the cached flight and a 33.15 ms repeat swap in Atum. The existing mailbox can supersede a pending source. A deeper queue or a blocking wait needs visible age and delivery evidence before reconsideration.

Two of those four launches showed missing ground and black sky at the first vista. Both had 45 client warnings for the absent camera chunk and 2.93–3.05 million opaque LOD samples. Rain after the out-and-back flight showed the terrain again. The problem also appeared on older controls. A 30-second delay before the first teleport gave a normal vista, as did a later run without the delay. No delay ships. Reopen with client chunk arrival, residency and per-view depth recorded across login and teleport. A clean GL drain alone missed this failure.

In the final repeat, the factory turned eight shafts and made 96 products. Wet and factory light readbacks had 1,124 and 262 emitting cells. The mirror fixture drew 305 views including 241 nested. The HUD, water, weather, destination and Atum appeared in the captures. A dark portal face also appeared in controls. Portal interior fidelity, focus changes, real foreground pacing, fullscreen, refresh transitions, physical display coverage and input-to-photon latency remain open. Repeat those checks on a spare display at the required framebuffer and on native GL hardware before claiming player acceptance.
