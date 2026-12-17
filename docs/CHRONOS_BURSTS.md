# Chronos Phase 3: what did the server save?

**The villager job search paid off on the server thread.** In the
[populated two-village trial](#populated-searches), skipping known-empty
POI columns saved a median **0.855 ms of server CPU per tick** over Phase 2
lazy navigation and **1.280 ms** over Chronos off. Both comparisons cleared
the predeclared noise and gameplay limits. This is a result for busy villages,
not a general pack speedup. Thirteen indexed ticks still exceeded 100 ms.

**Keep workers off.** Ground workers answered real requests in time but took
more owner CPU than the new inline path in every matched launch. The inline
navigation change also failed to separate from repeated controls. All sites
remain opt-in. No entity, brain, route choice, callback or world access moved
off the server thread. No tick was deferred.

[Lab recipes](CHRONOS_LAB.md#same-tick-demand) · [Matched windows](chronos-burst-blocks.csv) ·
[Populated windows](chronos-poi-jobs.csv) · [Controls](chronos-burst-controls.csv) ·
[Offline example](chronos-burst-example.html) ·
[Phase 2](CHRONOS_GROUND.md)

## What caused the spikes?

The original 126.30 ms tick was not recovered. Three new examples explain why
timing the enclosing walker loop was inconclusive. These are instrumented
windows. Request times exclude nested requests from the sum, not from the
parent's elapsed interval. They are **not** throughput estimates.

| Launch / observe server tick | Whole tick wall / owner CPU, ms | Outer requests | Request wall / CPU, ms | Longest search, ms | GC ms |
|---|---:|---:|---:|---:|---:|
| attribution / 1141 | 80.52 / 80.80 | 24 partial | 61.23 / 61.07 | 2.69 | 0 |
| attribution / 1641 | 3654.16 / 255.92 | 18 partial | 865.95 / 36.19 | 832.09 | 873 |
| shuttle / 1341 | 138.79 / 138.87 | 30 partial | 121.89 / 121.50 | 4.50 | 0 |

The first two were 100 and 600 measured ticks into the mixed travel window.
The second coincided with scheduled travel and generation. A pause inside a
search does not mean the pathfinder used 832 ms of CPU. Collector counters
cover the JVM, not that search. The third had no scheduled travel. It spent
67.88 ms in classification **including** about 29 ms in adjacent hazards,
about 0.48 ms in the measured Adapt callback and allocated 22.6 MB across
the requests. It was a burst of many short searches. None was an arrival.

### Where to intervene

1. Start inside a walk search. In 600 `shuttle` observe ticks, 267,011 type
   lookups led to only 65,569 computations. Vanilla already caches the rest.
   Of 131,138 cell classifications, 30,862 repeated a coordinate. Classification
   occupied 138.30 ms including 78.11 ms of adjacent scans. Floor work was
   10.13 ms, collision 0.014 ms. Even deleting **all** instrumented adjacent
   time would remove only 0.13 ms/tick on average in that window. Focus on
   closures, not a second hash lookup for every expansion.
2. Share across searches. Of 34,710 adjacent centers, 26,384 had same-tick
   history. An END-only submission misses the immediate burst. A coordinate
   alone proves neither identical inputs nor acceptable publication time.
   The [porting guide](CHRONOS_PORTING.md#reuse-one-result-at-different-calls)
   describes the exact read set, provider checks and bounded lane. The new
   opt-in branch scans seams inline, including four-chunk corners. After
   eight eligible touches it can copy an interior, dispatch after the search
   and answer later calls. The producer never waits. Edits retire products.
3. Test a different algorithm. An isolated two-air-block classifier checked
   the installed path hooks, provider, WEEDS tag and cursor. It matched
   89,183 shadow decisions. In a reversed pilot its closure median was
   36.273 vs 49.860 ms lazy, inside the 17.758 ms noise threshold. Walker
   CPU fell from 0.391 to 0.338 ms/tick but owner CPU rose from 8.575 to
   8.633. Arrivals were 78 vs 79. Removed the experimental code. Do not
   promote a single noisy pilot or its single four-worker window.
4. Look outside navigation. In perfkit capture **#1 `shuttle/owner.jfr`**,
   `Server thread`, 124 of 651 execution samples included `AcquirePoi` vs
   105 in pathfinding. All 56 `SectionStorage.get` samples came through
   `PoiManager.getInChunk` under `AcquirePoi`. This is a candidate for
   eliminating empty vertical walks. These counts are not milliseconds.

## Same-tick proof

`fast-proof` ran the installed game with a nearby player. Seven non-native
modes matched the 355 ordered native route rows each, including cancellation,
nesting, edits, movement, cursor-sensitive decisions, memory and RNG. The
separate terrain replay checked 3,136 decisions. The natural shadow window
matched 41,374 hazards with one pending. In apply, 90 jobs completed, 74
served real AI, 70 served multiple requests and 216 searches consumed
answers. There were 38 overlapping cross-area execution pairs. Of 25,569
replaced adjacent scans, 16,238 used one of 56 jobs submitted that tick.
Another 9,997 seams and 2,903 lazy calls ran inline; 238 pending calls stayed
native. Zero dropped spans, jobs or uses. A job, a search and a use are three
different units. The earlier `attribution` worker trace lost 76,872 uses and
cannot prove overlap.

The first `burst-proof` had 1,992 budget fallbacks. The second iteration
avoided repeated lane claims and key construction, separated dispatch from
search and used inline work for tiles never admitted at the cap. No budget
fallback in `fast-proof`, but 6.757 ms validation and 0.845 ms copy time
still accompanied only 4.349 ms of kernel CPU, 0.645 ms unused. Elapsed
validation and CPU on another thread must not be subtracted as a speedup.

## Matched navigation trials

Before A/B/C, `calibration` gave repeated lazy closure medians of 43.942 and
59.535 ms and 37 vs 40 arrivals. We required at least 3 ms lower median
closure owner CPU, all three block differences positive against the strongest
prior control, and a median difference larger than median absolute drift
between repeated lazy window medians. Workers also had to beat new inline.
Require equal exposure, assignments and edits, pooled calls, closure calls,
partial outcomes and arrivals within 10%, arrival p95 within five ticks and
exact scripted parity. Reject repeated losses above 3 ms p95, 10% process
or interval CPU or 5% allocation. Three JVMs support a direction and range,
not a precise confidence interval.

Each JVM reset the same two groups of 20 villagers, 64 blocks apart. The
player remained nearby. Gates changed every 50 ticks. Exclude window zero
as cold but keep it in the CSV. Pool ten closure ticks per repeated mode per
JVM after 120 warm-up ticks per window. The old zero-worker demand-only path
(`apply0`) beat warmed off and whole-table memo on pooled closure owner CPU.
Positive differences favor the new path. All numbers here are ms/closure.

| JVM | Lazy | Seam inline | Four workers | Lazy minus inline | Inline minus workers |
|---|---:|---:|---:|---:|---:|
| A | 48.009 | 41.528 | 43.094 | +6.481 | −1.567 |
| B | 65.027 | 42.502 | 50.765 | +22.525 | −8.264 |
| C | 50.863 | 63.128 | 68.395 | −12.265 | −5.268 |

Median inline gain **6.481 ms**, versus **17.758 ms** drift. Workers lost
**5.268 ms** at the median. Pooled closure wall medians were 56.79, 48.26
and 54.44 ms. Walker CPU per closure request was 1.178, 1.083 and 1.234 ms.

Each column below represents 3,000 measured ticks, 119,760 active villager
ticks and 2,400 assigned goals. Percentiles use pooled ticks, not averages of
percentiles. No scheduled travel. The p99.9 estimate rests on a few ticks.

| Metric | Lazy | Seam inline | Four workers |
|---|---:|---:|---:|
| Closure calls / partial | 923 / 897 | 901 / 881 | 893 / 876 |
| Calls / reachable / partial / missing | 3005 / 1310 / 1017 / 678 | 2907 / 1307 / 973 / 627 | 2880 / 1321 / 973 / 586 |
| Arrived / replaced / unfinished | 187 / 1973 / 240 | 194 / 1966 / 240 | 202 / 1959 / 239 |
| Arrival p95, ticks | 30 | 31 | 31 |
| Requests per tick / second | 1.002 / 20.07 | 0.969 / 19.45 | 0.960 / 19.24 |
| Arrivals per tick / second | .062 / 1.25 | .065 / 1.30 | .067 / 1.35 |
| Walker CPU ms/tick / ms per arrival | .480 / 7.70 | .416 / 6.43 | .476 / 7.07 |
| Owner CPU ms/tick / interval owner | 10.102 / 11.721 | 10.412 / 12.009 | 10.488 / 12.111 |
| Process CPU ms/tick / owner KiB/tick | 185.34 / 2329 | 164.81 / 2334 | 174.85 / 2340 |
| Sampled heap peak MiB / GC ms total | 11756 / 461 | 11813 / 211 | 11862 / 399 |
| Mean MSPT / TPS | 10.84 / 20.03 | 11.84 / 20.07 | 11.59 / 20.05 |
| p50 / p95 / p99 MSPT | 8.48 / 21.56 / 58.78 | 8.93 / 26.17 / 59.77 | 8.90 / 24.05 / 55.38 |
| p99.9 / max MSPT | 123.97 / 138.98 | 150.84 / 301.90 | 117.53 / 169.09 |
| Above 50 / 100 ms | 39 / 7 | 44 / 12 | 39 / 9 |

Inline missed the 25 ms p95 target. All modes missed the zero-spikes target.
Four, five and three of their respective >100 ms ticks had **no** tracked
walker request. The 301.90 ms tick had 34 calls and 110.31 ms owner CPU.
The 169.09 ms tick had 52 calls but only 11.23 ms owner CPU. Neither number
identifies the cause of time off CPU. The workload forces frequent goal
replacement. Completion ratios are low and cannot stand in for a normal town.

The four-worker path finished 784 jobs (705 consumed, 655 reused), replaced
242,497 scans and recorded 509 edit invalidations, 2,281 pending and two
late calls. Peak 36 reservations / 110,592 bytes of terrain payload, not
total JVM memory. Average window mean queue age 0.928 ms. Workers used
15.647 ms CPU total (14.208 used, 1.439 unused at export). Owner costs
included 72.323 ms validation and 13.110 ms copying. Even the entire measured
kernel averaged only 0.0052 ms/tick. More worker threads cannot remove
the owner checks.

## Controls and limits

All integrated runs use a hidden client. `Owner CPU` runs from the smoke
START probe after fixture reset through the LOWEST END handler. It includes
Chronos dispatch, not every Forge listener. Interval owner CPU spans
consecutive starts except the first sample, including work between ticks.
The game's `tickTimes` covers START through tallying **before** Forge END.
Neither wall time nor process CPU is a substitute for owner CPU. Process
totals include rendering, background mods, generation, GC and the compiler.
Heap peaks are samples, not retained-size measurements. GC is elapsed JVM
collector time observed inside the probe. It misses pauses outside it.

- `fast-native` used the pre-ground runtime and the same smoke jar. Across
  1,500 warmed ticks: 109 arrivals, 14.179 ms owner CPU, 15.668 ms interval
  owner, 0.912 ms walker CPU per tick, p95 52.59 ms and 19 ticks over 100 ms.
  A separate JVM with a different runtime and load is not a paired speedup.
- `fast-limited`, 32 walkers in one area and four processors visible to the
  JVM, exercised zero, one, two and four workers. The warmed windows had
  4 to 24 arrivals. Pack unit tests briefly overlapped this run. `fast-edited`
  used two groups of 20 and slower gate changes, with 1 to 17 arrivals per
  warmed window. Neither run supports ranking by worker count.
- `fast-overhead` used two warmed 400-tick windows each of off, observe and
  four-worker shadow, with span capture disabled. Owner CPU averaged 8.53,
  10.20 and 9.80 ms/tick. Walker CPU was 0.556, 0.915 and 0.777 ms/tick.
  Arrivals differed (40, 43, 57). Treat these as costs under observation,
  not a constant overhead to subtract. Never pool the full proof captures
  with timings.

### Travel and interactions

`fast-travel` failed in the loading overlay before a world opened. The fresh
`fast-mixed` retry saved and exited normally. Each 680-tick window included
four trips, four attacks, 60 smelts and 12 successful menu opens. The player
was near a village for 640 ticks. Discard the cold window for comparison:
12,372 active villager ticks instead of 16,296. Even warmed, arrivals differ
too much to rank modes. Keep all five scheduled ticks in the raw totals.

| Warm window | Arrivals | Menu p95 ms | All p95 / max ms | Unscheduled p95 / max ms | >100 ms all / unscheduled |
|---|---:|---:|---:|---:|---:|
| Lazy | 9 | 54.64 | 15.69 / 4091 | 15.48 / 54.05 | 5 / 0 |
| Four workers | 11 | 52.17 | 12.20 / 2914 | 11.97 / 51.26 | 5 / 0 |
| Seam inline | 15 | 77.98 | 40.97 / 12595 | 38.61 / 216.76 | 9 / 4 |
| Off | 7 | 52.66 | 12.58 / 3210 | 12.32 / 93.95 | 5 / 0 |

Three of the four unscheduled spikes in the inline window had no tracked
walker calls. The longest used 21.9 ms of owner CPU with no recorded GC.
Two requests used 1.6 ms CPU in the fourth. Generation can outlive the
scheduled request. These observations do not identify what delayed the owner.

### Retention and lifecycle

`fast-soak` ran 6,000 measured ticks with four walkers and no scripted
retargeting. The two four-worker windows had nine total requests, at most one
held job and a pooled p95 of 6.52 ms. A 157.11 ms tick had no walker calls
and 103.9 ms owner CPU. Heap samples after requesting GC ranged from 9,605 to
11,754 MiB across all six windows. A request does not guarantee collection.
The final worker window still held a 3,072-byte reservation at export. The
client then disconnected and reopened the world. The fixture checked for
disabled sites and surviving Chronos threads, and both saves completed.

`fast-legacy` passed 495 rows per candidate, 80 applied worker orders and
38 overlapping pairs with four workers, including the disconnect check.
The minimal dedicated run matched 495 rows with 82 orders and 65 pairs.
The saved smoker checkpoint matched after restart with Chronos off. Across
a resource reload, `apply4` and `burst4` served 224 and 232 real searches;
the latter served 1,390 calls with nine same-tick jobs. The filtered dedicated
pack (625 loaded entries) matched 339 scripted route rows in each of seven
non-native modes. These are correctness and shutdown checks, not timings.

## Villager POI queries

The [owner-only index](CHRONOS_PORTING.md#skip-proven-empty-poi-columns)
skips the vertical walk through a column only after seeing every section
already loaded and explicitly absent. The pack has 68 vertical sections.
One normal radius-48 query visits 81 columns, so up to 5,508 section probes
can disappear without caching a ticket, job list, predicate or route.
The owner already has the answer at demand. Sending an 8 KiB table of keys
to a worker would still require the owner to prove residency and freshness.
There is no POI worker, queue, prediction, copied world or deferred mutation.

### What the final build checked

`known-live` emitted the six proof windows, then ran out of Java heap in
Voxy's `SoftwareRasterizer.samplerBuffer` when opening the second world.
We terminated that isolated client (exit 143). Do not count it as a pass.
`known-live-retry` changed only the heap cap and output path. Both worlds
saved, the second ran 60 ticks with all sites off, and the process exited 0.
The running jar hashes matched. The debug log showed the three Chronos
production mixins and the smoke probe on the targeted classes. A different
transformation set needs a new review of the read and write paths.

With six composters per area, 1,350 natural shadow collections returned
55 records. Shadow rechecked 102,415 hits in 109,350 columns and still ran
native. Apply skipped 102,406 of 109,350 columns in 1,350 collections with
69 records. Combined with ground, 1,342 collections returned 70 records.
No unsafe, truncated or worker-attributed POI results. The seven scripted
collections per mode matched the native callback sequence and ordered
results. The test also threw through the collector, checked exception
identity and ran the next query, and observed two shadow invalidations and
one apply invalidation. This is a separate check from natural AI totals.
`known-mini` repeated the replay in 24 sections and requested a mid-window
resource reload. Shadow returned 72 records in 1,328 collections, apply 68
in 1,331. Unit tests cover missing sections, negative coordinates, slot
collisions, independent columns, non-owner writes and a missed invalidation.

### First implementation: promising, not conclusive

`poi-proof` checked 117,179 shadow hits and replaced 116,610 empty walks
in apply. Seven replay collections per mode matched native including a new
record, ticket consumption and release, replacement, ordered callbacks and
ties. The natural queries returned **no matches**. This was a real cost of
unsuccessful job searches, not evidence that a villager claimed a job.

In [pilot launches A–C](chronos-poi-pilot.csv) the two-village shuttle used
two cold off windows, then four 300-tick windows per mode in mirrored
triples. Each had 120 warm-up ticks. `lazy` included POI observation on top
of Phase 2 navigation. `indexed` used the same navigation with POI apply.
Each mode ran 3,600 measured ticks, 143,520 active villager ticks, 2,880
assignments and 120 edits. The player was nearby throughout. No travel.

| Pilot | Off | Lazy + observe | Indexed |
|---|---:|---:|---:|
| Owner / interval CPU ms per tick | 6.514 / 8.010 | 6.406 / 7.927 | 5.617 / 7.109 |
| Collection count / CPU µs each | unavailable | 14,920 / 180.97 | 14,918 / 9.13 |
| Path calls / partial / arrived | 3581 / 1175 / 245 | 3522 / 1188 / 223 | 3521 / 1133 / 252 |
| Process CPU ms / owner KiB per tick | 123.32 / 2299 | 132.51 / 2318 | 125.96 / 2090 |
| p95 / p99 / max ms | 7.48 / 30.87 / 62.42 | 7.95 / 28.50 / 136.07 | 6.52 / 29.23 / 100.82 |
| Ticks >50 / >100 ms | 15 / 0 | 4 / 2 | 3 / 1 |

Collection cost fell from 0.750 to 0.038 ms/tick. Median paired owner
savings were 0.943 vs off (0.582 drift), 0.787 vs lazy (0.628 drift).
But 252 vs 223 arrivals exceeded the 10% tolerance. Keep these results
separate. The 100.82 ms indexed tick had zero walker requests, 6.3 ms owner
CPU and no measured GC. It still counts as a reliability miss.

The last part of pilot C may overlap another client launch. That JVM was
active during `poi-mixed` and `poi-idle` and exited at 02:20:48 EST, before
confirmation A. In mixed travel the indexed window returned 330 records
in 1,668 collections. Its longest scheduled tick took 5,661 ms. An
unscheduled 142 ms tick had no walker calls and 19 ms owner CPU. Arrivals
ranged from 4 to 14 across warmed modes. With no walkers, `poi-idle` had
no eligible queries but apply cost 5.41 vs 4.27 ms/tick off. Neither result
isolates the optimization. Both are in the [control windows](chronos-burst-controls.csv).

### Confirmation design

The final implementation wraps one stream mapper only while indexing,
instead of intercepting each column while disabled. A separate smoke probe
counts completed collections, returned records and CPU for the tracked
walkers even in off. No production POI observation in the ground baseline.
The smoke timer sits inside the production interval when both run. Never
add the timings. The server tick includes both probes and any setup outside
the terminal collection. Timed windows disable span capture, not counters.

Before building this revision we fixed six new independent launches to
reduce arrival noise. D/E/F exchange the halves of A/B/C. Use every warmed
window. Require a median paired whole-tick owner saving of at least **0.5
ms/tick** against both off and Phase 2 lazy, positive in every launch, above
the corresponding median control drift, with interval CPU corroboration.
Drift is the absolute difference of the two half means within one launch.
Use the same gameplay and regression limits as navigation, also checking
completed POI queries and matches. Report the range, not a cross-build pool.

### Empty searches: lower CPU, failed confirmation

[All 84 windows](chronos-poi-blocks.csv) include both cold controls. The
table uses the 72 warmed windows, 7,200 ticks per mode, 287,040 active
villager ticks, 5,760 assignments and 240 edits per mode. No removals or
scheduled travel. Each row below compares the means of four windows per
mode within one JVM. Positive means less owner CPU with the index.

| JVM | Off minus indexed, ms/tick | Off drift | Ground minus indexed | Ground drift |
|---|---:|---:|---:|---:|
| A | 0.977 | 0.833 | 0.847 | 1.006 |
| B | 1.377 | 1.042 | 1.393 | 1.772 |
| C | 2.182 | 2.873 | 1.267 | 1.489 |
| D | 0.884 | 2.448 | 2.317 | 1.877 |
| E | 1.070 | 0.863 | 0.705 | 0.889 |
| F | 2.295 | 5.194 | 1.205 | 3.914 |
| Median | 1.223 | 1.745 | 1.236 | 1.630 |

| Pooled metric | Off | Ground | Indexed |
|---|---:|---:|---:|
| Owner / interval CPU ms/tick | 7.738 / 9.293 | 7.563 / 9.128 | 6.274 / 7.805 |
| Process CPU ms / owner KiB per tick | 129.72 / 2283 | 134.00 / 2288 | 131.54 / 2073 |
| Peak heap MiB / GC ms total | 10976 / 406 | 10989 / 287 | 10977 / 390 |
| Completed queries / records | 29852 / 0 | 29811 / 0 | 29826 / 0 |
| Query CPU ms/tick / µs per query | 1.008 / 243.11 | .989 / 238.96 | .036 / 8.58 |
| Closure calls / partial | 2249 / 2224 | 2233 / 2214 | 2233 / 2207 |
| Calls / reachable / partial / missing | 7130 / 2661 / 2417 / 2052 | 6985 / 2559 / 2380 / 2046 | 7062 / 2621 / 2373 / 2068 |
| Arrived / replaced / unfinished | 413 / 4388 / 959 | 372 / 4428 / 960 | 412 / 4389 / 959 |
| Arrival p95 ticks | 31 | 31 | 30 |
| Calls per tick / second | .990 / 19.83 | .970 / 19.43 | .981 / 19.65 |
| Arrivals per tick / second | .057 / 1.15 | .052 / 1.03 | .057 / 1.15 |
| Mean MSPT / TPS | 7.48 / 20.03 | 7.24 / 20.03 | 6.04 / 20.03 |
| p50 / p95 / p99 MSPT | 6.01 / 12.61 / 41.49 | 6.11 / 12.47 / 30.88 | 5.09 / 9.22 / 31.42 |
| p99.9 / max MSPT | 89.35 / 149.17 | 56.87 / 150.51 | 66.96 / 130.11 |
| Above 50 / 100 ms | 44 / 4 | 13 / 1 | 15 / 4 |

The index skipped 2,412,427 of 2,415,906 columns. The wider production
interval cost 0.051 CPU ms/tick. No jobs ran. All six owner and interval
differences favored indexed, but median drift exceeded both differences.
Arrivals differed by 10.75% vs ground. Process CPU rose by more than 10%
vs off in B and D, despite the small pooled change. The four indexed
ticks over 100 ms had no tracked path calls, 5.4 to 8.6 ms owner CPU and
no recorded GC. The worst ground tick had 26 calls using 110.8 ms CPU.
The p95 target held, the spike target did not. A cheaper collection is real;
this run does not establish a net win under the declared rule.

### Final build controls

See [all control windows](chronos-burst-controls.csv), including cold starts.
The protocols differ. Do not average them together.

- Idle, four warmed windows each (1,200 ticks/mode): off vs apply owner
  4.433 vs 4.055 ms/tick, interval 6.260 vs 5.836, process 108.53 vs
  103.95, allocation 784 vs 783 KiB/tick, p95 5.31 vs 4.75 ms. No ticks
  over 50 ms. There were no queries to accelerate. The difference is noise.
- Four processors visible, one stable area, 32 villagers: two 400-tick
  windows per mode. Lazy with observation vs indexed took 7.27 vs 6.11 ms
  owner CPU/tick, 0.656 vs 0.034 ms tracked query CPU/tick, 22 vs 24
  arrivals, p95 8.99 vs 7.08 ms. Repeated lazy owner costs alone fell from
  8.11 to 6.44. The separate final apply-only window had 20 arrivals.
  Heap after GC requests ranged from 9,649 to 13,468 MiB. Reopen passed.
- Mixed: each warm window had 16,296 active villager ticks, four trips,
  four attacks, 60 smelts, 12 menu opens and five scheduled ticks. The
  first off window had only 11,816 active ticks and an unscheduled 105 ms
  tick. All four warm windows had three spikes over 100 ms, all scheduled.
  Indexed completed 1,658 POI queries with 330 records for 0.067 CPU
  ms/tick vs ground 1,677 with 335 for 0.703. Whole-tick CPU did not beat
  the final off window. The single windows and 5 to 11 arrivals do not
  support a mixed-workload speedup or a menu-latency claim.

| Warm mixed window | Owner CPU ms/tick | Arrived | Menu p95 ms | All p95 / max ms | Unscheduled p95 / max ms |
|---|---:|---:|---:|---:|---:|
| Ground | 7.34 | 11 | 57.44 | 9.42 / 2913 | 8.96 / 53.24 |
| Indexed | 7.04 | 7 | 53.93 | 10.90 / 2525 | 10.23 / 50.44 |
| Apply POI only | 6.58 | 7 | 52.16 | 11.42 / 1432 | 10.70 / 50.01 |
| Off | 6.53 | 5 | 153.11 | 10.13 / 1491 | 9.42 / 50.75 |

`known-burst` passed 355 rows each in seven modes. The live four-worker
window used 73 products across 212 searches with 31 overlapping pairs and
17,700 same-tick calls. Minimal dedicated replay matched 495 rows per mode,
including 80 orders and 41 pairs at four workers. The checkpoint restarted
off. The reload test served 232 Phase 2 and 219 burst searches, including
2,987 same-tick uses. The 625-entry dedicated run matched 339 ordered rows
in each of seven modes. Hash, save and pass receipts are in the local lab.
The 711-entry `known-legacy` integrated regression matched all 495 rows
in each of five modes. One and four workers each served 81 orders, with
46 overlapping pairs at four. Both worlds saved. The second ran for 60
ticks with every Chronos site off and the client exited normally.

### Populated searches

In empty run A, even after two cold windows, off fell from 7.14 to 6.09 ms/tick.
The first half of B also cost much more than the second. Empty searches
never exercised a returned job site. To address both limits, keep the same
build and six orders, add six real composters per village and prime all
three modes before comparison. The original 600-tick attempt (`known-jobsA`)
stopped in the first cold off window: a walker had only 473 active ticks
at step 482. No window completed. We shortened the test to four complete gate
cycles (400 ticks). `known-townA` then stopped during the first off priming
window, at 377 active ticks out of 386. Neither attempt reached a candidate.

The player had moved off the stand in both crash reports. Horizontal
separation from the inactive villager exceeded the installed Does It Tick
limit of 64 blocks in each case. Being within 80 blocks of either village
was not enough. We don't know what moved the player. The revised smoke
fixture encloses the midpoint in glass and verifies the player's block
every step. No change to production, activation settings, simulation
distance, walker checks or the 400-tick orders. The earlier experiments
checked presence and actual villager activity, not the exact player block.

The [120 windows](chronos-poi-jobs.csv) include the two cold and six priming
windows per JVM (4,160 ticks including warm-up). As planned, exclude those
eight and use all 12 subsequent windows in each launch. Apply the same
decision rule, including the 10% limit for nonzero returned records. Do not
pool with the empty searches. A returned record does not mean a job was claimed.

Each row compares four 400-tick windows per mode. `ground` uses Phase 2
lazy navigation, `indexed` adds POI apply with no workers. Positive values
mean indexed used less server CPU. The last column shows how much natural
AI varied even when every villager received the same number of assignments.

| JVM | Off minus indexed, ms/tick | Off drift | Ground minus indexed | Ground drift | Arrivals off / ground / indexed |
|---|---:|---:|---:|---:|---:|
| A | 1.145 | 0.333 | 0.892 | 0.108 | 94 / 122 / 110 |
| B | 0.976 | 0.168 | 0.807 | 0.218 | 109 / 109 / 115 |
| C | 1.366 | 2.346 | 0.818 | 4.242 | 123 / 103 / 109 |
| D | 1.194 | 2.248 | 0.196 | 0.362 | 99 / 147 / 115 |
| E | 2.365 | 0.113 | 1.187 | 0.914 | 86 / 102 / 108 |
| F | 1.691 | 0.274 | 1.645 | 1.640 | 119 / 115 / 122 |
| Median saving / drift | **1.280** | **0.304** | **0.855** | **0.638** | — |

Both median savings exceeded 0.5 ms/tick and the corresponding median
drift. All six differences were positive on **both** clocks. Consecutive
server starts gave median interval savings of 1.293 vs off and 0.870 vs
ground. Indexed drift was 0.440. Ground savings ranged from 0.196 to 1.645;
in D the interval difference was only 0.035. C's drift dwarfs its saving.
Six blocks support a direction here, not a precise estimate for another
server. One-minute machine load averages at launch were 16.73, 8.88, 8.35,
15.94, 15.69 and 14.59. Other client activity was possible. No slow window
was dropped or adjusted for load.

Each mode had 9,600 ticks with the player present, 383,040 active villager
ticks, 7,680 assignments, 336 gate edits, zero removals and no scheduled
travel or generation. All six clients loaded 711 entries, verified the
expected production and smoke hashes, saved and exited normally.

| Pooled metric | Off | Ground | Indexed |
|---|---:|---:|---:|
| Owner / interval CPU ms/tick | 10.038 / 12.936 | 9.506 / 12.362 | 8.582 / 11.482 |
| Process CPU ms / owner KiB per tick | 155.12 / 2453 | 153.78 / 2471 | 158.63 / 2299 |
| Peak heap MiB / GC ms total | 11908 / 636 | 11394 / 581 | 11974 / 625 |
| Completed queries / records | 36009 / 1531 | 35881 / 1507 | 35948 / 1560 |
| Query CPU ms/tick / µs per query | 1.350 / 359.98 | 1.296 / 346.76 | 0.126 / 33.75 |
| Closure calls / partial | 2934 / 2863 | 2901 / 2826 | 2972 / 2872 |
| Calls / reachable / partial / missing | 13813 / 6157 / 4780 / 2876 | 13982 / 6401 / 4745 / 2836 | 14246 / 6419 / 4854 / 2973 |
| Arrived / replaced / unfinished | 630 / 6091 / 959 | 698 / 6022 / 960 | 679 / 6041 / 960 |
| Arrival p95 ticks | 44 | 42 | 42 |
| Calls per tick / second | 1.439 / 28.82 | 1.456 / 29.17 | 1.484 / 29.72 |
| Arrivals per tick / second | .066 / 1.31 | .073 / 1.46 | .071 / 1.42 |
| Walker CPU ms/tick / per arrival | 1.072 / 16.33 | .728 / 10.01 | .774 / 10.95 |
| Mean MSPT / TPS | 10.32 / 20.03 | 9.73 / 20.03 | 8.78 / 20.03 |
| p50 / p95 / p99 MSPT | 8.63 / 18.44 / 55.87 | 8.06 / 17.62 / 39.33 | 7.44 / 16.01 / 42.45 |
| p99.9 / max MSPT | 145.20 / 272.57 | 125.62 / 206.84 | 109.47 / 200.34 |
| Above 50 / 100 ms | 116 / 28 | 72 / 14 | 83 / 13 |

**What changed.** The index skipped 2,799,317 of 2,911,788 column walks.
There were no invalidations during these windows; gate edits change paths,
not workstations. The separate replay covers POI changes. The smoke probe
measured 1.170 ms/tick less collection CPU than ground. The wider production
timer recorded 0.145 CPU and 0.163 elapsed ms/tick in apply. These overlap.
No jobs were submitted, so queue age is inapplicable and used and wasted
worker CPU were zero. The improvement came from removing reads, not making
pathfinding cheaper. The ratios per arrival include unsuccessful requests.

**Work and costs.** Arrivals were 2.7% below ground and 7.8% above off.
Calls, closure calls, partials, completed queries and matches were within
10% of both controls, and arrival p95 was within two ticks. These are pooled
limits, not identical natural histories. D alone had 32 fewer arrivals than
ground. The scripted replay is the exact check. Lookup p95 was 0.167 µs in
all three modes, not a menu or network latency measurement. Process CPU was
3.2% above ground and 2.3% above off. F alone crossed the 10% limit vs off
(11.2%). No repeated regression crossed the declared bounds. Allocation fell
in every block, but sampled peak heap and GC time rose vs ground.

**Reliability.** All 24 warmed indexed windows met p95 ≤25 ms (worst 22.29).
Against ground, p99 worsened by 3.11 ms and 11 more ticks exceeded 50 ms.
There is no reliable spike reduction: **13 ticks exceeded 100 ms**, including
six in F. Five were gate closures. The worst (A, `12-indexed`, sample 250)
took 200.34 ms with 41.1 ms owner CPU, 29 path calls using 24.6 ms CPU and
no measured GC. Six spikes had no tracked path calls, including one in D
using 134.9 ms owner CPU. In F one call took 113.8 ms elapsed but only 2.2 ms
CPU, and another spike occurred on the first sample with 54 calls. The
timed probes cannot identify the remaining pauses. Do not attribute them
to POI, GC or another client without a matching trace.

**Decision:** keep the owner-only index available for opt-in trials in busy
villages. Do not enable it by default, extrapolate to ordinary mixed play,
or treat this as evidence for parallel entity ticks.

## Reproduction and provenance

December 16–17, 2026, local M4 Max, 128 GiB, macOS 27.2.1, Temurin
17.0.18, 2–12 GiB integrated heap except 20 GiB maximum for `known-live-retry`,
`known-legacy` and `known-limited`. The JVM saw 16 processors unless marked
limited. One-minute load averages at navigation A/B/C launch: 29.46, 14.45, 27.59.
No extrapolation to 36 cores. The integrated snapshot for the finalists was
pack `db5ec26cbbaa9c0fa00bb68ace0c64d379851298`, dedicated pack
`88f9e0125c0de30ef055726b4a5ea2eda647d4a9` for `fast-*` and
`cb795899dc66727d1b416f0c1a6c828e63c0b279` for `known-*`. The client registered 711 entries.
Each launch copied the same stopped seed-104729 save. `level.dat` SHA-256:
`9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`.

For a local trial follow the [POI commands](CHRONOS_LAB.md#villager-points-of-interest).
Use `/chronos off poi` to remove the index or `/chronos off` to stop all
sites. No saved state needs conversion and there is no work to replay.

Build with the [paired recipe](CHRONOS_LAB.md#run-a-paired-replay), then use
[same-tick demand](CHRONOS_LAB.md#same-tick-demand), [additional controls](CHRONOS_LAB.md#phase-3-navigation-controls)
and [dedicated checks](CHRONOS_LAB.md#ground-controls). The local raw root
is `/tmp/chronos3.Fi9fPc0a` (temporary, not distributed). For client launches
see `LABEL/run.json`, `LABEL/client.args` and `LABEL/minecraft/chronos-loaded.json`.
`fast-A`, `fast-B` and `fast-C` are the main CSV's A, B and C. Dedicated
`fast-{paired,restart,seed,reload,short}.path` files point to the actual
`lab.json`, console, loaded hashes and traces. `run.sh`, `series.sh`,
`calibration.sh`, `followup.sh`, `lifecycle.sh` and `profile.sh` record the
local invocations. Compare hashes from the running mod, not just filenames.

| Core source / launch | Production SHA-256 | Separate smoke SHA-256 |
|---|---|---|
| `ea3dbe92778dd9b1771b612ba6ee790a87bc3537` pre-ground 1.0.422 / fast-native | `6618d2e3ea82da66c48e03ad2df8afa7ba6f11c561c31a702a51c0b09dfaaa81` | same as fast-proof |
| Diagnostic pilot on 1.0.422 / attribution | `2cea70478abc4e0bf4d581aec66b29e835094ae0eae6318b0b1ba77fd9abc64f` | `1da7e55f21cf37dc9b644854cdc013b27dedd63f7c375b2cc45b98f6d907542a` |
| Diagnostic pilot before 1.0.423 rebase / shuttle | `b2500472a20d8f1f11c93a81c8f7597f10e3ca7c9caee2380967b38259f671e0` | `a2cffa4fc5ba9eedb853623a0404dde060ca64b3e5ba1a37118763ec8ab7a8ff` |
| `fc9926e8d96e38bb4ae6cabfad986e7643c82259` / burst-proof and calibration | `ef858371d6063eb2dc9a28254353901347a744bb1dce7b9b2b5917ca9c708744` | `3ccf190b732d6d1e738b98e875fd47334f37a19368884ffa9d132902246e156d` |
| `ea998ed852afdd1dcf158d8f0b6254dfab52cc26` 1.0.423 / fast-proof and fast-* except native | `076d56037a9ad7e684f075e02c11b3e8a0bbe802725c695b51cf980739aa9a00` | `c4b68704345ec88a2df3f0ff5c5ac0c66182a22d99bd1d5baf96480d2dc0e0e6` |
| fast + local `air.patch` / air-proof and air-trial | `b96ec14793da82acb31eb9c452c26d3694866f581bc5cbcd826d40e8adf580c2` | `98241cc49a09f885f8e6aa67d9b81f6b066ec807e8a53cb0c2c777aa7c6c6bdc` |
| fast + local `poi.patch` / poi-* | `eb707e2350532e6cd66276c955138f9437fde36eb52eb44a60a212b594e950c9` | `f813e88a2d5b1c7092e822b513b69bf2287d3f1ba1c87a950db105b76258c338` |
| `bc7b089491d9bff5eaeaf5e3e49157b8c1d1f171` 1.0.423 / known-* except stand | `fb969c1fcce3ceda752cede157ca1413747252a0123bae6d4058c1fdd3b11b08` | `d9de427744f9da06c992b58b4f1574f170949804967b5d4d831a953296292d69` |
| `5550e748f6d72ec88d40184be311ac2a2c6bb3b3` / known-stand* | same production jar | `ed99ec97ae9ab1c2a3281bccf22de0e8d28af8d9c292ca5c0424fa374a7d55da` |

The diagnostic code landed as `a6fc0ab913400575ab231f30d511394f60e09924`.
`air.patch` SHA-256 `a7bbcf6710cf32170cd5060471083bf074351663ec60149b69a9eea0663287b2`.
`poi.patch` SHA-256 `018ed9cd4f89d9d1cbd732e82255078b3bfd31827dff3f5b6f408aa699299ead`.
`poi.sh`, `confirm.sh`, `more.sh`, `controls.sh`, `finish.sh` and `jobs.sh`
record the local POI invocations. `known-{paired,restart,seed,reload,short,mini}.path`
locate the dedicated artifacts. `archive.py` joins window CSVs, `pool.py`
calculates pooled percentiles and `spikes.py` reads the per-tick smoke JSON.
For `fast-profile`, run the shuttle with `ticks=1600 warmup=120 capture=0 modes=off,off`.
The local 65-second execution-only recording (4 ms period) began eight
seconds into the second phase. Its SHA-256 is
`a3ad9f9ded8a24bde0d667827148dab7fd65a3c0dbf0141f6c72aedbb6eba2c3`.

```bash
export AURAM_BENCHMARKS=/tmp/chronos3.Fi9fPc0a/profile-root
performance/perf inventory
performance/perf ingest
performance/perf report shuttle --out "$AURAM_BENCHMARKS/../owner-report.md"
performance/perf info owner.jfr
performance/perf top owner.jfr --thread '^Server thread$' --by total --grep 'Poi|Acquire|SectionStorage|Village|Bed|Home'
performance/perf callers owner.jfr --thread '^Server thread$' --frame 'SectionStorage\.get$|Long2ObjectOpenHashMap\.get$' --depth 30
```
