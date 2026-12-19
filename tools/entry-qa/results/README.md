# World entry, December 19, 2026

**AuramLaunch 1.0.2 met the 1,000 ms interval p99 target in all 20 matched trials. It did not meet a hard one-second limit.** Per-run p99 ranged from 125 to 505 ms. Fourteen trials never crossed one second. Wall-time age p99 stayed under a second in 17. The three exceptions were world creations that showed the interactive origin chooser. The longest gap was 5.39 s including that chooser and 1.54 s among gaps that did not overlap it. The worst cold-open gap on 1.0.0 was 78.37 s.

The bar also moved in smaller steps. The largest jump on any matched 1.0.2 entry was 6.57 percentage points, down from 84.02 on 1.0.0. The clock measures swaps in a hidden game window, not monitor output. It includes all transitions, even time when the bar should not be visible.

The table counts **only frames current at window swap**. Read maximum gap and time stale alongside interval p99. For example, on the baseline a high rate of ordinary frames can hide a minute-long freeze. Stale time is the total time during which the last qualifying frame was over one second old. Age p99 measures the age of that frame at a uniformly chosen instant during entry.

| Path | Jar | Runs | Interval p99 (ms) | Max gap (s) | Age p99 (s) | Median stale (s) | Median elapsed (s) |
|---|---|---:|---:|---:|---:|---:|---:|
| open | 1.0.0 | 4 | 31 to 48 | 45.57 to 78.37 | 43.97 to 75.33 | 100.35 | 212.0 |
| open | 1.0.1 | 3 | 192 to 221 | 2.38 to 4.81 | 1.07 to 2.78 | 6.60 | 279.2 |
| open | 1.0.2 | 3 | 310 to 393 | 0.86 to 1.54 | 0.50 to 0.90 | 0.32 | 118.6 |
| warm | 1.0.0 | 4 | 35 to 46 | 33.94 to 46.55 | 33.02 to 43.56 | 60.43 | 109.5 |
| warm | 1.0.1 | 3 | 161 to 232 | 4.14 to 7.73 | 2.30 to 4.30 | 4.70 | 259.7 |
| warm | 1.0.2 | 3 | 255 to 281 | 0.44 to 0.54 | 0.28 to 0.32 | 0.00 | 79.9 |
| prepare | 1.0.0 | 3 | 27622 to 38776 | 27.62 to 38.78 | 27.35 to 38.39 | 31.06 | 32.1 |
| prepare | 1.0.1 | 3 | 391 to 513 | 1.83 to 1.97 | 0.74 to 1.38 | 1.12 | 154.5 |
| prepare | 1.0.2 | 3 | 309 to 505 | 0.48 to 0.56 | 0.33 to 0.40 | 0.00 | 29.5 |
| create | 1.0.0 | 4 | 31 to 44 | 5.11 to 21.57 | 4.08 to 20.15 | 28.66 | 138.4 |
| create | 1.0.1 | 3 | 78 to 125 | 5.57 to 113.18 | 2.65 to 110.31 | 16.58 | 410.8 |
| create | 1.0.2 | 3 | 125 to 137 | 2.52 to 5.39 | 1.23 to 4.13 | 1.54 | 126.5 |
| join | 1.0.0 | 3 | 53 to 609 | 17.81 to 19.68 | 17.50 to 19.30 | 21.39 | 32.1 |
| join | 1.0.1 | 5 | 271 to 654 | 4.18 to 6.81 | 3.83 to 6.20 | 7.41 | 59.4 |
| join | 1.0.2 | 4 | 241 to 476 | 0.36 to 1.01 | 0.26 to 0.69 | 0.00 | 28.7 |
| rejoin | 1.0.0 | 4 | 223 to 2647 | 17.07 to 18.19 | 16.75 to 17.85 | 25.59 | 41.4 |
| rejoin | 1.0.1 | 3 | 259 to 465 | 3.96 to 9.05 | 3.54 to 8.44 | 12.58 | 57.7 |
| rejoin | 1.0.2 | 4 | 253 to 324 | 0.38 to 0.48 | 0.27 to 0.34 | 0.00 | 29.1 |

