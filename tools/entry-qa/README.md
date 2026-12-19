# World entry presentation probe

See [measured results for AuramLaunch 1.0.0 through 1.0.2](results/README.md) for per-attempt timings, pixel checks and remaining stalls.

Run from a clean Auram worktree on macOS with Java 17 (`JAVA_HOME`), Python 3.11+, the Prism libraries and assets, Forge 47.4.10 server libraries in `server/libraries`, and a local ForgeGradle cache. The launcher uses the background window agent from `tools/aurambliss-qa`. Use an empty output location outside the instance. The test writes only to disposable APFS copies. Never install the probe in a real instance.

```sh
lab=$(mktemp -d)
qa=$PWD/tools/entry-qa
"$launch/gradlew" -p "$qa" --offline build
python3 "$qa/run.py" "$lab/local" --world "$save"
python3 "$qa/run.py" "$lab/server" --server-log "$lab/local/console.log" --accept-eula
```

`launch` is the AuramLaunch source directory; `save` is the source save directory. The local sequence opens a copy called ShaderLab twice, then opens world setup and creates a normal world with seed 104729. Check `EMC economy` in `console.log` for actual fingerprints and hits: a warm reopen is **not** necessarily an EMC cache hit. Compare the decompressed `mapping-*.json.gz` values, enchantments, precision and fingerprint for equivalent inputs. Map snapshots are copied after the playable frame.

For a true cache-hit control, repeat with `--steps open --cache "$lab/local/mapping-1.json.gz"` on a fresh copy of the same save and confirm `values from cache` in the log. Use `--pack /absolute/path/to/snapshot` to pin client inputs while the checkout changes.

The server command stays in the foreground. It uses the client's Dimensional Doors registrations, an offline loopback-only flat world and a five-minute first-tick watchdog. Type `stop` to shut it down. In another terminal after startup, with the same variables:

```sh
python3 "$qa/run.py" "$lab/network" --steps join,rejoin,cancel,fail,join,rejoin,join,rejoin
python3 "$qa/report.py" "$lab/local" "$lab/network"
```

Add `--native` for Flow's single-context path, or `--jar /absolute/path/to/AuramLaunch-<version>.jar` to substitute a candidate in the copy. Use a new output directory per launch. Both network sides omit Portalix and Touch n Motion, which are not supported by this dedicated fixture. Do not compare multiplayer times to singleplayer times.

## Reading the trace

The driver leaves four seconds after the first playable frame before disconnecting. If the level closes on its own first, `lost_after_play` preserves the original timings but is not a successful connection. Check both logs for the reason. A crash can prevent this check, so verify the last `done true` line too.

`pixel_mismatches` counts sampled, presented rows with unexpected colors or a fill width more than two physical pixels from the drawn progress (rounding at the fixture's GUI scale). `regressions` counts any decrease between presented progress values, including when a queued normal frame trails a newer heartbeat.

The main intervals count freshly drawn bars. A newer value can arrive between evaluation and swap. `current_at_swap` recomputes the intervals, including both edges, counting a frame only if it also reflects the latest sampler publication at swap completion. Unchanged current bars still count. This stricter measure can join adjacent pauses across a real but already superseded swap.

`heartbeat_misses` counts direct calls returning false. `heartbeat_unconfirmed` counts true returns without a confirmed frame during the timed call. This is a timing cross-check, not an error code. In particular, a previous GLFW error on the same thread can make the probe reject a direct swap. Neither counter adds any presentations.

`max_step_pp` is the largest forward step in percentage points between presented bars, starting from zero. It excludes the transition to play and is undefined without a bar. `longest_no_publish_ms` measures the longest time without a change to the sampler's displayed value, including both ends of the run. It can be long even when frames arrive regularly. This measures the eased value, not raw server progress. If the origin chooser rejects a hold, the driver logs and retries it up to three times. The measurement clock keeps running.

The optional Java agent observes the production bar draw and follows its frame ID through Flow's submission sequence to a successful REAL window swap. The native path observes the same thread's draw and swap. A cooperative direct swap has its own freshly drawn bar. The observer samples actual default-backbuffer pixels on the bottom row before swaps, at most twice a second. `pixels` records frame ID, white, gray and total widths. Cross-check them against the corresponding `frame` lines. A hidden window still exercises the window GL context and real swaps, not the OS compositor, scan-out or foreground scheduling. Pixel readback can itself stall; its cost overlaps the measured heartbeat cost. No probe code ships in the mod.

`entry.log` uses monotonic nanoseconds. The independent watchdog samples the render thread every 200 ms after a 400 ms gap, up to 6,000 stacks per process. Compare with `gc.log` and the phase and screen events. Owners in the JSON are sampled stack hints, not exclusive timings. Intervals include start to first bar and last bar to the first swapped level render with a player, loaded player chunk and no screen or overlay. Interactive origin confirmation, if required, stays in that interval. `prepare` measures the separate blocking call that opens creation settings, not a playable frame. Failed, canceled, incomplete and zero-frame attempts are not successes.

Percentiles use nearest rank. For gaps `g`, age p99 solves `sum(max(g - age, 0)) = 0.01 * sum(g)`; stale time uses the same sum at 1,000 ms. Latency follows changes to the active sampler's displayed value until the first presentation at or above that value. Pending changes at exit are reported separately. A new draw with unchanged progress is still a presentation, not evidence of new source information. Use the raw trace for individual pauses, including intervals where no new value was published.
