# Chronos second pass: ground navigation

**Leave `ground` off.** A worker can compute terrain facts that several real
villager searches use. The server still decides when to search and which
nodes to visit. It never waits for a product. This is not a parallel world,
entity tick, complete path search, or mod port. No pack jar changed.

[Try the lab](CHRONOS_LAB.md#ground-navigation) · [Inspect a real capture](chronos-ground-example.html) ·
[Window data](chronos-ground-results.csv) · [Porting guide](CHRONOS_PORTING.md)

## Why this call

The [old detour probe](CHRONOS_RESULTS.md#next-candidate-ground-navigation)
supplied its destination in advance. Real AI did not. In an initial 500-tick
integrated census, `MoveToTargetSink` made 232 villager requests. 64 never
entered the finder. Of 168 searches, 138 reached a target and 30 returned
partial paths. These are path results, not 138 arrivals.

| Candidate | Observed calls | Inclusive elapsed per 500 ticks | Decision |
|---|---:|---:|---|
| Complete search | 168 | 76.45 ms | No demonstrated lead time. Keep targets, RNG, caches, search and effects native. |
| Neighbor expansion | 10,767 | 64.85 ms | Includes classification, collision and mod hooks. Not a pure function of block IDs. |
| Path classification | 31,603 | 47.72 ms | Mob, support, doors, shape, fluid, tags and special rules matter. |
| Adjacent hazards | 18,432 | 33.46 ms | Reuse a bounded, ordered scan, including its cursor effect. |
| Floor height (backup) | 103,477 | 4.20 ms | Very frequent but only 0.008 ms/tick inclusive. Shape/context costs remain. |

These nested timers **do not add**. Even removing every hazard scan for free
would recover only 0.067 ms/tick in this instrumented window. Of the 18,432
centers, 12,672 had a prior touch by another request in the **same tick**,
361 were 1–5 ticks old, 1,028 were 6–40 and 2,815 were older. 16,079 had a
different prior mob (overlaps the age counts). The observer remembers at
most 16,384 centers and removes nearby entries on notified edits. These are
opportunities, not proof of unchanged terrain. Work staged at tick end cannot
help the first burst. A second 500-tick census found 21,047 same-tick repeats
in 27,180 scans, with 50.37 ms in hazards out of 124.98 ms in searches.

## What can change

Checked mapped Minecraft 1.20.1 / Forge 47.4.10 source against transformed
classes and the installed hooks. This boundary applies to this pack, not
arbitrary coremods.

- `MoveToTargetSink`, `GroundPathNavigation` and `PathNavigation` keep their
  target selection, path reuse, withholding, Adapt cancellation, recomputation
  and coordinate conversions. `PathFinder` still owns evaluator setup and
  cleanup, the heap, tie order, visit budget, closest result and every `Node`.
  The returned `Path` retains Sable's frame-aware accessors. No cached path
  or node crosses a request boundary.
- `WalkNodeEvaluator` retains its caches, Adapt climb nodes, Mobtimizations
  shortcuts, Steam 'n' Rails door handling and Crop Critters classifications.
  Chronos acts only if the transformed static classifier actually calls the
  adjacent scan with `WALKABLE` in the matching outer request. Reentry,
  another evaluator, or a different reader stays native.
- Cubism can fold targets and redirect `PathNavigationRegion` block and fluid
  reads. Its server layout comes from a `PlanetGenerator`. Only the exact
  flat/noise Overworld generators qualify. Reject moving or ambiguous Sable
  frames, debug worlds, out-of-height reads, missing or substituted chunks,
  sections and non-interior centers. Use the **existing** region. Never fetch
  another chunk to get coverage.
- Only exact AI `Villager` + `GroundPathNavigation` + `WalkNodeEvaluator`
  qualify. Only exact supported default states with empty fluid, compatible
  tags, no custom Forge adjacency implementation and no Fabric land provider
  qualify in the scanned prefix. Treat everything else as unknown. Ordinary
  stone was a useful negative control: Immersive Weathering replaced it with
  `MossableBlock`. Two early integrated trials got zero replacements. The
  arena uses smooth stone instead; the override still fails closed.

`GroundBinding` copies three 16×16 byte layers on prior demand. The pure
`GroundHazards` kernel produces a short table for 14×14 interior centers.
The outer ring is the halo; border **centers** go native. `GroundProducts`
keys by dimension, chunk and center height. Source stamps include chunk and
both section lifetimes and the resource revision. Owner reads are synchronous,
not a multi-tick copy. Normal edits retire affected heights; unload, reload
and runtime replacement retire broader sets. **Stamps alone never authorize a
hit.** The owner rechecks policy and the exact ordered prefix through the first
magma hit or all 24 neighbors. This catches silent section writes. A restored
value is safe only if the complete relevant prefix matches again. Apply sets
the exact final mutable cursor and returns the type. A miss calls the original
scan once; shadow keeps that native result and disables the site on mismatch.

One product can serve many new slots, unlike one predicted sensor order.
The limits are 16 distinct capture attempts/tick, four held per chunk, 96
products, 3,072 reserved bytes each (294,912 total), oldest-first eviction,
320 ticks of eligibility and the shared lane's admission limits. Its 2 ms
copy budget stops subsequent admission, not an in-progress copy. Distance,
area and deadline affect speculation only. There are no production tickets
to keep chunks loaded, retries of AI, worker callbacks or catch-up ticks.

## Measurement method

Full integrated runs used the hidden, offline client with a real local player,
711 Forge entries, macOS on an Apple M4 Max (16 visible processors, 128 GiB),
Temurin 17.0.18, G1, `-Xms2G -Xmx12G -XX:NativeMemoryTracking=summary`.
Each process copied the same stopped seed-104729 save (source `level.dat`
SHA-256 `9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`).
Runs were serial. The desktop was not idle or CPU-pinned. The three comparison
launches had one-minute load averages 8.19, 8.50 and 7.45; Node and iCloud
Drive were active. No authorized 36-core machine was used.

Two bases 64 blocks apart each held 20 active villagers on a walled 31×23
arena. Each 400-tick window followed 160 warm-up ticks and a fresh fixture and
runtime reset. The fixture sets walk memories every 100 ticks, erases them
at 394 and closes/reopens the detour at 160/320. Villagers still choose,
request and follow paths through the installed AI. The fixture never supplies
the next target to Chronos. Different paths, collisions, distractions and
completion counts are possible. `Village arrivals` counts observed proximity
within one Manhattan block of a fixture destination, not every AI activity.

`Mean ms` and percentiles use the server tick ring (including initial fixture
reset, excluding Forge END). `Probe ms` and `Owner CPU` span the post-reset
START probe through LOWEST END, including capture, validation, native misses,
maintenance and dispatch. Neither is just the kernel. `Process CPU` measures
all JVM threads between consecutive starts except the first interval; it
includes client rendering, GC and generation. `Owner KiB` is allocated per
tick on the owner, `GC ms` is the mean change in JVM collector time, and
peak heap is sampled used heap, not retained product size or peak allocation.
Queue age starts at ticket creation and includes time awaiting END. Unused
kernel CPU includes results still unconsumed at export. Zero-worker memo
kernels run on the owner. `Walker ms/tick` times all tracked path requests,
including null results, independently of Chronos. `Ground ms/tick` and
`searchNanos` are not pure savings. Blank CSV fields are unavailable. For
short windows nearest-rank p99.9 is the maximum.

## Three matched blocks with edits

The [lab commands](CHRONOS_LAB.md#ground-navigation) give the full order.
Average repeats of a mode **within** a process, then give each of A, B and C
equal weight. Times are ms/tick unless noted. These are averages of window
statistics, not pooled percentiles. Stock is a separate four-window control
with the original Core and the same smoke observer, not a fourth paired block.

| Mode | Owner CPU | Probe | Server mean | Process CPU | Steady p95 | Walker ms/tick | µs/request | Owner KiB | GC ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock | 7.443 | 7.552 | 7.023 | 147.34 | 8.81 | 0.242 | 425 | 2,065 | 0.059 |
| Off | 7.336 | 7.412 | 6.875 | 147.57 | 8.93 | 0.253 | 448 | 2,186 | 0.034 |
| Lazy owner (`apply0`) | 6.699 | 6.738 | 6.239 | 137.31 | 7.57 | 0.168 | 293 | 2,091 | 0.016 |
| Owner table (`memo`) | 7.303 | 7.415 | 6.894 | 157.16 | 8.63 | 0.191 | 351 | 2,146 | 0.021 |
| Four workers | 6.936 | 6.996 | 6.492 | 137.70 | 7.97 | 0.225 | 413 | 2,128 | 0.023 |

**Four workers lost to lazy inline on request time in all three blocks**:
+0.017, +0.094 and +0.062 ms/tick, or +87, +180 and +93 µs/request.
The whole-server comparison is less decisive. Positive means workers cost more.

| Difference | A | B | C | Mean |
|---|---:|---:|---:|---:|
| Owner CPU vs off | −1.007 | +0.551 | −0.744 | −0.400 |
| Owner CPU vs lazy | −0.782 | +0.853 | +0.640 | +0.237 |
| Owner CPU vs memo | −0.601 | +0.121 | −0.621 | −0.367 |
| Probe vs lazy | −0.820 | +0.893 | +0.704 | +0.259 |
| Process CPU vs lazy | −45.42 | +21.63 | +24.97 | +0.39 |
| Server p95 vs lazy | −1.398 | +1.571 | +1.048 | +0.407 |
| Repeat control, last minus first owner CPU | −2.042 | −2.395 | −2.604 | −2.347 |

Repeating **the same mode** at the ends of each block (off, four, memo
respectively) cut p95 by 4.10–5.16 ms and walker time by 0.069–0.133 ms/tick.
That drift dwarfs the apparent server wins. Three blocks do not separate
warm-up, process order and natural demand well enough for a speedup claim.
The stock/off difference is likewise not a precise estimate of disabled cost.

Here counts are pooled across all windows, including repeats. Each had 15,960
observed walker ticks (the sample precedes the last entity tick), 160 assigned
goals and 40 erasures. The server sustained about 20 TPS in each mode.

| Mode | Ticks | Calls | Reached / partial / null | Calls/tick · /s | Arrivals | Arrivals/tick · /s | >50 / >100 ms | Max ms |
|---|---:|---:|---|---|---:|---|---:|---:|
| Stock | 1,600 | 904 | 353 / 254 / 297 | 0.565 · 11.32 | 38 | 0.0238 · 0.48 | 2 / 0 | 55.90 |
| Off | 1,600 | 918 | 390 / 234 / 294 | 0.574 · 11.49 | 42 | 0.0263 · 0.53 | 2 / 0 | 63.59 |
| Lazy | 1,200 | 683 | 274 / 177 / 232 | 0.569 · 11.39 | 9 | 0.0075 · 0.15 | 0 / 0 | 34.97 |
| Memo | 1,600 | 874 | 332 / 244 / 298 | 0.546 · 10.94 | 44 | 0.0275 · 0.55 | 3 / 1 | 103.44 |
| Four | 1,600 | 879 | 330 / 254 / 295 | 0.549 · 11.00 | 20 | 0.0125 · 0.25 | 2 / 0 | 61.71 |

Do not read the smaller arrival counts as equal throughput. Off itself varied
from 4 to 23 arrivals/window. This is neither proof of a gameplay regression
nor evidence that throughput was preserved. All steady p95s were below 11 ms.
Memo had a 103.44 ms spike on measured index 1, not a gate change. Cold vs
steady server means (first 100 vs next 300, pooled by window) were 7.13/6.82
off, 6.32/6.21 lazy, 7.64/6.78 memo and 6.76/6.54 four. Mean probe time on
the two edit ticks alone was 10.24/9.60, 8.70/9.32, 10.79/9.71 and 10.22/10.90
respectively. These few ticks include the rest of the game, not just edits.

### Where the time went

The original 160-tick horizon in `baseline-client` produced 9,127 hits,
9,467 pending, 2,654 budget and 7,317 border misses in 28,565 decisions on
two workers. Four workers used 50 of 67 jobs (44 reused), replacing 16,244
of 30,073 scans. We increased lifetime to 320 without raising storage limits,
rejected borders, pending work and exhausted budgets before policy lookup,
and removed stack walks in counters-only apply. The new four-worker windows
averaged 49 submissions per 400 ticks vs 67 per 500 before. Coverage did not
reliably improve. The earlier run used a different window length and lacked
the independent smoke request timer; it is a diagnosis, not a paired speed test.

- **Four:** 48,910/106,467 decisions replaced (45.9%). Native handled 24,325
  pending, 28,357 border and 4,875 budget misses. 138/196 products were used,
  134 in multiple requests. 72 edit retirements. Window-mean queue delay
  averaged 20.46 ms. Across 1,600 ticks: 3.41 ms copying, 9.75 ms validating,
  4.02 ms total kernel CPU (2.83 used, 1.20 unused, rounded). At most 110,592
  bytes reserved for products, at most 92,160 still held at a window end.
- **Memo:** 75,174/104,748 scans replaced (71.8%), 198/198 used, 175 reused,
  71 edit retirements. 3.38 ms copying, 12.51 ms validating and 1.95 ms
  kernel CPU across 1,600 ticks. Peak reservation 110,592 bytes.
- **Lazy:** 55,500/75,877 decisions (73.1%) with no retained table or queue.
  Exact validation already reads much of what a fresh scan needs. Moving the
  tiny table build to a worker saves little and loses same-tick reuse.

## Evidence of live use

In a separate full-pack `proof` run, 11,263 four-worker shadow decisions
matched the native type **and cursor**, with no differences. One late decision
went native. Shadow never replaced a result. No dropped calls, jobs or uses
were needed to infer the following pairs. `--verify-ground` joins the original
request interval, search, job, source, deadline, use slot and retirement.
Only uses inside actual `MoveToTargetSink` searches count toward this proof.

| Workers | Applied scans | AI-used jobs | Reused across searches | Searches served | Overlapping job pairs | Longest |
|---|---:|---:|---:|---:|---:|---:|
| 4 | 13,193 | 35 | 34 | 123 | 32 | 47.500 µs |
| 2 | 12,543 | 41 | 37 | 132 | 28 | 28.500 µs |

In the [example](chronos-ground-example.html), request 131 at tick 961
submitted two Y98 jobs. Times here are µs relative to the first captured
request. Source is chunk/lower section/upper section/resource generation.

| Job | Chunk | Source | Worker | Start → end | First use (tick / request / slot) | Decisions / requests / mobs |
|---|---|---|---|---|---|---|
| 19 | 20,0 | 2/67/67/0 | Chronos-2 | 10018610.041 → 10018663.125 | 1036 / 173 / 46 | 238 / 17 / 15 |
| 23 | 20,−1 | 68/70/70/0 | Chronos-1 | 10018615.625 → 10018664.166 | 1036 / 173 / 289 | 138 / 17 / 15 |

Both retired on edits at tick 1080. Separately, **After edit** shows job 5
retired at 920, a native pending miss at 936 and job 17 applied at 960.
These are two executions in the highlighted pair, not 376 jobs. The HTML
keeps representative slots; verification used the complete original export.

The scripted probes ran before timing. Sixteen randomized three-layer patches
matched the installed helper on 3,136 decisions (2,624 early fire exits),
including a section boundary and the top layers. Shadow, lazy, memo and worker
routes each matched all 273 native rows. These include ordered node fields,
parents, target, distance, reachability, next index, navigation and selected
brain memories and a subsequent RNG draw. Cases include repeated and withheld
calls, ties, partial paths, erased targets, teleport, a replacement baby,
height and border cases, water, fence, door, berries, rose, cactus, magma,
on/off-route edits and direct section write/restore. Lazy fell back 49 times
on unsupported cells. Worker routes recorded 195 pending, one changed and
60 applied decisions. These scripted paths are not counted as AI demand.

## Additional workloads

**Dense, four visible processors.** One base, 32 walkers, no gate edits,
400 measured ticks per mode. This is `-XX:ActiveProcessorCount=4` on the same
machine, not four dedicated cores. The first and last off controls make the
order effect particularly clear. Nothing exceeded 50 ms. The single sweep
shows the cost of running the observer and shadow, not a scaling curve.

| Mode in order | Owner CPU ms/tick | Process CPU ms/tick | Walker µs/request | Steady p95 ms | Decisions matched or replaced |
|---|---:|---:|---:|---:|---:|
| Off | 9.44 | 172.90 | 374 | 10.91 | — |
| Observe | 6.34 | 153.31 | 199 | 7.15 | 0 replaced |
| Shadow 4 | 6.09 | 117.00 | 299 | 7.06 | 5,882 matched, 0 replaced |
| Lazy | 5.85 | 111.40 | 132 | 6.61 | 5,301 |
| Memo | 5.79 | 101.08 | 136 | 6.70 | 6,784 |
| Apply 1 | 5.68 | 103.62 | 119 | 7.02 | 6,021 |
| Apply 2 | 5.33 | 104.08 | 105 | 5.74 | 5,267 |
| Apply 4 | 5.20 | 84.43 | 114 | 6.01 | 6,608 |
| Off | 5.13 | 78.29 | 142 | 5.89 | — |

**Travel and contention.** Two bases with 12 walkers and ten machines each,
gate changes every 80 ticks, generation and combat every 200, Nether travel
at 560. Each 680-tick window completed four visits, four attacks, 60 smelts
and 12/12 furnace menu requests. The first off window saw only 12,792 walker
ticks versus 16,296 in each later window. Away time is allowed here. Neither
active demand nor generation cost was matched well enough to claim speedup.

| Mode | TPS | Menu p95 ms | >50 / >100 ms | Max ms | Arrivals |
|---|---:|---:|---|---:|---:|
| Off | 16.54 | 190.78 | 6 / 5 | 4,671 | 2 |
| Four | 18.04 | 59.68 | 7 / 3 | 2,970 | 6 |
| Lazy | 18.87 | 130.44 | 6 / 2 | 1,372 | 13 |
| Off | 18.46 | 52.07 | 5 / 3 | 1,455 | 10 |

Twelve of thirteen >100 ms ticks coincided with scheduled travel or
generation. The other was **126.30 ms with four workers** on measured index
100. Walker calls took 119.02 ms elapsed, with no recorded GC milliseconds.
This misses the spike target. It does not isolate the cause to Chronos.

**Low demand and teardown.** Four autonomous villagers without assigned
goals, 1,000 ticks each off/four/off/four. Only 1/2/7/4 requests, respectively.
The first worker window never created a product. The last had 27 replacements
in 57 scans, two products (one reused), 6,144 bytes peak and zero held after
both expired. Sampled heap after collection requests was 9,382/11,347/9,738/
9,869 MiB. This includes the entire integrated client and does not establish
absence of leaks. The game saved, disconnected with apply active, reopened
for 60 ticks with all sites off and no surviving Chronos worker, then saved
and exited normally. The spread proof and disturbed control also passed this
check with jobs active in the last mode.

### Balanced no-edit check

The drift in A–C prompted another full-pack run with the same 40 walkers
and changing destinations but no scheduled gate edits. Discard window 0
(off) only from this comparison. Each of four consecutive groups contained
all four modes, with every mode in each ordinal position once. These are
four 400-tick windows per mode in **one** process, not four independent runs.
Times are window means in ms/tick except for µs/call. Counts are totals.

| Mode | Owner CPU | Probe | Process CPU | Steady p95 | Walker ms/tick | µs/call | Calls | Arrivals |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Off | 6.000 | 6.134 | 124.03 | 6.98 | 0.0739 | 137 | 865 | 69 |
| Lazy | 5.986 | 6.042 | 126.78 | 7.20 | 0.0594 | 109 | 876 | 83 |
| Memo | 5.795 | 5.898 | 114.68 | 6.83 | 0.0567 | 104 | 867 | 79 |
| Four | 5.789 | 5.860 | 107.41 | 6.79 | 0.0624 | 108 | 919 | 54 |

Four beat off on µs/call in all groups. They replaced 26,952/42,324 scans
using 66 distinct products, 43 reused. Against memo, four cost −0.006 ms/tick
on average in owner CPU but **more** in three groups (+0.154, −0.275, +0.006,
+0.092). They cost +0.0057 ms/tick in walker time. Process CPU favored four,
but includes the client and varied substantially between windows. Off and
memo each had one >100 ms tick. No mode won consistently on the combination
of work completed, request cost and server time.

## Regression checks

- With Adapt 3.0.13 installed, an event listener cancelled the outer path
  and requested a path for a second villager inside that callback. The order
  was outer, inner, returned, once each. The inner path reached its target;
  the outer result was null with zero searches. All four variants matched
  **289** off rows including those extra observations. This is scripted,
  separate from the timed AI windows.
- In minimal Forge (nine entries), a real server resource reload retired 65
  products at tick 300. Generation 0 supplied 6,232 applications, generation 1
  supplied 6,815 starting at 321. The AI verifier found 26 used products, 17
  reused across searches, 194 searches served and seven overlapping pairs.
  A separate minimal replay matched 273 rows per mode and 3,136 decisions,
  with 36 AI-used products and 30 overlapping pairs.
- The original disturbed item and machine replay matched 495 rows in each
  of five modes against off, both integrated and minimal. One/four workers
  supplied 79/79 orders (0/49 pairs) integrated and 81/81 (0/75 pairs)
  minimal. A separate minimal process reopened the saved checkpoint off:
  burn 641, progress 60/100, 16 beef, 25 coal, one cooked beef and one recipe
  use before ticking. Command permission, export, replacement and disable
  probes ran independently of the ground timings.
- An earlier unattended dedicated attempt failed: no nearby player, an
  inactive villager, then a POI save error and a JVM that needed termination.
  It does not count. The full-pack evidence uses the integrated player. No
  mod was disabled to force a result. A fresh **dedicated-compatible subset**
  (625 loaded entries, 80 measured ticks, no active walker requirement)
  matched all 3,136 native decisions and 273 rows per variant, saved every
  dimension and exited normally. It proves compatibility, not live AI use.

## Artifacts

December 16, 2026. Pack content `6105e5808ac06c18e75bee868eda9c991c6b2276`,
lab tooling `2a2b1d1a988ee4920c63d2c6651515438f5f62b2`. See the [Bash
recipe](CHRONOS_LAB.md#ground-navigation) and [controls](CHRONOS_LAB.md#ground-controls).
The [CSV](chronos-ground-results.csv) contains 64 windows (29,920 measured
ticks), including the pre-optimization diagnosis, capture-on proof and
preconditioning. **Do not pool the file as a single benchmark.** `Visits`
counts fixture journeys, `visits` counts visited nodes. `Held bytes` covers
the whole lane, `heldBytes` and `peakBytes` are terrain reservations, not JVM
allocations. `distinct`/`reused` include all consumers, unlike the stricter
AI-only proof. `Requests` is the enabled ground census; use `Walker requests`
to compare the same subjects with off and stock. Timing runs used counters
only. The example is a bounded excerpt, not an input for verification.

All tested production jars identify as Core 1.0.422, smoke as 1.0. SHA-256
distinguishes them. Checked staged jar contents against the loaded records,
one Forge declaration of each mod per run. The integrated runs in the CSV,
the paired regression and the successful server checks all saved and exited
with code zero. The production jar contains no smoke classes.

| Artifact | SHA-256 |
|---|---|
| Stock Core `ea3dbe92778dd9b1771b612ba6ee790a87bc3537` | `6618d2e3ea82da66c48e03ad2df8afa7ba6f11c561c31a702a51c0b09dfaaa81` |
| Candidate Core `1dc0da2fc32318f58c56eeaa8b9fc994fdd3d705` | `6e3cfbe689d96d926496e6fa5730ad9138e8dc52fa0db7228909c5df031e6282` |
| Matching smoke, also used with stock | `79c45b5268acbabbce5ff5fe5fc688c38186c4f7d3662fd9c6ec1980fd38bfac` |
| Additional callback/reload smoke `df42a0887fc59e0f09fbe2a102eacf0d2b0733a7` | `693952b39f2f8eba9e5853403b4a0b0058cdf31e27cd83907d0e0d626e8b1740` |
| `baseline-client` development Core before tuning | `9d55d11300e25c22d84241d087d5a32a78c930af4812b0c6806fff6be4127a7d` |
| `baseline-client` development smoke | `fc3820cb6bec7fcf94e43e0a241753bdf0f2c73996e19072befc74c91b4e17cf` |

The last two are intermediate binaries, not a separate release or a pinned
source revision. `baseline-client` used `base` with `warmup=80 ticks=500`,
`capture=0 routes=true modes=off,observe,apply0,memo,apply1,apply2,apply4,off`.
The callback and reload runs kept the candidate production jar. Rebuilding
after those fixture changes differed only in the manifest timestamp. The
production and smoke reobfuscation tasks and all 345 Core tests passed,
including 20 Chronos tests. The suite initially caught a missing entry for
the read-only `AiHooks` cancellation marker in the Adapt migration ledger.
The ledger now explains why a listener cannot see the final decision.

## Decision

**Keep native as the default.** For another comparison, start with the lazy
owner scan on changing terrain and include inline memoization on stable
terrain. The worker path is real, but the reusable calculation is too small:
the entire four-worker kernel budget in the edited blocks averaged about
2.5 µs/tick. Even perfect scheduling cannot recover the owner work spent
proving the answer is still current. The comparison did not establish equal
arrival throughput, a consistent CPU win or the spike target.

Next, profile the 119 ms burst by search and by native fallback reason on a
fresh integrated run. Compare the repeated same-tick neighbor classifications
within one evaluator lifetime with what its native caches already cover.
Measure that remaining cost **before** proposing a larger product. Do not
delay a search, skip callbacks or add workers to improve the hit counter.