Ranges span individual runs, not pooled percentiles. These are completed, fully timed attempts: `b1` through `b3`, `b5` and `net2` for 1.0.0, `f1` through `f3`, `net5` and `net8` for 1.0.1, and `g1` through `g3` and `net9` for 1.0.2. Each local sequence ran in a fresh process. Network attempts are repeated connections to a separate loopback server, not independent JVM starts. `prepare` ends at creation settings. `create` starts when the driver accepts those settings and ends at the first playable swap. The clock includes the interactive origin chooser.

See [all attempts](samples.tsv), [gaps over one second](tails.tsv) and [decoded EMC comparisons](mapping.tsv). Times are in milliseconds. A dash means missing or not applicable. The `current_` columns use the strict definition above. Unprefixed metrics count every fresh bar drawn and swapped, even if superseded during GPU work. In the gap file, `view` identifies pauses in one series (`draw` or `current`) or both. Do not add those series together. See [measurement definitions](../README.md#reading-the-trace) for the age calculation, publication events and swap proxy.

## What changed on screen

The old redraw required the window context and framebuffer zero. On the shared path every direct attempt in `b2` and `b3` missed. Ordinary frames still arrived quickly in bursts. `b3` open had a 39 ms current-frame p99 **and a 45.57 s freeze** with 145 sampler changes waiting. The watchdog found `EconomySolver.breakCycle` and `breakCycles` on the render thread. On a server, `net2:5` spent 17.37 s without a bar draw reaching the window during recipe and ingredient indexing, with 147 changes waiting. The gap between current frames was 19.68 s.

AuramLaunch `f515c1b` reused Flow's synchronized window handoff or the native context to draw the latest bar over a captured loading view, with 125 ms between opportunities. In that first version a worker ran `EconomyRun.run`. The owner checked the result every 75 ms, could redraw between checks and still owned registry reads, publication, reports and cache writes. `c1` cut the worst open draw gap to 7.58 s but showed three backward steps across the local sequence. Shader creation, texture reads, uploads and JEI still ran long. `4c7a8a6` draws the latest value at the end of a normal frame, reuses the backdrop, adds targeted checkpoints and uses solver, dimension, spawn and server milestones. The intermediate `c2` and `c3` open draw maxima were 4.27 s and 2.83 s. No frame generation, nested game ticks, queue draining or changes to packet order.

The nine timed EMC work sections in `f1` through `f3` lasted 27.2 to 143.2 s. The longest (`f2:3`) presented 922 bars, with 348 distinct float values and a worst draw interval of 911 ms including the section edges. These sections run from `EMC_SOLVE` to `EMC_PUBLISH`, not just the solver's internal timer. The largest visible step on each cold open was 37.33 to 60.92 percentage points in `b1` through `b3` and 3.18 to 4.51 in `f1` through `f3`. Across those same creation trials the worst jump fell from 84.02 to 6.04 points. Cold-open p99 delay from a sampler change to its presentation fell from 41.75 to 64.07 s on 1.0.0 to 1.16 to 1.73 s on 1.0.1.

The worker sometimes made loading much slower. **1.0.2** puts EMC back on its original thread. `551917f` checks the redraw budget inside model building, solver queues, cycle detection, enchantment rolls and reporting. KubeJS still uses its own pool, with redraw opportunities during the owner's wait. `7c3eecd` buffers the decompressed Portalix model stream, adds pack scan and inference checkpoints, and skips Voxy's explicit collection request only during loading-screen renderer startup on the render thread. It does not disable automatic GC.

In the nine final EMC work sections, 14.79 to 24.38 s each, the longest interval between current presentations including both section boundaries was **762 ms**. `g3:1` alone presented 181 distinct values, 180 still current at swap. Baseline settings runs had no bar during the entire 27.62 to 38.78 s operation. The new settings runs had 198 or more current frames each. Cold-open publication p99 was 495 to 561 ms.

Sampled white pixels out of 960, written as `seconds from action:width`. Each read was from the actual window backbuffer just before a successful swap with the matching frame ID. These are not estimates from log timestamps.

| Trial | Observed bar |
|---|---|
| `b3:1` open | `0.02:0`, no bar swap until `45.59:56` |
| `f1:1` open | `0.02:0`, `12.33:22`, `24.71:119`, `36.96:182`, `49.12:192`, `61.43:202`, `73.61:234` |
| `b2:3` settings | no bar in 32.06 s |
| `f1:3` settings | `4.20:43`, `12.40:244`, `16.79:410`, `20.95:648`, `29.43:729`, `42.16:804`, `46.40:856` |
| `net5:5` join | `17.15:374`, `25.35:464`, `33.54:562`, `37.89:624`, `41.93:728`, `46.21:772`, `50.55:873` |
| `g1:1` open | `0.03:0`, `9.37:22`, `18.37:71`, `27.74:169`, `36.83:192`, `46.07:219`, `55.33:266` |
| `net9:5` join | `0.03:0`, `4.06:28`, `8.22:170`, `12.39:376`, `16.59:410`, `20.78:633`, `24.81:730`, `29.20:909` |
| `g1:3` settings | `0.01:0`, `4.02:44`, `8.28:233`, `12.35:451`, `16.47:714`, `20.57:759`, `24.59:794` |

There is still a difference between a live window and a changing number. For 35.41 s during `g1:4`, 1,451 fresh draws showed 10.89%. Streams Reflowing logged a 30 s wait for region planning during this interval. There was no new sampler value to show. A real subtask counter from that generator could improve the feedback. We did not invent one from the clock.

## Where time still goes

There were ten gaps over a second in the 20 matched 1.0.2 trials. They accounted for 8.97 s of stale time over 1,346.08 s. No full collection appeared in these logs. All times below count the entire gap. A stack sample identifies work in progress, not necessarily the cause of the whole interval.

- The origin chooser accounted for 5.34 s of the 5.39 s gap in `g1:4`. The first hold was rejected and the second succeeded. In `g2:4` and `g3:4`, a single hold occupied 2.46 and 2.50 s of 2.52 and 2.54 s gaps. The driver received input results, but JEI and rendering work also appeared on those stacks. The bar should not obscure the chooser. In `g3:4`, 23 changes were pending. Its 1.70 s publication p99 was the only miss for that metric. The other two gaps had no pending value.
- On `g1:1`, the watchdog sampled Flow's `Display.fence` and the loading draw in a 1.54 s gap, and Voxy's `UploadStream.commit` in a 1.43 s gap. No changes were pending in either. `g2:1` spent 1.10 s around class loading and command registration with ten changes pending. Redraw points can split batches but cannot preempt an individual GL wait or class initialization. Further improvements would require controlling the size of uploads or moving first-use work to safe earlier stages.
- Three pauses crossed one second only under the current-at-swap rule. `g2:1` took 1.21 s across a display fence and screen change. `g1:1` took 1.16 s across recipe application, including 220 ms of GC, and 1.08 s across brewing and potion indexing. There were real intervening draws, already behind the sampler. More frequent checks inside those owners might help. Counting the superseded frames as current would hide the delay.

The only network gap over a second in `net9` started 12.35 s after the first join. Ten changes were waiting. The watchdog caught Mixin annotation processing and `RocksDBStorageBackend` construction during login. There was no overlapping GC. The gap was 1,007 ms. The worst p99 publication latency on any of the eight connections was 695 ms. Four changes had no later bar before play, 11 to 80 ms after those changes. The client canceled an attempt, handled a deliberately closed port and successfully retried. The server recorded all eight joins and eight normal disconnects after play. This tested a local server, not remote latency or packet loss.

### Earlier builds and investigation

- **Stopped JVM.** `f3:2` froze for 5.89 s including 5.26 s of full GC. `f2:4` had 7.72 s of full GC in 8.29 s. All three `jdk.SystemGC` events in `f1` and all eight in `net5` trace to `VoxyRenderSystem.<init>:200`. Java cannot redraw during stop-the-world pauses. The main Prism profile already specifies `-XX:+DisableExplicitGC`. We left the profile alone and also ran controls with that flag.
- **Single calls.** The watchdog sampled `GunModelLoader.finite` reading individual floats from a gzip stream in 2.38 to 2.77 s first-open gaps before buffering (Portalix 1.3.5). Voxy texture readback (`SoftwareModelTextureBakery.doSetupTexture`, 2.85 s in `f2:4`), `UploadStream.commit` (2.75 s in `f3:2`), Iris rendering and `Display.fence` can wait on native graphics work. A cooperative redraw cannot interrupt a driver call. Splitting or staging readbacks in Voxy would require changes in the renderer itself.
- **Before and between checkpoints.** Pack enumeration (`UnionFileSystem`, ModernFix) ran 2.41 s in `f3:4`. Registry construction, `EmcEconomy.canon` and JEI can each outlast a budget between safe boundaries. The next step there is bounded iteration inside the respective owners, not a nested event loop.
- **No new value.** `f3:4` presented 10,515 frames over 233.55 s at 10.89% while the server generated terrain. Streams Reflowing logged a region-planning wait. A fresh bar can still look stationary until a dimension or spawn counter changes. An actual work counter from that generator would help. Elapsed time alone cannot tell us its completion percentage.
- **Interaction.** `f1:4` includes 113.18 s without a bar, 113.11 s on the origin screen. The server rejected a hold. After inspection, the test driver was reset to retry the normal hold once. Subsequent drivers retry only on `TRY_AGAIN`. `f2:4` and `f3:4` needed one retry each, including 7.32 and 5.50 s of chooser time in their long gaps. The loading bar must not cover that screen. No time was removed from the reported gaps.

The `tail` builds tested the last round of changes before 1.0.2. `tail1` still had 2.75 s of full GC in a 3.36 s gap. The first hook did not select the intended Voxy constructor. With the exact descriptor, `tail3` recorded zero `jdk.SystemGC` events in 379 s, read 31,941 values from the seeded `b2:1` cache in 3.92 s and had a 1.17 s worst gap at a display fence. `tail2` used the native fallback. Settings had a 799 ms maximum. Creation still included a 9.90 s gap with 9.39 s on the chooser.

## Cost and load time

The 20 matched 1.0.2 trials produced 33,214 fresh bar presentations, 32,891 current at swap. No frame ID repeated within a process, no bar moved backward and all 2,494 sampled pixel rows matched. Six changes remained pending at handoff, published 11 to 93 ms before play. Direct calls returned true 4,433 times, with four unconfirmed swaps that did not count. Direct draws took 0.08% to 1.57% of elapsed time locally and 0.50% to 1.27% on the network. Their per-run p99 cost ranged from 2.84 to 34.41 ms. Diagnostic pixel reads took 0.08% to 0.13%. The budget is checked at safe boundaries, not guaranteed by a timer.

The 20 completed 1.0.1 attempts in the table produced 99,707 loading presentations, 98,751 current at swap. All 6,086 sampled pixel rows matched the bar, with no backward steps or duplicate frame IDs within a process. The probe recorded 8,515 direct calls, none returning false but four without a confirmed swap. Those calls add no frames. Four sampler changes remained pending at handoff, all on network entries. The p99 publication delay on those eight entries ranged from 1.19 to 4.67 s. Redrawing often does not guarantee that new progress reaches the display within a second.

Direct draws occupied 0.11% to 1.27% of local elapsed time and 0.80% to 4.22% on the network. Pixel checks accounted for 0.05% to 0.17% of elapsed time and overlap those draws. These are inclusive timings, including any pauses or driver waits, not isolated CPU overhead. They do not measure the entire agent, the normal draw path or the cost of every checkpoint.

The 1.0.1 runs took longer, especially on warm opens, settings and creation. The machine also ran other work and multiple copies of the pack. During `native3` the solver worker accumulated 34.93 s of CPU time in 146 s of wall time and was sampled runnable in `EconomySolver.breakCycle`. Neither the controls nor heartbeat cost alone can attribute the difference to one cause.

`b4` and `f4` started together with `JAVA_TOOL_OPTIONS='-XX:+DisableExplicitGC -Dauram.emc.debugRows=true'` and `--steps create`. The baseline solved in 27.74 s. The worker took 177.80 s. Its thread dump showed 13.65 s of CPU over 80.11 s elapsed, runnable in `CostQueue.poll` while the render thread waited. Obtaining that dump caused a 17.99 s `PrintThreads` safepoint. The resulting 18.16 s strict gap is included. Even subtracting this diagnostic cost, the slowdown was too large to keep the worker.

`owner` and `owner2` used the same settings later under lighter load. `owner` kept drawing but missed the overloaded solve method's phase markers and left a 2.51 s gap during enchantment pricing. `owner2` used the exact method descriptor and checked between enchantment rolls. The solver took 18.62 s. The enclosing 21.83 s operation presented 161 bars, with a maximum draw gap of 678 ms. Across the four runs the decoded mapping payload and three report TSVs matched. In `b4` and `f4` one of 63,512 input rows varied: the order of entries for `integrateddynamics:special/facade`, not their multiset. The first `owner` report counted two fewer skipped breeding recipes.

The most direct elapsed-time comparison is `b5` against `g1`. Both clients launched together with identical pack inputs except the jar and ran four timed stages. Their sums were **412.39 s before and 408.04 s after**, excluding time between attempts. Time stale fell from **176.47 s to 5.59 s**, including the chooser. The individual durations in seconds were 167.79 vs 163.14 cold, 92.57 vs 89.77 warm, 27.62 vs 28.60 for settings and 124.41 vs 126.54 for creation. Solver times in the first three stages were 17.65, 16.60 and 12.50 s before, 17.04, 16.28 and 12.61 s after. The cold opens overlapped other clients. This pair shows no material slowdown in sum, not proof of a speedup. Host load varied between batches. `g2` and `g3` also ran together.

## Correctness and limits

The clean production build passed 16 main tests and one bootstrap test. The probe built separately and its nine reporting tests passed. Forge debug logs identified the loaded jar. Release copies matched the downloaded assets byte for byte. Flow reported shared rendering and real presentation on shared trials, neither on native trials. Baseline and updated clients logged `GL_INVALID_VALUE` from `glTexImage2D` and `glGetUniformLocation`. Living Horizon also reported an NSGL context creation failure and fell back to the game thread. This coincided with unconfirmed direct calls in some traces. The probe rejects a direct swap if GLFW reports an error, even one left by an earlier operation. These are not clean GL logs or proof of driver stability.

On the earlier installed pack with 1.0.1 and explicit GC disabled, `live` opened in 463.61 s. Its 9,712 draws had p99 202 ms and a 3.73 s maximum, with 29 changes pending in that gap. The watchdog sampled `ReportWriter.write`, Forge registries and `ItemInfo` during publication. The 140.3 s solve itself had 909 presentations and a 595 ms maximum. The mapping payload matched the baseline despite a different fingerprint.

`native2` is the original fallback. For 1.0.1, `native3` missed the seeded cache (63,511 instead of 63,512 input recipes) and presented 1,076 bars over 165.8 s of EMC work, with a maximum draw gap of 578 ms. `native4` read 31,941 values from the cache in 5.26 s. Its decoded cache matched `b2:1`. Neither trial used the shared presenter.

On the updated pack, native `installed0` with 1.0.0 had a 32.80 s maximum and a 45.42 point jump. With 1.0.2, native `native5` presented 2,658 current frames in 116.27 s, p99 293 ms, maximum 1.27 s, biggest step 3.18 points. Its 23.9 s EMC section presented 179 draws with 179 different values, maximum draw gap 659 ms. Shared `installed` presented 3,319 current frames over 124.57 s, p99 272 ms, maximum 1.14 s. Both maxima were in the registry phase, with first-use class transformation or command registration on the stack. Both had one unconfirmed direct call. All 445 sampled rows matched. These were different cache conditions and host loads, not a performance comparison of display modes.

The first six cold opens (`b1` to `b3`, `f1` to `f3`) had the same full cache object: fingerprint beginning `61e423e0145b`, precision 1,000, 31,941 values and 191 enchantment entries. Reopens were warm JVMs but cache misses. The later fingerprints varied even between baselines. For equal inputs, compare the entire decoded object. For different inputs, `payload_hash` is the first 16 hex digits of SHA-256 over Python `json.dumps([precision, values, enchantments], sort_keys=True).encode()`.

The pack inputs matter. On the updated JEI catalog and AuramIndex, the item, registry and recipe hashes differed from the pinned pack. `native5` correctly missed the old `b2:1` cache. Comparing it to that old pack showed 13,845 changed or added/removed values and 191 changed enchantments. Repeating with **the original 1.0.0 jar on the updated pack** (`installed0`) produced the same new fingerprint `da80dc258d25`, the same entire decoded object, the same three TSVs and the same non-timing report as `native5`. The shared `installed` run then hit that cache, reading 31,837 values in 5.10 s. Its decoded object was identical. This controls for the loading change, not for which intervening pack change caused the input differences.

On the pinned inputs, `b5`, `g1` and `g2` had the exact `b2` cold cache. `g3` had 63,511 rather than 63,512 recipes, with the same 31,941 prices, enchantments and precision. Warm and creation payloads in `g1` and `g2` matched `b2`. As in the earlier baselines, the generated Atum recipe varied. `b5` priced the dirty necklace and `g3` the dirty bracelet instead of the ring. No other price differed. The final `tight-recipes.tsv` matched throughout. `g2` and `g3` lacked one **unpriced** `extendedcrafting:ultimate_singularity` row in `gaps.tsv` versus `b2`. Their reports counted one fewer node, conversion, obtainable item and unpriced item. Those input fingerprints differ and the source of the missing row is unresolved. No price or enchantment discrepancy was observed for identical fingerprints.

In the original six sequences, warm and creation values differed from `b2` only in which dirty Atum relic had the 12,813-unit generated rock recipe. The final reports identify `auram:gen_atum_relic_rock` on a coin (`b1`, `f1`), ring (`b2`, `b3`, `f3`) or brooch (`f2`). This variation exists before the change. Do not infer equal mappings for unequal fingerprints. The final `gaps.tsv` and `tight-recipes.tsv` matched across these six runs. Ignoring solver timings, the only text report difference was 88 rather than 89 skipped breeding transformations in `f2`.

The first dedicated server (`net1`) hit its watchdog. The restarted fixture used a five-minute limit, not an increased socket timeout. The first baseline join (`net2:1`) lost the connection on the origin chooser. `c4:2` stopped there before the driver learned to retry. `native0` and `native1` could not start with the monitor asleep. `net6` was stopped before any action to limit contention. None counts as a successful load. `b1` predates heartbeat cost logging and has only a separate duration for settings. The `c` trials and `net3`, `net4` are development builds, not release samples.

Cancel, a deliberate closed-port failure, retry, disconnect and repeated join all ran on the real loopback connection. The installed `net7` client completed attempts 2, 5 and 6 with p99 311 to 420 ms and maxima of 1.39 to 2.10 s. A redraw is not a packet pump. The server recorded a 30 s read timeout on `net6b:1`, `net7:1` and `net8:1,2,10`. In `net7:1` the longest gap was only 2.80 s, but the client did not reach the recipe phase until about 44 s after the action. No socket timeout or packet handling was changed.

`net8:10` reached a playable swap at 10:55:36 local time. The server timed out at 10:55:39, before the test driver's disconnect. Its p99 was 163 ms but its worst gap was **10.17 s**, including 9.58 s of full GC. The server log overrides the driver's clean exit for this attempt. `net6b:1` also lost the connection after first play and exposed a null-level cleanup error in the test driver, fixed in `aa59e06e`. Both are `lost_after_play`, not successes.

`net5:6` crashed about 1.8 s after the first playable swap. The native crash stack was in Apple AGXMetalG16X `createPerformanceStatisticsDictionary`, reached via `glDrawElementsBaseVertex` from the interactive foliage shadow pass and Iris. It contained no loading draw, but the cause is unresolved. The earlier successful connections in this process are included. None of these timeouts or crashes recurred in the final runs. This is not evidence of regression-free gameplay or reliable connectivity on every server.

## Reproduction

Use the [isolated runner](../README.md) with Minecraft 1.20.1, Forge 47.4.10, Temurin 17.0.17, G1, `-Xms512m -Xmx20g`, a 960 by 600 hidden window and the same ShaderLab save copy. This measured window swaps, not physical scan-out, focus behavior or a long gameplay session. The machine was a 16-core Apple Silicon Mac with 128 GB of memory. Use fresh output directories for each process. The save itself and raw logs are not distributed.

Pin the `minecraft` tree to Auram `eb55930f` with AuramFlow 1.0.10, AuramEconomy 1.0.0, AuramIndex 1.0.0 and AuramLaunch 1.0.0. `--pack` also needs the Forge installer described in the runner instructions. The dedicated server stayed on 1.0.0. Use its original pack content and server libraries for the server command, which reads the runner's checkout, not `--pack`. Both network sides omitted Portalix and Touch n Motion. The matched clients substituted only the AuramLaunch production jar:

- [1.0.1](https://github.com/AuramMods/AuramLaunch/releases/tag/v1.0.1), `32ffe10`, pack `fb046ad2`, SHA-256 `5b0b05f9755b67c0abeda0b0fbb330e22db661d6200aa08248336602825647f5`.
- [1.0.2](https://github.com/AuramMods/AuramLaunch/releases/tag/v1.0.2), `fc72c50`, pack `62bacb92`, SHA-256 `ceaf26002c3dbd05b26d9113afe1a9286edb5d32758bbb0e111d8c71a2c69bf0`.

`live` and `net7` used the installed pack including the later shader changes at `921465c3`. `native5` and `installed` used `62bacb92` with AuramIndex 1.0.2. These separate checks disabled explicit GC like the main profile. They are not in the matched group.

```sh
jar=$PWD/minecraft/mods/AuramLaunch-1.0.2.jar
steps=join,rejoin,cancel,fail,join,rejoin,join,rejoin,join,rejoin
python3 "$qa/run.py" "$lab/b2" --pack "$base" --world "$save"
python3 "$qa/run.py" "$lab/b5" --pack "$base" --world "$save" &
python3 "$qa/run.py" "$lab/g1" --pack "$base" --world "$save" --jar "$jar"
wait
JAVA_TOOL_OPTIONS=-XX:+DisableExplicitGC python3 "$qa/run.py" "$lab/native5" --world "$save" \
  --native --steps open --cache "$lab/b2/mapping-1.json.gz"
JAVA_TOOL_OPTIONS=-XX:+DisableExplicitGC python3 "$qa/run.py" "$lab/installed0" --world "$save" \
  --native --steps open --jar "$base/minecraft/mods/AuramLaunch-1.0.0.jar"
JAVA_TOOL_OPTIONS=-XX:+DisableExplicitGC python3 "$qa/run.py" "$lab/installed" --world "$save" \
  --steps open --cache "$lab/native5/mapping-1.json.gz"
# Run the fixture in a separate terminal using the baseline jar:
python3 "$qa/run.py" "$lab/server" --server-log "$lab/b2/console.log" --accept-eula \
  --jar "$base/minecraft/mods/AuramLaunch-1.0.0.jar"
# Once the server is ready, in the client terminal:
python3 "$qa/run.py" "$lab/net2" --pack "$base" --steps "$steps"
python3 "$qa/run.py" "$lab/net9" --pack "$base" --steps "$steps" --jar "$jar"
python3 "$qa/report.py" "$lab/b2" "$lab/b5" "$lab/g1" "$lab/native5" "$lab/net2" "$lab/net9"
```

`tails.tsv` uses the last observed phase and screen at the end of each gap. `pending` counts outstanding sampler changes before the next frame. `samples` lists up to three common watchdog stack hints and their counts, not exclusive times. GC overlap is approximate: align JVM uptime to the monotonic trace at process start using the GC log's epoch and uptime pair and the host's wall-to-monotonic offset. `origin_ms` is the overlap with an open chooser. Neither is subtracted. Pixel readback time overlaps heartbeat time. An update pending at handoff was not shown on another bar, even if play started immediately.
