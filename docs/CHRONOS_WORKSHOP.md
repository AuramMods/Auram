# Chronos Phase 4: machine reads and async computation

**Closed partial, December 19, 2026.** No new runs or rollout. The
[decision ledger](CHRONOS_DECISIONS.md#phase-4-closed_partial) separates
the scheduling proof from the performance result and supersedes trial
recommendations below. The [autosave sample](#natural-autosave-profile)
is a lead for attribution, not a recurring cost estimate.

**Decision: keep all Phase 4 sites opt-in.** The scheduler can now skip
actual list visits for [empty lit campfires](#sleep-and-wake-replay) and
[settled shulker boxes](#storage-rack-replay). It also skips [daylight
detectors between clock boundaries](#clocked-wakeups). The same scheduler
handles slot writes and lid events. [Removing a ticker](#removing-a-ticker) no
longer wakes the whole level. In the [mixed workshop](#mixed-scheduler-trial),
the combined zero-worker settings saved a median .236 ms of server CPU
per tick across three dense runs. Control drift was .102 ms/t. The same
settings saved only .010 ms/t in [one small workshop](#small-workshop-control),
inside control drift. That comparison changed seven settings at once. The
[separate sleep trial](#what-does-sleep-alone-save) holds the other six fixed.
With [a nearby observer and the scheduler](#nearby-player-and-sleeping-machines),
the small workshop skipped 21,072 visits per launch without a measurable CPU win.
In a [real menu replay](#opening-a-sleeping-box), a sleeping box woke on
each open and close while the hopper across the chunk border kept feeding it.
The [chunk breakdown](#where-the-skipped-visits-went) accounts for all 6,754
server skips in each traced window, including seven outside the workshop and menu.
No worker ticked a machine. [Sharing an inactive chunk decision](#sharing-a-chunk-decision)
removed most repeated checks in the dense replay but did not save CPU.
The [membership experiment](#remembering-group-membership) also avoids
walking every binding. With 3,456 machines it saved .515 ms/t in one
inactive run but cost .214 ms/t in the active control. [Returning to normal
iteration](#when-to-stop-grouping) on active passes did not resolve that
risk. Neither experiment skips a productive turn.

The earlier [bound dispatch replay](#bound-dispatch-replay)
removed 7,570 actual calls inside 13,440 wrapper visits. It did not
remove list visits or schedule live machines on workers. The [idle body replay](#idle-body-replay)
avoided 9,808 native bodies but still made all 13,440 visits. It did not
establish a repeatable speedup. The [warmed workshop](#preconditioned-workshop)
allocated about 1 MiB less per server tick. [Short switchbacks](#workshop-switchbacks)
saved a median .208 ms/t against the faster of off and prior, but the
margin depends on the control. A [longer repeat](#lower-load-repeat)
saved CPU in two launches but lost in the third. The [larger storage trial](#storage-repeats)
cut allocation by 2 MiB/t but lost owner CPU in two of three launches.
With [one nearby player](#nearby-player-switchbacks), the ordinary workshop
saved a median .063 ms/t, below the .10 ms/t threshold, and lost in one JVM.
[Moving between bases](#moving-player-and-furnace-menus) and opening furnace
menus with no competing client gave a median loss of .127 ms/t, within
the .177 ms/t control drift. All 264 requests opened the expected menu.
The [blocked barrel experiment](#blocked-barrel-scan) stays in the smoke jar.
It changes how the server walks slots, never whether it checks a barrel.
[One worker](#moving-sensor-decision)
replaced real villager sorts without waiting and saved no measurable CPU.
The [one-slot replay](#who-gets-the-last-slot) shows nearby requests getting
capacity before distant ones. The distant villagers still acted on time.
The [mixed replay](#live-work-versus-forecasts) shows why completed cooking
comparisons must give back their slots before the next admission decision.
Under [repeated budget losses](#repeated-budget-losses), a distant chunk can
now win a slot even if a nearer chunk keeps asking for it.
[One cached terrain table](#one-table-and-one-slot) could prevent either
chunk from getting a slot. Enabling workers no longer selects that cache.
The [explorer map trial](#explorer-map-previews) measures a different cost:
creating a new preview, not maintaining an existing map or ticking machines.
Sharing calculations inline cut owner CPU from 6.13 to 2.60 ms per preview
in the contended trial. One worker did not consistently improve on that.
In a [lower-load repeat](#preview-repeat), one worker saved a median
.470 ms per preview against inline and reduced full-tick p95 by .360 ms.
That required two new previews per second. It says little about normal play.
The [held map survey](#held-map-survey) found a cheaper inline calculation
while carrying a map, but no repeatable benefit from dispatching it.
Use `/chronos off` to turn everything off. No existing Phase 3 site needs
these experiments enabled.

## First machine trial, December 17, 2026

**Keep both sites off by default.** On the first mixed stress test they
removed allocations but did not reduce net server CPU reliably. No ticker was
skipped. The previous [Phase 3 result](CHRONOS_BURSTS.md) concerns villager
job searches, not these machines. No pack or mod release is part of this test.

Use `/chronos apply pickup` and `/chronos apply bottles` separately. Global
apply does not opt in. `/chronos off` discards the session. See the
[porting notes](CHRONOS_PORTING.md#remove-a-repeated-read-first) for the
exact native boundaries. Neither site dispatches jobs. Box decomposition is
constant and a three-bit comparison is too small to queue. The costly remaining
parts include live world queries, Forge capabilities, recipe calls and callbacks.

The [workshop replay](CHRONOS_LAB.md#mixed-workshop-replay) first matched two
native windows. At 64 stations per row the exploratory census measured about
70 ms blocked, 46 ms open, 73 ms smoking and 30 ms brewing **per 420 ticks**,
including hooks. This ranks bodies, not recoverable time. Installed bytecode
showed Adapt, Bewitchment and Cubism in the hopper path and Adapt, Deep Aether
and Extra Alchemy around brewing. Keep their behavior. The actual recipe made
awkward potions. Do not assume iron resolves to a vanilla smelt in this pack.

`proof-parity` matched 15,120 station observations per window and 411 control
rows across off, shadow, apply0 and off. Four copies of each row transferred
8 dropped items, 16 after unlocking, 8 after freeing blocked slots and 212
through the feeding row. They completed 4 brews and 16 smelts. Apply reused
shape decomposition 3,444 times with empty results and 8 with hits. The stands
reused 5,020 arrays and made 20 cold or changed reads. These counts exclude
ambient machines and the separate interruption replay. That replay observed
one pre-event, cancellation, a post-event and the changed bottle on the same
call. Its timings overlap the next launch and are not used for performance.

## Synchronized stress run

Two areas, 128 copies per row (2,304 stations), 100 warm-up and 420 measured
ticks per window. No villagers, extra machines, probes of sensor timers,
capture, census or replay. Fresh dedicated JVM per launch, same stopped
`native4` world. Each launch began with a discarded cold off window. Remaining
pairs, N = off, A = apply0: `NA AN NA`, `AN NA AN`, `NA AN AN`. All windows
delivered 512 open, 1,024 unlocked, 512 unblocked and 13,568 feeding transfers,
256 brews and 1,024 smelts. `--csv RUN` shows counts and timers. Only newer
captures include a separate warm-up baseline for calculating measured rates.

| 3,780 ticks each | Owner CPU ms/t | Interval process CPU ms/t | Owner KiB/t | Peak heap MiB | GC ms | Full tick mean / p50 / p95 / p99 / p99.9 / max ms | >50 / >100 | TPS | Read p95 µs |
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|
| Off | 4.236 | 11.032 | 3,883 | 9,590 | 50 | 4.24 / 3.31 / 5.56 / 11.61 / 123.30 / 141.02 | 27 / 15 | 20.00 | 10.88 |
| Apply0 | 4.349 | 11.005 | 3,264 | 9,694 | 36 | 4.33 / 3.41 / 5.59 / 11.82 / 110.46 / 128.13 | 27 / 15 | 20.00 | 11.17 |

Mean owner savings by launch: +0.091, −0.195, −0.235 ms/tick. The predeclared
criterion is a median saving above both 0.10 ms/tick and matched absolute
off/off drift with a consistent direction over three launches. The warmed
uncontaminated `noise` windows were 4.172, 4.123, 4.193 and 4.197 ms/tick;
the last 4.744 window overlapped compilation. Both arms meet p95 ≤25 ms but
miss the 100 ms target. Of 30 spikes, 15 coincided with reconstruction and
15 with mass redstone changes, item spawns and inventory edits at ticks 24/64.
The full tick includes setup, the owner probe starts after it. Neither
removing spikes from the report nor treating 20 TPS as a speedup is valid.

## Provenance

M4 Max, 16 processors, 128 GiB, Temurin 17.0.18, `-Xms2G -Xmx12G`, Forge
47.4.10, Minecraft 1.20.1, 625 loaded entries, seed 104729, pack build 2083
at `894f7d9d8a1e3168397f8c8107f70781b43d96ea`. Raw paths are in
`/private/tmp/chronos4.0CLObWOx/{native4,census,transforms,noise,flags-A,flags-B,flags-C,proof-parity}.path`.
Use `lab.json`, `chronos-loaded.json`, `*-ticks.json`, `*-workshop.json` and
`*-trace.json` there. `run.sh`, `bench.sh`, `score.py` and `*.bytecode` are
local helpers and transformed code. Rebuild as in the lab; check loaded hashes.

| Core source / trial | Production SHA-256 | Smoke SHA-256 |
|---|---|---|
| `c13bad2c6b745511db84956dbf4a6c32cdde18ab` native4 / noise | `e85bc4a607150d14e092885147fd61a931daf47990836adc5455814d0d8b74c9` | `f7cb633a07fc86926a56104167038e1a73e8a92cae716fb2ed1a1b627ae72425` |
| flags A/B/C pilot before shadow shutoff and interruption fixture | `91bd2f95458981c71e8f1cf007629fb973a3029ac1cd6f7dba2ac75df5c7eba5` | `10c8caf98e576f94f1ee700cc066262d30de9aff22dda16c67df007bc6a33a25` |
| `772eddf760b2411bd5cda004e16384204b86db19` proof-parity | `1753959a5c2e384d37a912795c96b48a14e8a74c7e61b1f7c4db8df20d3da7f9` | `95d98d73b7b9bdf1ce88a7b716507a60a6d957d914d2d51611782caed37aa81f` |

## Isolated family timings

The [matrix](chronos-workshop-matrix.csv) keeps all four dedicated launches.
Compare A, B and D using the [mirrored orders](CHRONOS_LAB.md#mirrored-timing-trials).
C had a misplaced control. The scorer rejected its order, so D repeated the
intended order. Each started with the same stopped `native4` world. Core
`24bc7d0cdabc38eafc2f0a76f791a2a5fc1d2b69`, production SHA-256
`37bde44cabfae3aadd6c5cbe55e294550afe5a27efcd3524a2dd69ffc8543755`, smoke
`9098489144e6ea8e43bc1e17b452de0b1219767e5b300e226f5ebeaf085e2204`.
Pack A/B `a324825effd930ef27e86b7afaedca9ab5cf077e`, exploratory C
`176e9da6c2eabf4042e26ae8c24e3f601c55531a`, D
`2ec2c59336501ef8ebbc2c5658d18d6d6dd97fca`. The dedicated jar maps matched
exactly. See `matrix-{A,B,C,D}.path`, `matrix.sh` and `matrix-final.json`.

The same 2,304 stations stayed in place across the warm-up boundary, with
changes staggered over 32 ticks. Each window delivered 512 open, 960 unlocked,
512 unblocked and 16,384 feeding transfers, 256 brews and 1,280 smelts,
**including** 100 warm-up ticks. These launches took 5,720 fixture ticks each,
above the lab's recommended margin for LimitedChunks. The last windows still
matched. Use the shorter preconditioned protocol for new tests.

| 2,520 ticks each | Owner / elapsed / process ms/t | KiB/t | Peak MiB | GC ms | Full mean / p50 / p95 / p99 / p99.9 / max ms | >50 / >100 | TPS | Read p95 µs |
|---|---|---:|---:|---:|---|---:|---:|---:|
| Off | 3.903 / 3.914 / 8.636 | 4,078 | 10,354 | 16 | 3.69 / 3.04 / 7.56 / 9.35 / 12.60 / 14.04 | 0 / 0 | 20.00 | 8.63 |
| Pickup | 3.816 / 3.829 / 10.213 | 3,431 | 9,973 | 24 | 3.61 / 2.91 / 7.40 / 9.43 / 15.34 / 17.08 | 0 / 0 | 20.00 | 8.42 |
| Bottles | 3.885 / 3.899 / 8.446 | 4,075 | 9,553 | 34 | 3.68 / 3.02 / 7.13 / 9.01 / 11.90 / 19.46 | 0 / 0 | 20.00 | 8.63 |
| Both | 4.065 / 4.079 / 9.155 | 3,433 | 9,543 | 12 | 3.85 / 3.15 / 7.70 / 9.53 / 12.88 / 15.04 | 0 / 0 | 20.00 | 9.38 |

Pickup saved +0.183, +0.426 and −0.348 owner ms/tick. Bottles saved +0.274,
−0.094 and −0.126. Both together cost 0.153, 0.243 and 0.090 extra. Median
control drift was 0.377. Pickup removed about 646 KiB/tick of allocation
but process CPU rose from 8.75 to 12.38 ms/t in B and 7.94 to 10.21 in D.
Neither family met the CPU criterion. Do not count spreading out fixture
edits as a production improvement.

## First offload: moving item sensors

The expensive machine branches still invoked live hooks. Instead, the first
worker trial used a real villager's next item sort. Follow the [lab command](CHRONOS_LAB.md#moving-item-sensors).
The no-player dedicated pilot failed the active-walker assertion. The first
integrated pilot spent 304 of 405 sampled server stacks inside `ItemEntity.tick`
(`walk.jfr`), including collision queries. A denser launch was stopped before
measurement. Spreading drops reduced that interference but did not remove it.

The integrated `scatter-proof/minecraft` run (712 loaded entries) used the same
Mac and Java, pack `a324825effd930ef27e86b7afaedca9ab5cf077e`, Core
`24bc7d0cdabc38eafc2f0a76f791a2a5fc1d2b69` before adding the workshop-only
mode selector. Loaded production SHA-256 `29c9c8015926ad566d361476cb9ffd4ad83a20f3566699bda3754931fe08fa48`,
smoke `54d4f6a70f82338beea1c883a2c74468a12ef47b560e9cd0f95fe206094585f9`.
Raw files and `scatter.csv` are under the same local root as the workshop runs.
Reopening the world ran 60 ticks with Chronos off.

All 600 shadow calls matched, including 208 worker proposals. With one worker,
192 of 601 calls used a ready sort, 227 reused an unchanged order, 120 had
stale lists, 61 were cold and one was off schedule. Two and four workers
supplied 220 and 236 orders with 64 and 107 overlapping cross-chunk pairs.
No scripted sensor calls contributed. One worker spent 11.83 ms of CPU in
kernels over 200 ticks, 2.72 ms unused. Inline kernel time fell from 15.15 to
7.06 ms per window, but preparation rose from 1.84 to 4.38 ms. Traced sort
elapsed time was 158 µs/call in both modes. Owner CPU moved from 33.18 to
33.98 ms/t, full p95 from 46.51 to 40.64 ms and max from 146.2 to 152.6 ms.
Both missed the tail targets. Arrivals differed (5 vs 4 of 240 assignments),
and startup and other JVM activity overlapped parts of the run. This proves
consumption, not a speedup or equivalent village progress across runs.

## Second offload: shared coordinates and grouped dispatch

`cloud-proof/minecraft` used the same 60-walker, 768-drop fixture with refreshed
coordinates and groups of up to four orders. [The porting guide](CHRONOS_PORTING.md#find-the-working-examples)
describes the validation. All 600 shadow calls matched, including 344 worker
answers. One worker supplied 327 of 601 live orders (332 prepared, 81 multi-order
batches, six stale). Two and four supplied 361 and 362 orders, with 134 and 158
cross-chunk overlapping pairs. The world reopened with all sites off. This is a
traced correctness run, not a timing comparison: arrivals varied from 2 to 25.
The one-worker kernels cost 13.509 ms over 200 ticks, including 0.219 ms unused.
Preparation cost 6.760 ms on the owner. Even eliminating the entire worker
kernel cost would amount to only 0.068 ms/tick on this input at worker speed.

Pack `2ec2c59336501ef8ebbc2c5658d18d6d6dd97fca`, Core
`4089c1cfcac42189b71bc80e2d46d98625537840`, 712 loaded entries, production
`a6f627f7a776b107752cedd2edb28d71368734c57092eedb32ea17e90f9e0331`, smoke
`fd53893d5aba2767a57af9cf123d8aa39d7295a43979dc5a3a2e62cf0474d278`.
The isolated client copies the stopped `auram-world-startup-smoke` seed from
`/tmp/chronos2/client-seed/minecraft/saves`. See [timed trials](CHRONOS_LAB.md#mirrored-timing-trials).

### Moving sensor decision

**Leave forage off.** The worker replaced real sorts but did not buy tick
headroom. Against the same algorithm inline, one worker cost an extra 0.050,
0.100 and 0.011 ms/tick in three independent integrated JVMs. Median absolute
inline/inline drift was 0.197 ms/tick. Two workers saved −0.494, +0.982 and
−0.782 ms/tick. Four saved +0.510, +0.546 and −0.278. Neither result repeated.
The small pooled p95 differences do not establish a tail win.

The [42 original windows](chronos-forage.csv) include cold starts, mirrors and
middle controls. Times are milliseconds except `readP95us`. `owner` is server
thread CPU, `elapsed` is elapsed time between the smoke probes, `process` is
whole JVM CPU between tick starts including the client. Allocation is owner
KiB/tick, peak is used heap MiB, GC is cumulative JVM pause-counter time, and
operation costs are totals per window. The full tick is Minecraft's timer.
Use the [integrated orders](CHRONOS_LAB.md#mirrored-timing-trials) with 32
walkers, 512 drops, 120 warm-up and 320 measured ticks. `cloud-A/B/C` used
the same hashes as `cloud-proof`, build 2083, save `level.dat` SHA-256
`9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`.
`confirm.sh`, `cloud-series.log`, `cloud-final.json`, `compact.py`, and the
`cloud-*/minecraft` directories are under the local root in Provenance.
The follow-up build ran during B startup, not measurement. A perfkit ingest
ran during C startup. No competing client was observed at launch.

| Arm | Owner / elapsed / process ms/t | KiB/t | Peak MiB | GC ms | Full mean / p50 / p95 / p99 / p99.9 / max ms | >50 / >100 | TPS | Read p95 µs |
|---|---|---:|---:|---:|---|---:|---:|---:|
| Off, 960 ticks, unpaired | 16.400 / 16.555 / 104.060 | 6,047 | 10,938 | 120 | 15.81 / 15.12 / 18.09 / 41.24 / 52.85 / 52.85 | 1 / 0 | 20.02 | 0.17 |
| Prior items, 1,920 ticks | 17.265 / 17.482 / 120.180 | 6,155 | 10,977 | 178 | 16.79 / 15.59 / 24.15 / 42.73 / 84.13 / 122.34 | 10 / 1 | 20.02 | 0.21 |
| Inline, 1,920 ticks | 16.940 / 17.122 / 117.519 | 6,065 | 10,977 | 176 | 16.49 / 15.47 / 21.00 / 41.65 / 57.15 / 60.97 | 7 / 0 | 20.02 | 0.17 |
| 1 worker, 1,920 ticks | 16.993 / 17.166 / 119.277 | 6,118 | 10,975 | 143 | 16.50 / 15.60 / 20.55 / 41.26 / 59.65 / 124.35 | 7 / 1 | 20.02 | 0.17 |
| 2 workers, 1,920 ticks | 17.037 / 17.261 / 116.466 | 6,096 | 10,977 | 221 | 16.58 / 15.62 / 20.95 / 43.16 / 80.38 / 133.42 | 12 / 1 | 20.02 | 0.17 |
| 4 workers, 1,920 ticks | 16.680 / 16.824 / 113.215 | 6,054 | 10,985 | 179 | 16.15 / 15.42 / 19.26 / 41.57 / 59.44 / 70.93 | 8 / 0 | 20.02 | 0.21 |

All three warm >100 ms ticks were tick 6,000 in the final window, the
`MinecraftServer` autosave slot. Each allocated 85–86 MB with zero reported
GC milliseconds. This is consistent with saving, not proof of exclusive
cause. Cold off had four more spikes (A: 140.5, 154.8 and 100.4 ms, C:
128.9 ms), two at scheduled closures. No generation was scheduled. The
integrated process includes rendering. TPS near 20 reflects the cap.

Each paired arm delivered 61,248 active walker ticks, 1,344 assignments and
36 edits with no lost walkers. In table order excluding off, arrivals were
71, 72, 109, 96 and 106; navigating ticks were 12,431, 12,460, 13,620,
13,069 and 13,884. Sorts were 3,073, 3,076, 3,075, 3,074 and 3,075 at 512
candidates each (about 1.60 calls/tick or 32/s). These are live AI runs,
not identical trajectories. The shadow comparison checks the native order at
the same call. The timings cannot establish equivalent end-to-end AI outcomes.

One worker supplied 1,886 orders, 940 came from cache, 207 were cold, 27
stale and 15 off schedule. Two and four supplied 1,876 and 1,913. Across all
1,920 one-worker ticks, owner kernel time fell from 48.38 to 5.74 ms, but
preparation rose from 6.55 to 45.43 ms, capture from 19.86 to 24.43 ms,
validation from 28.44 to 31.97 ms and installation from 9.60 to 14.90 ms.
These timers are elapsed, not additive CPU. Queue delay totaled 123.13 ms
across 1,930 completed jobs, copy 1.78 ms and kernel CPU 56.03 ms (1.29
unused). Even the entire inline kernel averaged only 0.025 ms/tick.

The larger nearby cost is not a detached sort. In perfkit source #1
`forage/walk.jfr` (one 15.7 s CPU sample capture, `Server thread`), 223 of
405 samples included Pehkui's `EntitySection` bounding-box redirect, 180
self. These are counts, not milliseconds. The installed Pehkui 3.7.12 reads
both live interaction scales via `ScaleType.getScaleData` and `getScale` on
each visited entity. A snapshot of ordinary boxes cannot exclude a hit or
preserve those calls. Keep this path native, even on an apparently stationary
drop. No generic collision index or async autosave change follows from this run.

```sh
export AURAM_BENCHMARKS=/private/tmp/chronos4.0CLObWOx/phase4-jfr
performance/perf inventory
performance/perf ingest
performance/perf report forage --out "$AURAM_BENCHMARKS/../forage-analysis.md"
performance/perf info walk.jfr
performance/perf top walk.jfr --thread '^Server thread$' --by total --grep 'Collision|EntitySection|getEntities|ItemEntity|shape|Voxel'
```

## Startup, reload and production checks

Core `f324cbbb472301008095b909bf5377bc01723dae`, pack
`3be5586e6249d1ff1af15561c329d967111d4ed1`. See the [replay and restart
commands](CHRONOS_LAB.md#mixed-workshop-replay). The local `pair.sh` runs
two areas, two copies per row, 100 warm-up and 420 measured ticks, staggered
edits and a rebuild at measurement start. `paired-{off,reference,live,verify}.path`
locate the full dedicated runs. `paired-{mini,reboot}.path` use nine loaded
entries, `controls=true` and a resource reload halfway through each window
of the first process. Production SHA-256
`89d60d3045ee78b8f827bc3a21bfe4a1ef7d95d83a8abb445add4827b4ce4a7f`, smoke
`f64cfab795c24894fbe68de5d0a1ef376e44926fa3804fca0021b27eda5e1194`.

- `steady-parity` exposed different **initial** states: before the first
  measured tick, cold off had 44 feeding transfers and no smelts versus 52
  and four for shadow, apply and the second off. Final totals alone hid this.
  `steady-checked` rebuilt after activation and matched all 15,120 station
  observations and 411 interruption rows per comparison. Use settled runs
  for timings only, after conditioning each arm.
- `steady-restart` failed strict NBT equality even after **off**. In the new
  native pair, all four smokers lost only Polymorph's `SelectedRecipe` for
  cooked beef on load. No other record changed. The native and applied saves
  matched byte for byte in the 52-record checkpoint before shutdown, and the
  restarted checkpoints matched each other byte for byte before ticking.
  All sites restarted off. The minimal fixture matched all 52 records even
  against its own pre-shutdown state. Both live replays passed the full
  station and interruption comparisons, including the three minimal reloads.
- `production2.path` used the `steady` runtime **without** the smoke jar.
  `production.py` waited for the `forceload` and block placement acknowledgments
  before changing inputs. The first attempt queued the entire test at startup
  and yielded no spans. With capture 4,096 and both sites explicitly applied,
  the hopper at (335,240,0) reused 136 empty and one occupied search shape.
  The barrel at (336,240,0) received one carrot. At (335,240,2) the stand
  reported two changes and 149 stable checks, and held the inserted potion.
  Status was off before activation and after `/chronos off`.

The `steady` build predates the smoke-only native reference option. Its
production jar differed only in `META-INF/MANIFEST.MF`: SHA-256
`9138ded16883059fc2a20c07df8de89fcc25dacd2a9df074a4782e332ac04587`, smoke
`874e869f8b1a126ac0f63449d38790100116b88d486a0eaa191271a662418f2f`.

## Preconditioned workshop

The [three dedicated orders](CHRONOS_LAB.md#mirrored-timing-trials) used the
`steady` jars above, the same stopped world, and 3,456 machines (two areas,
192 copies of each of nine rows). No players, replay, census, spans, travel or
forced GC. In each JVM, discard the first off, prior and apply0 windows, then
compare each arm and its mirror. Use windows 6 and 7 only for off/off drift.
`prior` applies the earlier hopper cooldown path. `apply0` applies only the two
new reads. It does not stack the prior guard on top. Each arm has 2,280 ticks.

| Arm | Owner / elapsed / process ms/t | KiB/t | Peak MiB | GC ms | Full mean / p50 / p95 / p99 / p99.9 / max ms | >50 / >100 | TPS | Read p95 µs |
|---|---|---:|---:|---:|---|---:|---:|---:|
| Off | 6.185 / 6.413 / 11.586 | 5,690 | 10,303 | 55 | 6.14 / 4.63 / 12.64 / 18.55 / 51.27 / 139.71 | 3 / 1 | 20.00 | 10.42 |
| Prior | 6.098 / 6.294 / 11.357 | 5,712 | 9,970 | 67 | 6.01 / 4.64 / 11.64 / 18.64 / 35.46 / 52.02 | 1 / 0 | 20.00 | 10.50 |
| Apply0 | 5.785 / 5.943 / 11.332 | 4,703 | 10,441 | 15 | 5.67 / 4.46 / 11.13 / 15.84 / 37.20 / 45.01 | 0 / 0 | 20.00 | 10.50 |

After 100 warm-up ticks, all scored windows started with 4,992 feeding
transfers and 384 smelts. Each subsequent 380 ticks produced 768 open,
1,440 unlocked, 768 unblocked and 18,048 feeding transfers, 384 brews and
1,152 smelts. That is 55.33 transfers, 1.01 brews and 3.03 smelts per tick,
or about 1,107, 20 and 61 per second at the cap. Cold B and C completed 1,536
smelts instead. No scored window included those extra completions.

| Launch | Off / prior / apply0 owner ms/t | Saved vs off | Saved vs faster existing arm | Absolute control drift |
|---|---|---:|---:|---:|
| A | 5.790 / 5.456 / 5.371 | 0.419 | 0.086 | 0.310 |
| B | 5.378 / 6.092 / 5.288 | 0.090 | 0.090 | 0.210 |
| C | 7.387 / 6.746 / 6.695 | 0.692 | 0.051 | 1.373 |

The median saving against off alone (0.419 ms/t) looks promising. Against
the better existing arm it is **0.086**, below both the 0.10 floor and 0.310
drift. A had no competing Java client visible at launch. B started quiet but
may overlap other clients. C started with two other clients and ended under
heavy load. C's off tick 4,021 took 139.71 ms with 16.04 ms owner CPU and
no reported GC. Prior tick 4,544 included 21 ms GC. Neither the missing
spikes in apply0 nor its pooled p95 establishes repeatable tail improvement.

See [all windows including cold and controls](chronos-workshop-steady.csv),
`steady-{A,B,C}.path`, `steady-series.log`, `steady-final.json` and
`contenders.log` under the local root in Provenance. A used pack `3be5586e6249d1ff1af15561c329d967111d4ed1`;
B, C and the controls used `44f1920cead8fea39fb1f8a68c47dc4dc87cb4f1`.
The three installed jar maps matched. CSV units follow the moving sensor
table. `*_ms` on machine rows is total ticker elapsed per window, `*_calls`
is the visit count. Uninstrumented cells are blank, not zero. The nine row
counts subtract warm-up. `smelts` counts the separate base fixture. The raw
`walk_poiCpu`, `poi_cpu` and `poi_nanos` columns are totals in nanoseconds.

### Lower-load repeat

On December 17 we repeated the [same orders](CHRONOS_LAB.md#mirrored-timing-trials),
station layout, stopped `native4` world and timing rules. No other active Java
client appeared in A or B's 20-second process samples. In C a separate AuramFlow
client appeared at 22:46:51 EST and ran through shutdown. The one-minute load
ranges were 2.36–5.21, 2.15–4.97 and 2.36–8.09. Keep C in the record, but
don't treat it as a quiet replication.

| Launch | Off / prior / apply0 owner ms/t | Saved vs faster existing arm | Absolute off/off drift |
|---|---|---:|---:|
| A | 4.531 / 4.887 / 4.602 | −.070 | .620 |
| B | 4.585 / 4.501 / 4.318 | +.183 | .179 |
| C | 5.102 / 5.096 / 4.720 | +.376 | .157 |

| 2,280 scored ticks each | Owner / elapsed / process ms/t | KiB/t | Peak MiB | GC ms | Full mean / p50 / p95 / p99 / p99.9 / max ms | >50 / >100 | TPS | Read p95 µs |
|---|---|---:|---:|---:|---|---:|---:|---:|
| Off | 4.739 / 4.790 / 9.660 | 5,605 | 9,553 | 76 | 4.57 / 3.52 / 8.99 / 12.17 / 16.84 / 41.47 | 0 / 0 | 20.01 | 9.00 |
| Prior | 4.828 / 4.859 / 9.579 | 5,631 | 9,642 | 40 | 4.63 / 3.69 / 8.65 / 11.66 / 18.02 / 21.46 | 0 / 0 | 20.00 | 8.58 |
| Apply0 | 4.547 / 4.580 / 9.509 | 4,619 | 9,679 | 46 | 4.36 / 3.33 / 8.45 / 11.62 / 16.53 / 27.65 | 0 / 0 | 20.00 | 7.58 |

All scored and drift windows matched the 3,456-station initial and measured
counts above. In the first cold off windows, the measured smelts were 1,344,
1,536 and 1,344 respectively. B and C also measured 192 extra feeding transfers
each. These windows warmed the JVM and do not enter the comparisons. B's cold
tick 143 took 56.22 ms (56.13 owner, no reported GC). No other dense tick took
more than 50 ms. No players were near the fixture and no travel or generation
was scheduled.

The median gain of .183 ms/t barely exceeded the .179 control drift and the
.10 floor. **A still lost against off**, so this fails the repeatability rule.
The clearer result is the 986 KiB/t reduction in owner allocation versus off.
All arms ran at the 20 TPS cap. Capture was off: the site snapshots verify
mode and worker count, not per-tick hit counts. Use the separate replays for
that, not the empty counters here.

Two controls repeated order A with the same base edits and 760 scored ticks
per arm. A separate AuramFlow client overlapped each (one-minute load ranges
4.79–9.84 and 5.29–11.34). Neither run had a tick over 50 ms, even in warm-up.

| Control | Owner ms/t off / prior / apply0 | Off/off drift | Full p95 ms off / prior / apply0 |
|---|---|---:|---|
| 144 stations | 2.061 / 1.817 / 1.873 | .055 | 3.02 / 2.94 / 2.97 |
| Sparse | 1.832 / 2.005 / 1.893 | .144 | 2.19 / 2.20 / 2.14 |

The small workshop started each scored window at 208 feeding transfers and
16 smelts. Each added 32 open, 64 unlocked, 32 unblocked and 752 feeding
transfers, 16 brews and 48 smelts. Apply0 lost .056 ms/t against prior.
The sparse control had no stations, smelts, journeys, combat or nearby
players, but still had the two base hoppers. Its .061 ms/t difference
against off fell inside drift. Neither single launch proves non-regression.
The sparse read timer measures the empty probe, not an inventory operation.

[All 55 windows](chronos-workshop-repeat.csv) include the cold and drift
windows. Reproduce with the [mirrored commands](CHRONOS_LAB.md#mirrored-timing-trials)
and the same seed 104729 and stopped save. Raw directories in order under
`/private/tmp/chronos4.0CLObWOx/`: `chronos-t2dusf7x`, `chronos-gsv3dt7t`,
`chronos-mmhm4nma`, `chronos-fedr4x89`, `chronos-ehkgy0mz`. Load samples:
`quiet-series.log`. Pack A `76110523be88b533aaad92a3c44312ab1c1cfea9`,
others `e611183811bbdafb2bdec762351b9f5cd8f5a01d`. All five loaded the
same 625 entries and both [Core and smoke hashes](#chunk-save-screening)
from `00f7c29bed08e5c03e930a8f698dad4950689bf1`, without save census.

### Workshop switchbacks

The long comparisons drifted by up to .620 ms/t even under lower load.
We switched modes every 19 ticks instead, with two identical off arms.
Each of the four arms saw each step of the 380-tick scenario exactly twice
per launch. The [smoke harness and scorer](CHRONOS_LAB.md#workshop-switchbacks)
checked the initial counters and all 20 block endpoints across eight scored
windows per JVM. All matched. Per arm per JVM: 1,536 open, 2,880 unlocked,
1,536 unblocked and 36,096 feeding transfers, 768 brews and 2,304 smelts in
760 ticks. The action rates match the preconditioned workshop. These are
counter deltas, not proof of every intermediate state or a count of skips.

| JVM | Owner ms/t off / prior / apply0 / control | Saved vs faster of off and prior | Off/control drift | Saved excluding switch ticks |
|---|---|---:|---:|---:|
| A | 6.260 / 6.319 / 6.053 / 6.184 | .208 | .076 | .212 |
| B | 5.836 / 5.843 / 5.626 / 5.706 | .210 | .130 | .208 |
| C | 5.969 / 6.017 / 5.901 / 5.989 | .067 | .020 | .064 |

The primary comparison passes the original owner CPU screen: all positive,
median .208 ms/t above both .10 and .076 drift. Dropping switch ticks gives
.208 with .084 drift. As a sensitivity check, using the average of the two
identical off arms against prior gives .145. Choosing the faster off arm
against prior gives only .080. In each case the comparator is chosen per
JVM before taking the median. **A small gain in this mix is credible. Its
size is less certain.** Other Java clients ran in all three launches;
sampled one-minute load ranges were 5.99–9.90, 7.18–16.15 and 5.72–25.62.

| 2,280 ticks each | Owner / elapsed / process ms/t | KiB/t | Peak MiB | GC ms | Full mean / p50 / p95 / p99 / p99.9 / max ms | >50 / >100 | TPS | Read p95 µs |
|---|---|---:|---:|---:|---|---:|---:|---:|
| Off | 6.022 / 6.181 / 10.919 | 5,718 | 9,999 | 18 | 5.90 / 4.86 / 11.03 / 14.77 / 51.29 / 51.57 | 3 / 0 | 20.02 | 9.96 |
| Prior | 6.060 / 6.172 / 11.439 | 5,755 | 10,175 | 48 | 5.89 / 4.99 / 10.99 / 14.33 / 33.77 / 62.38 | 1 / 0 | 19.99 | 9.88 |
| Apply0 | 5.860 / 5.913 / 11.047 | 4,713 | 10,233 | 36 | 5.64 / 4.78 / 10.74 / 13.69 / 18.13 / 19.32 | 0 / 0 | 20.03 | 9.92 |
| Control | 5.960 / 5.984 / 12.017 | 5,720 | 10,177 | 25 | 5.70 / 4.85 / 10.72 / 13.80 / 17.18 / 22.75 | 0 / 0 | 19.99 | 10.00 |

All four scored ticks over 50 ms came from B at ticks 4056–4058 and 4060.
Only the first reported GC (9 ms). Owner CPU was 10.8–13.8 ms on those
ticks. A and B also recorded three and one cold ticks over 50 ms respectively
(maxima 68.60 and 60.71 ms). None exceeded 100 ms. The second off arm had
slightly lower p95 than apply0. The most stable difference is allocation:
apply0 saved 1,005 KiB/t versus off. There was no TPS increase.

| Order A control | Owner ms/t off / prior / apply0 / control | Off/control drift | Full p95 ms off / prior / apply0 / control |
|---|---|---:|---|
| 144 stations | 2.072 / 2.129 / 2.114 / 2.118 | .046 | 3.07 / 3.29 / 3.59 / 3.42 |
| Sparse | 2.021 / 2.043 / 2.028 / 2.079 | .059 | 2.28 / 2.41 / 2.36 / 2.79 |

Each ordinary arm completed 64 open, 128 unlocked, 64 unblocked and 1,504
feeding transfers, 32 brews and 96 smelts. Its .042 ms/t loss versus off
fell inside drift. Its p95 was .52 ms higher. The sparse arm had no station
outputs and a .007 ms/t difference versus off. Neither control recorded a
tick over 50 ms. Other clients overlapped both launches (load ranges
3.06–12.70 and 8.01–14.56). With one run of each, do not infer an ordinary
workshop benefit or rule out a small regression.

[Per-launch results](chronos-workshop-switchbacks.csv) list both series.
Raw directories A/B/C, ordinary and sparse under `/private/tmp/chronos4.0CLObWOx/`:
`chronos-7o0qno0l`, `chronos-wfmr8e7u`, `chronos-8gn0lndx`, `chronos-1hef4nee`,
`chronos-va0u7sqo`. See `switch-A-series.log` and `switch-series.log` for
order and host load. All used the same stopped `native4` save, seed 104729,
16 processors, pack `aeb1d36a492aaa72857ee9bda1704dc3eeffc7fa`, Core
`3c72d7afd94d5f29166bed39070b4503dd94ad43` and 625 loaded entries. Auram
1.0.425 SHA-256 `27152ae8daa759b085ab6cd0975ee611b716b520a9ad55a6c2603cabfbe09dc4`,
smoke 1.0 `c27b13f891a0c5d51586aadc3deec94b06cf3d68fa8877dc9f35a2895779b2fb`.
The production archive differed from the lower-load repeat only in its
manifest. The switch and endpoint checks live in the smoke jar.

### Nearby player switchbacks

Three integrated launches repeated the short switchbacks with 144 stations
and one stationary player on every tick, including warm-up. The player did
not travel or open menus. Each arm saw 760 scored ticks per launch, with
64 open, 128 unlocked, 64 unblocked and 1,504 feeding transfers, 32 brews
and 96 smelts. The initial counters and all block endpoints matched.

| JVM | Owner ms/t off / prior / apply0 / control | Saved vs faster of off and prior | Off/control drift | Saved excluding switch ticks |
|---|---|---:|---:|---:|
| A | 3.481 / 3.565 / 3.608 / 3.473 | −.126 | .008 | −.137 |
| B | 5.278 / 5.274 / 5.102 / 5.243 | .172 | .036 | .160 |
| C | 3.767 / 3.792 / 3.704 / 3.853 | .063 | .087 | .067 |

Across 2,280 ticks per arm, apply0 allocated 34 KiB/t less than off.
Full-tick p95 barely changed (6.903 to 6.889 ms). Median CPU savings were
.063 ms/t, .067 without switch ticks and .088 using the mean of both off
controls. None cleared .10 ms/t. There was no demonstrated TPS gain.
Three scored ticks exceeded 50 ms: B control 54.16, B apply0 64.07 and C
control 60.35. Their respective owner CPU times were 7.41, 6.23 and 59.45 ms.
Four more exceeded 50 ms during B warm-up. None of the seven reported GC
and none exceeded 100 ms. Other Java clients overlapped all three runs;
sampled load ranged from 6.37–15.63, 9.23–26.51 and 6.81–15.10. Process CPU
and heap include the integrated client. The read probe is not menu latency.

[Per-launch timing and tails](chronos-workshop-players.csv) include both
series. See [the reproduction commands](CHRONOS_LAB.md#workshop-switchbacks).
Raw runs: `/private/tmp/chronos4.0CLObWOx/switch-player-{A,B,C}/minecraft`,
`switch-player.sh`, `switch-player-A-series.log`, `switch-player-series.log`
and `switch-player-ABC.json`. All loaded 712 entries with the same Core and
smoke hashes as the dedicated switchbacks. Pack build 2083, checkout
`46808bce199cc25d70ea1ccc15c31190a14dc262` for A and
`15d33ec942df6f2f55504d23907df77bdc3c1e22` for B/C, M4 Max (16 cores,
128 GiB), Minecraft 1.20.1, Forge 47.4.10, Temurin 17.0.18, G1 2–12 GiB.
Each cloned `/tmp/chronos2/client-seed/minecraft/saves/auram-world-startup-smoke`
with `level.dat` SHA-256 `9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`.

### Controls under contention

These are individual JVMs, not additional independent confirmations. Several
external clients repeatedly used hundreds of percent CPU during these runs.
The one-minute load average reached 98.73 on the 16-core host at the next
launch after `steady-poi`. Keep these runs for coverage and failure evidence,
not for claims of speed, safety under load or non-regression. The first off
window in each is cold. See `confirm.sh`, `extra.log`, `steady-{empty,census}.path`
and `steady-{near,poi,both,mixed}/minecraft`. Dedicated runs used 625 loaded
entries, integrated runs 712. The controls used the same `steady` jars.

- `empty` and `near`: `off,off,apply0,apply0,off,off,apply0`, 100 warm-up
  and 420 measured ticks. With no workshop, owner CPU was 3.52 vs 2.93 ms/t,
  p95 5.01 vs 4.01 and neither arm exceeded 50 ms. The apparent saving with
  no eligible fixture cautions against interpreting this ordering. With a
  stationary nearby player and 144 stations, each window transferred
  32/64/32/816 items in row order, brewed 16 and smoked 64. Owner CPU was
  6.42 vs 6.07 ms/t, p95 14.36 vs 13.71. Three warm off spikes above 100 ms
  in window 4 had no recorded GC or scheduled travel. Apply0 had none.
- `census`: dense setup, `off,off,apply0,apply0,off`, 145,920 visits per row
  per window. Warm work matched. Cold off had 18,240 feeding transfers and
  1,536 smelts. Warm full p95 was 47.27 vs 74.46 ms with 6 vs 22 ticks above
  100 ms. None of those spikes reported GC or scheduled travel. The different
  load makes a comparison with the earlier uninstrumented launches invalid.
- `poi`: two groups of 20 real walkers, 120 warm-up and 400 measured ticks,
  `off,off,ground,indexed,indexed,ground,off`. Each warm arm delivered 31,920
  active walker ticks, 640 assignments, 28 edits and no removals. Ground vs
  indexed used 1,077.55 vs 109.93 ms walker POI CPU over 2,984 vs 3,034
  queries. Both indexed windows reported safe (236,262 column hits). Arrivals
  differed, 66 vs 70. Full p95 was 40.58 vs 50.43 ms; 7 vs 9 spikes exceeded
  100 ms. Off had 96, including a scheduled closure at tick 931 (2,827 ms,
  870 ms owner CPU, 17 ms GC). No Phase 4 site was enabled here.
- `both`: the 32-walker timing setup with `combined=true`, 16 copies per
  row, `stagger=true`, `settled=true`, `off,off,apply0,apply1,apply1,apply0,off`.
  Both apply modes enabled pickup, bottles and forage. Every warm 320-tick
  window had a nearby player for all ticks, transferred 32/64/32/640 items,
  brewed 16 and smoked 48. Off / inline / one worker each had 448 assignments,
  20,416 active walker ticks and no removals, but 25 / 36 / 41 arrivals.
  Inline vs one worker saw 1,023 vs 1,024 sorts, 523,875 vs 524,387 candidates.
  The worker supplied 503 orders with 26.00 ms total kernel CPU. Owner CPU
  was 28.30 / 27.53 / 27.93 ms/t and full p95 63.91 / 72.55 / 64.31 ms.
  Of 7 / 9 / 7 warm spikes above 100 ms, 1 / 2 / 1 coincided with closures,
  none with GC or scheduled travel. This does not overturn the isolated result.
- `mixed`: two areas, four copies per row, `machines=10`, `interact=true`,
  `off,off,apply0,apply0,off`, 100 warm-up and 680 measured ticks. Each warm
  window had 640 nearby ticks, five scheduled travel ticks, 16/32/16/408
  transfers, eight brews, 48 workshop smelts and 60 base smelts. All 24 warm
  menu requests per arm opened (off / apply0 p95 54.32 / 67.12 ms). Cold
  recorded only 11 opens. Full p95 was 11.80 / 8.71 ms but TPS fell below
  cap (18.08 / 17.84). Four spikes per arm coincided with dimension travel
  and GC. The longest applied tick, 2,261, lasted 3,441 ms with 3,371 ms
  reported GC. Two more off spikes, ticks 946 and 1,268, had neither GC nor
  travel. This run failed the reliability target. No generation was scripted.

## Census calibration and remaining costs

`owner-profile.path` points to `chronos-kxyoy77s` under the local root. This
dedicated run used pack `44f1920cead8fea39fb1f8a68c47dc4dc87cb4f1`, Core
`6e931ed8141b2ea34ebfb3fa3e96ddc7738b9b5e`, production SHA-256
`0fd300840edc65aae29186b3a66657d0c9c7f143b9b413fc9d885778939d89b4` and smoke
`8d0d62340bdf19adfe47a13dc1e5d7bd1c300ed24d97f6091964c69982a4cde6`.
`profile-shop.sh` repeated the 3,456-station preconditioned setup with 11 off
windows, no spans and `lab.censusWindows=1,3,6`. Windows 0 and 1 warmed both
paths. All subsequent windows matched the measured transfers and completions
in A/B/C. Each instrumented row had 145,920 visits per window. All other
windows had empty cost maps. Other clients were busy throughout (`profile-load.log`).

| Comparison | Owner CPU ms/t in window order | Full p95 ms | Ticks >100 ms |
|---|---|---:|---:|
| No census (2, 7) | 9.719, 9.795 | 21.85 | 2 |
| Census (3, 6) | 9.193, 11.718 | 30.94 | 0 |
| No census control (4, 5) | 10.204, 11.853 | 23.38 | 1 |
| JFR only (8, 9, 10) | 10.628, 8.509, 9.007 | 35.24 | 7 |

With the census on, owner CPU changed by −0.526 and +1.923 ms/t. The mean
increase of 0.699 ms/t is smaller than the 1.649 ms/t control drift. Leave
the census off for timing. Six of the seven JFR spikes occurred in window 8.
None of the ten warm spikes reported GC. These results miss the reliability
targets and do not isolate a cause.

Elapsed ms/t inside each row's tickers in windows 3 and 6, including live
hooks, were: blocked hoppers 1.037/1.735, feeding 0.659/0.983, open
0.600/0.872, locked 0.079/0.111, smokers 0.687/1.343, active brewing
0.344/0.521, bottles 0.105/0.149, empty stands 0.061/0.086 and campfires
0.032/0.069. Those times rank operations to investigate. They are neither
exclusive CPU nor time a worker could save.

One CPU capture, perfkit #2 `workshop/owner.jfr`, lasted 61.994 seconds.
Counts below are inclusive stacks out of 2,348 `Server thread` samples.
Nested counts overlap. Do not convert the sampling period to owner time.

- `Level.tickBlockEntities` accounted for 1,389 samples. Of those, 1,339
  reached the rebindable wrapper, 1,326 the bound ticker and 1,049 the
  inner smoke wrapper around the installed ticker chain. The 340 outside
  that last wrapper span all families and include eligibility and validation.
  They are not 340 samples of removable work. A guard inside the ticker
  cannot remove the walk or those checks.
- Of 663 hopper stacks, 248 included pickup and 92 of those included voxel
  box decomposition, the operation `pickup` already removes. Of 266 ejection
  stacks, 204 entered Forge's `insertHook`. Copying a stack there reached
  Relics' `IRelicItem.randomizeStats` in 110. Skipping a blocked insertion
  would also skip live callbacks.
- All 114 section enumeration stacks passed through Sable's sublevel getter,
  including 83 pickup and 22 source inventory searches. A cached answer at
  the hopper would bypass live sublevel and entity checks.
- Of 188 brewing stacks, 136 checked `isBrewable`, 135 entered Forge's
  `VanillaBrewingRecipe.getOutput` and only nine included the bottle flag
  wrapper. `PotionBrewing.isIngredient` (74) and `mix` (61) depend on live
  recipe, tag and stack behavior. The three slot bits cannot replace them.
- Of 169 furnace stacks, 117 included recipe lookup, 103 RecipeEssentials
  and 86 its Polymorph integration, including capability and listener work.
  Another observed path was Vapor's furnace hook (22). Keep these on the
  owner. The 544 command dispatcher stacks came from server functions, not
  Chronos worker tasks.

Start the recording on the isolated server PID after window 7 exports. Run
the analysis after the server exits:

```sh
export AURAM_BENCHMARKS=/private/tmp/chronos4.0CLObWOx/phase4-jfr
jcmd "$pid" JFR.start settings=profile duration=62s filename="$AURAM_BENCHMARKS/workshop/owner.jfr" 'jdk.ExecutionSample#period=2ms'
performance/perf inventory
performance/perf ingest
performance/perf report workshop --out "$AURAM_BENCHMARKS/workshop/analysis/report.md"
performance/perf info owner.jfr
performance/perf tree owner.jfr --thread '^Server thread$' --focus 'Level.tickBlockEntities$' --depth 7 --min-pct 0.6
performance/perf top owner.jfr --thread '^Server thread$' --by total --grep 'Hopper|EntitySection|Brewing|Furnace|Container|Recipe|BlockEntity'
for focus in HopperBlockEntity.ejectItems HopperBlockEntity.getItemsAtAndAbove BrewingStandBlockEntity.serverTick 'AbstractFurnaceBlockEntity.serverTick\$mixinextras'; do
  performance/perf tree owner.jfr --thread '^Server thread$' --focus "$focus" --depth 8 --min-pct 4
done
for frame in EntitySectionStorage.forEachAccessibleNonEmptySection CommandDispatcher.execute IRelicItem.randomizeStats; do
  performance/perf callers owner.jfr --thread '^Server thread$' --frame "$frame" --depth 16
done
```

## Section scan screening

The [smoke-only probe](CHRONOS_LAB.md#section-scan-screening) measured live
section searches below Sable. In each warmed window, 2,302,320 of 2,364,672
stripes had no section in range. None were wide. The direct and sorted checks
agreed on all 139,101 samples, including 135,469 empty stripes. The sorted
scan visited only 80,591 keys on those misses. Even a high absence rate
does not imply a large amount of recoverable work.

| Window | Open | Locked | Blocked | Feeding | Total projected empty-only difference, ms/t |
|---|---:|---:|---:|---:|---:|
| 0 off (cold) | .0372 | .0005 | .0292 | .0070 | +.0739 |
| 1 off | .0390 | .0002 | .0354 | .0037 | +.0782 |
| 2 apply0 | .0243 | .0002 | .0225 | .0039 | +.0509 |
| 3 off | .0277 | .0001 | −.0755 | −.0087 | −.0563 |

No substitution ran. Even the largest projected difference fell short of
0.10 ms/t before paying for misses in the predictor or its scope check.
Six other Java benchmark processes were active during startup. This is a
contended diagnostic, not a controlled comparison. Warm off and apply0 p95
were 27.20 and 27.60 ms, with two and one ticks over 100 ms respectively.
None coincided with reported GC, travel, closure or generation. Cause unknown.
All warmed windows matched the preconditioned transfer, brew and smelt counts
and recorded 145,920 visits per row. Do not add a production storage hook.

December 17, same dedicated hardware and stopped `native4` setup. Pack
`b9b111c33e87e98802858542a238c5adfda32e90`, Core
`15d43075e7edc6485b90d3e11a5a64361d0fe40b`, loaded 625 entries. Production
SHA-256 `aa57ab12d2c9f4384096f3a583530071a8058dbe807c9a96c9665f343b85aa26`,
smoke `28045a2bce7d21e123e8002659458fecdf70a9f4a9e7320d3c8761fe1ef01d26`.
Raw files: `/private/tmp/chronos4.0CLObWOx/chronos-xcdezagd` (`stripe-proof.path`).

### Storage stress timeout

`storage-A.path` (`chronos-wr9kvico`, same jars as the section screen)
increased the preconditioned workshop to 256 copies of each row in three
areas, omitting smokers and campfires. With 5,376 stations and concurrent
clients, the 540-second limit expired after four of eleven windows. Cold
off, prior, apply0 and off had full p95s of 106.71, 60.22, 162.83 and
219.11 ms. They recorded 20, 4, 53 and 77 ticks above 100 ms. Only one
of those 154 ticks reported GC. The maximum was 404.81 ms. This missed
both reliability targets. There is no complete pair or attribution to a
particular site. Exclude this run from the timing decision.

### Storage repeats

With the timeout raised to 1,200 seconds, three fresh dedicated JVMs
finished all 11 [preconditioned windows](CHRONOS_LAB.md#mirrored-timing-trials)
each. These were 5,376 machines across three areas, not the earlier
3,456-machine mix. No player, census, replay, spans or worker. All 33 windows
started with 9,984 feeding transfers after warm-up. Each measured 380 ticks
delivered 1,536 open, 2,880 unlocked, 1,536 unblocked and 36,096 feeding
transfers plus 768 brews. That is 110.65 transfers and 2.02 brews per tick.
Off, prior and apply0 averaged 2,213, 2,175 and 2,214 transfers/s and 40.42,
39.72 and 40.44 brews/s. Small excursions above 20 TPS reflect timing and
catch-up, not a higher cap.

| Launch | Off / prior / apply0 owner ms/t | Saved vs faster existing arm | Absolute off/off drift |
|---|---|---:|---:|
| A | 7.961 / 12.291 / 9.301 | −1.340 | 1.268 |
| B | 10.022 / 12.483 / 9.564 | +.458 | 1.612 |
| C | 8.940 / 8.394 / 12.174 | −3.780 | .162 |

| 2,280 scored ticks each | Owner / elapsed / process ms/t | KiB/t | Peak MiB | GC ms | Full mean / p50 / p95 / p99 / p99.9 / max ms | >50 / >100 | TPS | Read p95 µs |
|---|---|---:|---:|---:|---|---:|---:|---:|
| Off | 8.974 / 9.291 / 18.530 | 9,988 | 10,570 | 60 | 8.98 / 6.48 / 18.94 / 27.35 / 50.12 / 60.60 | 3 / 0 | 20.00 | 12.08 |
| Prior | 11.056 / 15.924 / 19.142 | 10,085 | 10,573 | 195 | 15.57 / 8.02 / 34.30 / 166.09 / 410.98 / 433.17 | 70 / 46 | 19.65 | 12.67 |
| Apply0 | 10.346 / 11.867 / 20.169 | 7,934 | 10,547 | 96 | 11.48 / 7.88 / 26.47 / 52.88 / 152.22 / 208.85 | 26 / 12 | 20.01 | 13.33 |

The median saving versus prior alone was +2.919 ms/t. Against the faster
existing arm it was **−1.340 ms/t**, with median drift of 1.268. The only
positive comparison was smaller than its own drift. Apply0 allocated 2,054
KiB/t less than off but missed both reliability targets. Other benchmark
clients were active during all three launches. Sampled one-minute host load
varied from 13.29 to 29.96. This is neither a controlled CPU gain nor proof
that Chronos caused the spikes.

Of 58 scored spikes above 100 ms, 41 were in A's second prior window, one
in B's second prior, four in C's first prior and 12 across C's apply0 pair.
Only three coincided with reported GC. A's 433.17 ms maximum used 52.74 ms
of owner CPU. C's 208.85 ms apply0 maximum used 24.26 ms. Neither reported
GC. Outside scoring, cold off in A and C each had one spike (126.52 and
100.003 ms), neither with GC. Three drift windows also missed p95. No
window included scheduled travel or generation.

See [every window, including the contact replays](chronos-workshop-storage.csv)
with the same units as the [preconditioned trial](#preconditioned-workshop).
Build 2083, [same hardware and JVM](#provenance), seed 104729, stopped
`native4` save. Pack A `8cb32d663398087345c31fc6e78244fd79b0ca6e`, B/C
`842d804d9f50a51b11e738893a93cea9d9eb222a`. All 568 staged jar hashes
matched, including Core `60175bcafd7f07c621105d93cda360083f8d6326`'s
[mixed build](#preview-provenance). All reported 625 loaded entries.
Raw A/B/C: `chronos-we48s8t8`, `chronos-f9v52dzk`, `chronos-rdmdf9ff`.
See `storage2-series.log` and `storage2-final.json` under the local root.

### Locked hopper contacts

The [contact replay](CHRONOS_LAB.md#locked-hopper-contacts) distinguishes
two ways a hopper can take a drop. A moving item can touch the intake during
its own tick. The hopper can also search for it during the block entity tick.
`pickup` only changes the second path. The smoke jar times the shape
intersection in the first path, including wrapper overhead. A known overlap
per area checks the probe before the counters reset.

The first integrated comparison failed. Each of eight stacks eventually
sent four carrots to a barrel in every window. But one apply station and
two final **off** stations already showed cooldown 7 instead of 8 on the
unlock tick. Their first transfers were at 71 instead of 72. The transformed
item tick uses entity ID and tick count to decide when to move a settled
drop. This changed pickup order even between native windows. In the first
two windows no drops ticked. In the last two, all eight did, with 128
locked intersections per window and one or two more after unlock. Cold p95
was 69.09 ms. Tick 201 took 107.46 ms with 61 ms of reported GC. No other
window exceeded 50 ms. See `contact-near/minecraft` and the dedicated
`chronos-rl0sptec` under the [local root](#provenance). Their production and
smoke hashes were `0029104d6540b1b4f7b7abae844d62e98c6721bdb482d1c7d26057dffca75ee0`
and `09073484eea5b7d70921f69d8673fe30ee05953338c950c118f54a46ef293b53`.

The revised fixture records natural contacts first. It then centers the same
drop above the intake before removing power. The verifier checks the exact
pickup slot, carried stack, cooldown, power, barrel count and remaining drop
on every tick against the expected schedule and compares the full machine
snapshots with native. It still rejects the earlier integrated capture.
This proves controlled ticker pickup, not a fixed cadence for moving items.

Dedicated `chronos-9l1vhktf` matched 4,800 observations per window across
off, shadow, apply0 and off. With no nearby player, none of the 16 drops
ticked or touched the hopper while locked. All 16 entered the hopper at
tick 64, with 64 barrel transfers by tick 99. Including the open row, apply
used the cached intake boxes on 1,184 empty and 48 occupied searches.
Brewing stands reused 1,568 unchanged arrays and took 32 changed reads.
The four full p95s were 11.76, 5.91, 5.55 and 4.95 ms. Only the cold window
exceeded 50 ms, once at 64.03 ms. These instrumented timings are not a
comparison of server speed.

Integrated `trapped-near/minecraft` matched 2,400 observations in each of
six windows. Only the cold window lacked ticking drops. All five subsequent
windows saw all eight stacks inside the hoppers before unlock, 128 locked
intersections, no unlocked intersections and 32 trapped transfers. The
joins took .00421, .00427, .00408, .00423 and .00369 ms per server tick
respectively. Even removing the whole measured call for this build would
save far less than .10 ms/t. Keep contact handling native. Do not count
these contacts as avoided work or extrapolate to a large item farm.

Full p95s in order were 86.09, 23.49, 23.48, 31.12, 25.93 and 14.13 ms.
Ticks over 50 ms were 14, 1, 0, 3, 0 and 0. The five spikes over 100 ms
all occurred in the cold window at ticks 141, 149, 158, 162 and 165.
The maximum was 171.02 ms. No spike reported GC, generation or travel.
Other clients were active. Neither shadow nor apply met the p95 target.

Both revised runs used pack `842d804d9f50a51b11e738893a93cea9d9eb222a`,
Core `a9ed0529866a2ddbc69a34cc38539a35229f2375`, the stopped `native4`
and integrated `client-seed` worlds respectively, and the lab commands
linked above. The dedicated server loaded 625 entries and integrated 712.
Both reported production `8bf8d70193d5b326439d8120cc817dfe48af5cd33d7eda506b8bc790f2d6570c`
and smoke `03f92c96db4678bdab46a601b4fc183efb96a3a5f2a9ab100f726d2409619c12`.
The dedicated export showed both the smoke contact wrapper and production
pickup wrapper in `HopperBlockEntity`. Only the manifest differed between
the production jar and the [mixed preview build](#preview-provenance).

## Explorer map previews

Vanilla cartographer previews have lead time **inside** one call. A scale-2
map needs 16,384 biome lookups in a known order. In two warm native windows
of six previews each, rendering took 6.94 and 7.45 ms of owner CPU per map.
Repeating just the vanilla coordinate calculation with a recording source
took 5.36 and 5.62 ms. These measurements are not additive. The diagnostic
ran every 20 ticks for 120 ticks after 40 warm-up ticks, `mapCensus=true`,
`off,off,off`. Full p95 was 69.89, 38.66 and 18.90 ms. Three cold spikes
exceeded 100 ms (max 338.85, no reported GC).

The transformed `MapItem.renderBiomePreviewMap` calls `ServerLevel.getBiome`.
`LevelReader` supplies the default implementation. Neither `Level` nor
`ServerLevel` overrides it here. The installed `BiomeManager` selects a
quart and calls the live noise source once. Async Locator's `CommonLogic`
also returns to the server thread for its map update. The new hook replaces
only the corner calculation. It neither locates structures nor moves world
access, tags or map writes to workers. See the [invalidation contract](CHRONOS_PORTING.md#use-lead-time-inside-a-single-call).

The [seven-window replay](CHRONOS_LAB.md#explorer-map-previews) matched every
pixel of eight maps per arm. Changing a column from ocean to plains changed
41 colored pixels to zero even with all eight bands cached. Scale 1 stayed
native. Each arm had six fresh scale-2 grids. For those, zero workers computed
48 bands inline. With workers the first band of each grid stayed inline:

| Mode | Worker results used / offered | Late, computed inline | Overlapping worker pairs |
|---|---:|---:|---:|
| Shadow 1 (comparison only) | 37 / 42 | 5 | 0 |
| Apply 1 | 41 / 42 | 1 | 0 |
| Apply 2 | 28 / 42 | 14 | 21 |
| Apply 4 | 42 / 42 | 0 | 37 |

All 41 applied one-worker intervals overlapped owner progress. That replaced
83,968 coordinate decisions, not a single live biome read. Shadow also checked
the selected coordinates against vanilla. Cold off tick 81 took 202.71 ms
without reported GC. All warm maxima were under 33 ms. Differential tests
checked 327,680 positions against `BiomeManager`, including negative origins
and extreme seeds. Other tests held a job while later bands finished, filled
the queue, nested a second preview, failed a band and closed the lane. The
owner consumed ready bands or computed immediately without awaiting a result.

### Preview timing

Three fresh dedicated JVMs, 15 windows each, 60 warm-up and 160 measured
ticks per window, one new map every ten ticks. Use the [exact mirrored
orders and scorer](CHRONOS_LAB.md#explorer-map-previews). No tracing, census,
workshops, players or travel. Each scored arm contains 96 previews in 960
ticks. Two maps a second is a stress rate, not a typical world. Every arm
matched the native coordinates and pixels. The first three windows warmed
each JVM. The two central inline windows measured drift only.

| Launch | Inline controls, owner ms/map | Absolute drift | Inline saved vs native | 1 worker saved vs inline | 2 vs inline | 4 vs inline |
|---|---:|---:|---:|---:|---:|---:|
| A | 2.961 / 3.101 | .140 | 3.142 | +.347 | +.412 | +.428 |
| B | 2.360 / 3.042 | .683 | 3.884 | +.410 | +.341 | +.329 |
| C | 3.442 / 3.339 | .103 | 3.555 | −.006 | +.290 | +.866 |

| Per preview | Owner CPU / elapsed ms | Owner KiB | Accepted / late bands, total | Selection ms | Kernel CPU / unused ms | Summed queue ms |
|---|---:|---:|---:|---:|---:|---:|
| Native | 6.127 / 6.324 | 658.5 | — | — | — | — |
| Inline | 2.600 / 2.990 | 677.9 | 0 / 0 | 1.316 | 0 / 0 | 0 |
| 1 | 2.349 / 2.734 | 666.4 | 607 / 65 | .392 | .965 / .026 | 3.931 |
| 2 | 2.252 / 2.627 | 666.8 | 593 / 79 | .451 | .926 / .015 | 2.862 |
| 4 | 2.059 / 2.756 | 666.8 | 593 / 79 | .462 | .953 / .018 | 3.891 |

Selection includes band validation, retirement and inline work, not planning,
submission or live sampling. The action timer includes them all. Lane capture
of the already built inputs averaged about 1 µs per map. Ticket delays overlap.
Unused CPU is included in kernel CPU. One worker removed .924 ms of selection
elapsed time but saved only .251 ms of pooled owner CPU per map. Do not
subtract elapsed from CPU or add queue delay to the action timer. Owner plus
kernel CPU rose to 3.314 ms per map from 2.600 inline, before other pool work.

| Arm | Owner / elapsed / process ms/t | Owner KiB/t | Peak MiB | Full mean / p50 / p95 / p99 / p99.9 / max ms | TPS |
|---|---:|---:|---:|---|---:|
| Native | 3.742 / 4.003 / 11.201 | 776 | 7,886 | 3.53 / 2.75 / 9.00 / 10.92 / 15.42 / 15.42 | 20.00 |
| Inline | 3.228 / 3.574 / 9.735 | 782 | 8,281 | 3.08 / 2.42 / 5.72 / 12.42 / 27.48 / 27.48 | 20.01 |
| 1 | 3.628 / 4.144 / 10.660 | 777 | 8,261 | 3.58 / 3.34 / 7.03 / 11.01 / 18.31 / 18.31 | 20.01 |
| 2 | 3.450 / 3.865 / 12.124 | 778 | 8,513 | 3.34 / 3.15 / 6.49 / 11.49 / 26.65 / 26.65 | 20.00 |
| 4 | 3.272 / 3.558 / 10.375 | 777 | 8,049 | 3.10 / 2.79 / 5.63 / 9.45 / 29.49 / 29.49 | 20.01 |

All scored arms recorded zero GC ms and zero ticks above 50 or 100 ms.
No machine or menu latency was sampled here. Cold native A/B/C recorded
2/6/1 ticks over 50 ms. A tick 120 and B tick 121 reached 164.6 and 204.9 ms
with 76.3 and 99.2 ms owner CPU and no reported GC. B's cold p95 was 42.49.
No other window exceeded 100 ms. There was no fixture travel or generation.
Several other benchmark clients ran throughout. Sampled one-minute host load
ranged from 27.39 to 89.47. Do not attribute a spike or a speedup to a
particular competing process.

**Decision:** one worker missed the all-positive rule despite a median
of +.347 ms/map above the .140 threshold. Full-window owner CPU was higher
than inline in all three launches. Two and four passed the per-map numerical
screen, but both used more process CPU overall than inline. With this load,
none qualifies as a controlled async win. The largest saving came from using
each corner's jitter more than once, which needs no worker. For an isolated
experiment use `/chronos apply explorer` and `/chronos workers 0`.

### Preview repeat

**One worker helped when creating a preview under lower load.** We repeated
the [same three orders](CHRONOS_LAB.md#explorer-map-previews) without changing
the algorithm or cadence. Across 45 windows, all 720 previews matched the
reference pixel for pixel at the same steps and coordinates. Each scored arm
rendered 96 previews in 960 ticks, about two per second. The other 15 windows
measure warm-up and drift. No workshop, players, travel, scheduled generation,
capture or census. Other Java clients overlapped the launches. Sampled
one-minute load ranges were 4.75–20.88, 4.30–9.50 and 6.77–15.23 on 16 cores.

| JVM | Inline controls ms/map | Absolute drift | Inline saved vs native | 1 vs inline | 2 vs inline | 4 vs inline |
|---|---|---:|---:|---:|---:|---:|
| A | 1.425 / 1.441 | .017 | 2.339 | +.495 | +.453 | +.429 |
| B | 1.632 / 1.575 | .057 | 2.394 | +.470 | +.485 | +.333 |
| C | 1.634 / 1.500 | .134 | 2.255 | +.466 | +.436 | +.540 |

| Per preview | Owner CPU / elapsed ms | Owner KiB | Accepted / late bands, total | Selection ms | Kernel CPU / unused ms | Summed queue ms | Lane copy µs |
|---|---:|---:|---:|---:|---:|---:|---:|
| Native | 3.839 / 3.837 | 681.7 | — | — | — | — | — |
| Inline | 1.510 / 1.508 | 701.1 | 0 / 0 | .661 | 0 / 0 | 0 | 0 |
| 1 | 1.033 / 1.080 | 688.2 | 671 / 1 | .137 | .599 / 0 | 2.309 | .805 |
| 2 | 1.052 / 1.052 | 688.3 | 664 / 8 | .131 | .603 / 0 | 1.235 | .608 |
| 4 | 1.076 / 1.088 | 688.5 | 660 / 12 | .138 | .652 / .005 | .875 | 1.083 |

Each worker arm also computed the first 96 bands inline. No jobs remained
outstanding at export. A late poll need not waste kernel CPU if the job never
starts. Owner plus measured kernel CPU was 1.632 ms per preview with one
worker versus 1.510 inline. This trades some extra computation for owner
headroom. It does not establish a reduction in total work. Allocation varied
sharply across JVMs (inline 232, 744 and 1,127 KiB/map), but one worker
allocated about 13 KiB less on the owner in each.

| JVM | 1 worker saved owner ms/t | Owner drift | Process saved ms/t | Full p95 inline / 1 worker ms | p95 drift ms |
|---|---:|---:|---:|---:|---:|
| A | +.049 | .065 | +.296 | 2.927 / 2.567 | .014 |
| B | −.024 | .169 | −.342 | 2.969 / 2.562 | .247 |
| C | +.088 | .095 | +.749 | 3.127 / 2.925 | .182 |

| Arm | Owner / elapsed / process ms/t | Owner KiB/t | Peak MiB / GC ms | Full mean / p50 / p95 / p99 / p99.9 / max ms | TPS |
|---|---:|---:|---:|---|---:|
| Native | 2.120 / 2.121 / 6.760 | 741 | 9,089 / 0 | 1.87 / 1.48 / 5.34 / 5.57 / 6.06 / 6.06 | 20.00 |
| Inline | 1.911 / 1.918 / 6.791 | 746 | 8,861 / 9 | 1.64 / 1.47 / 2.98 / 3.64 / 10.59 / 10.59 | 20.01 |
| 1 | 1.874 / 1.887 / 6.557 | 744 | 8,125 / 7 | 1.64 / 1.49 / 2.63 / 3.44 / 8.46 / 8.46 | 20.00 |
| 2 | 1.857 / 1.864 / 6.528 | 742 | 7,920 / 0 | 1.62 / 1.48 / 2.65 / 3.85 / 7.40 / 7.40 | 20.00 |
| 4 | 1.871 / 1.871 / 6.300 | 742 | 8,865 / 0 | 1.61 / 1.52 / 2.60 / 3.37 / 7.35 / 7.35 | 20.01 |

No scored or drift window exceeded 50 ms. Cold native maxima were 49.95,
17.98 and 55.42 ms. Only C tick 113 exceeded 50 ms (54.57 ms owner CPU,
no reported GC, no preview). No window exceeded 100 ms or p95 of 25 ms.
There was no inventory or menu probe. Full ticks with a preview used 3.250
ms owner inline versus 2.793 with one worker. Other ticks used 1.763 versus
1.771. The median per-preview saving cleared the .100 ms threshold and
the median p95 reduction (.360 ms) exceeded paired p95 drift (.182 ms).
The median whole-window owner saving (.049 ms/t) fell inside drift (.095).
Neither two nor four workers improved the median action saving over one.

Keep this result separate from the [contended trial](#preview-timing):
there one worker **raised** p95 in every JVM. No general TPS gain, sustained
machine saving or automatic worker-count choice follows from either trial.
The CSVs retain [the original](chronos-maps.csv) and [the repeat](chronos-repeat-maps.csv),
including all controls. Use `--timing --csv` as in the lab guide. Under
`/private/tmp/chronos4.0CLObWOx/`, repeat A/B/C are `chronos-dblrnr6g`,
`chronos-odtzd42a`, `chronos-3rjr1nu9`. See `repeat-maps-series.log` and
`repeat-maps-scored.json`. Same stopped save, seed 104729, build 2083 and
[switchback Core revision and jar hashes](#workshop-switchbacks), 625 loaded
entries. Pack A `aeb1d36a492aaa72857ee9bda1704dc3eeffc7fa`, B/C
`46808bce199cc25d70ea1ccc15c31190a14dc262`. All installed jar hashes matched.

### Production-only check

`coast-prod.path` (`chronos-pa1ws24o`) used the [KubeJS driver](CHRONOS_LAB.md#production-only-preview-check)
on the private dedicated server with the production jar and **no smoke jar**.
The log listed Auram 1.0.425. `javap -p -c` on the exported `MapItem.class`
showed plan creation and sampling at bytecode offsets 24 and 154. The export
`chronos/4745d08d-4974-463d-942e-dba037f9eb96.json` covered all ten lifetimes:
10 inline, 47 accepted from `Chronos-1` at the requested tick, 23 late and
recomputed immediately. No dropped spans, held bytes, running or queued jobs
remained. The console confirmed off and all dimensions saved. The driver
called the production method, not a simulated trade or a structure search.

### Mixed workshop and preview control

The [mixed command](CHRONOS_LAB.md#explorer-map-previews) ran 448 stations
and one new preview per second. Both apply arms enabled `pickup`, `bottles`
and `explorer`. Only the latter used the pool. All seven windows matched all
19 rasters. The cold native window started with 800 feeding transfers instead
of 832 and ended at 3,808 instead of 3,840. The strict scorer rejected that
pair. `--cold-first` reports it separately: 7.273 ms/t owner, 19.75 ms p95,
42.75 ms max. Every warm window matched both initial and final counts.
Each 380 ticks added 128 open, 256 unlocked, 128 unblocked and 3,008 feeding
transfers, plus 64 brews. That is 9.26 transfers and .168 brews per tick,
about 185 transfers and 3.37 brews per second. No travel or generation.

| 760 ticks per arm | Owner / elapsed / process ms/t | Owner KiB/t | Peak MiB / GC ms | Full mean / p50 / p95 / p99 / p99.9 / max ms | >50 / >100 | TPS | Read p95 µs | Owner ms/map |
|---|---|---:|---|---|---|---:|---:|---:|
| Off | 5.487 / 7.015 / 15.322 | 1,391 | 8,235 / 0 | 6.23 / 4.76 / 13.89 / 26.85 / 71.47 / 71.47 | 1 / 0 | 20.00 | 15.29 | 6.081 |
| Inline | 5.200 / 6.738 / 15.978 | 1,223 | 8,691 / 78 | 6.13 / 4.55 / 14.99 / 26.32 / 49.68 / 49.68 | 0 / 0 | 20.00 | 15.46 | 2.584 |
| One worker | 4.696 / 5.620 / 12.862 | 1,224 | 8,042 / 0 | 5.14 / 3.94 / 11.46 / 20.07 / 46.53 / 46.53 | 0 / 0 | 20.00 | 14.96 | 1.720 |

Of 266 optional bands, 178 arrived in time and 88 fell back immediately.
Kernel CPU averaged .897 ms/map including .213 unused. At one map per 20
ticks, the .864 ms/map owner difference accounts for only .043 ms/t, not
the .504 ms/t difference across whole windows. This single contended JVM
had no separate drift pair. Use it for coexistence, not profitability.

### Preview provenance

December 17, 2026. Same [hardware and JVM](#provenance), build 2083 and
stopped `native4` world, seed 104729. Core `60175bcafd7f07c621105d93cda360083f8d6326`
includes the final combined smoke option and nested preview test. The pilot
preceded the implementation. Pack `b2158986445214ffae7d31a26c6a0592b853eb68`
for the pilot, replay, timing A/B and production check, and
`ad8a3d940ef9b20f87c7413196be7cbb720c8cf1` for C and the mixed run. The three
timing launches matched installed jars. Smoke launches reported 625 loaded
entries, Auram 1.0.425 and smoke 1.0. The production-only launch manifest
omitted `chronos-lab.jar` and matched the other 567 staged jar hashes.

| Build | Production SHA-256 | Smoke SHA-256 |
|---|---|---|
| Native pilot | `77de47e79bed69c4ab415deec4ad887cbf966591c5cde24f9484efc5a892d882` | `6c38dcbeee59c26792d69f66b218fa3efd302922f0f098eee84d957d73b63528` |
| Replay, timing, production check | `34d586a522d47e981ed0e7e118523777ab095fc502be768d0018033126d1be3a` | `42e98b26eba5a0d48e393e6cfb709105fc68c08c4abbefb8ed42b60678e284d3` (except production check) |
| Mixed | `9581fe84581bc9cbfe97546fef63c9b668196af16111e777f6b0a0d75d6099e5` | `e68dce89f74dd9a33317165993043680b7983174ce7aec885cfed33b3de423c1` |

The mixed production archive differed only in its manifest. Only `ChronosLab.class`
changed in the smoke archive. Under `/private/tmp/chronos4.0CLObWOx`, pilot
`chronos-2rhd7pin`, replay `chronos-9z6x5bhk`, A/B/C `chronos-g_jq8mm2`,
`chronos-p0z2urpa`, `chronos-i2tf_bal`, and mixed `chronos-xtaozkhv` contain
the raw windows. See `coast-scored.json`, `maps-final.json`, `maps-series.log`
and `coast-mixed.json` there. The earlier `grid-proof.path` lacked inline
boundary-row reuse and is not the timing comparator.

## Chunk save screening

The historical integrated profiles showed one possible source of burst work.
In spark CPU capture #79 `idle_capture_2/server.sparkprofile` (2,345 ticks),
`Server thread` sampled 0.1501 ms/t inclusive in `ChunkSerializer.write`,
including 0.0461 ms/t in `PalettedContainer.pack`. The call path ran through
SmoothChunk's redirect in `ChunkMap.processUnloads`. Neither method appeared
on that thread in #99 `idle_capture_3/server.sparkprofile` (2,367 ticks) or
#104 `idle_capture_3/repeat/server.sparkprofile` (2,413 ticks). None of the
three sampled `renderBiomePreviewMap`. Sampling can miss short or rare work.

```sh
performance/perf inventory
performance/perf ingest
performance/perf report idle_capture_2 -n 3
performance/perf report idle_capture_3 -n 3
for source in 79 99 104; do
  performance/perf info "$source"
  performance/perf top "$source" --thread '^Server thread$' --by total --grep 'PalettedContainer.pack|ChunkSerializer.write|renderBiomePreviewMap'
done
performance/perf callers 79 --thread '^Server thread$' --frame PalettedContainer.pack --depth 13
```

The [dedicated census](CHRONOS_LAB.md#chunk-save-screening) observes writes
without requesting them. The existing production fast path already handles
single-value storage. For local block palettes, a worker could remap packed
indices in first-use order, but the owner would still need to copy the words,
validate them at use and resolve palette values. Count only later eligible
sections in each chunk for a design that computes the first one inline.

The first attempt (`chronos-cg_8l62q`, pack `1a42e178`) included two copies
of each workshop row per area. In the second window, a read loaded chunk
`[20, 0]` and the locked hopper no longer matched the original instance.
The station identity assertion stopped the run. Discard it. The repeat omits
stations, keeps LimitedChunks enabled and crosses the same empty-server limit.

| Off window | Full writes / active counters | Serializer CPU ms | Block calls / local sections / later | Raw bytes | Local / later CPU ms/t | Median later lead µs | Peak local CPU ms (counter) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Origin preparation | 1,344 / 40 | 380.833 | 30,224 / 8,618 / 7,276 | 20,905,424 | .03972 / .03238 | 100.2 | 12.767 (1,437) |
| Following window | 91 / 2 | 44.122 | 6,188 / 899 / 808 | 2,783,536 | .00545 / .00474 | 233.1 | 12.502 (5,794) |

| 3,050 ticks each | Owner / elapsed / process ms/t | Owner KiB/t | Peak MiB / GC ms | Full mean / p50 / p95 / p99 / p99.9 / max ms | >50 / >100 | TPS |
|---|---|---:|---|---|---|---:|
| Origin preparation | 3.265 / 3.785 / 83.693 | 1,654 | 10,615 / 103 | 3.01 / 2.03 / 7.20 / 23.65 / 46.87 / 55.18 | 3 / 0 | 20.00 |
| Following window | 1.787 / 2.255 / 10.380 | 913 | 10,412 / 0 | 1.97 / 1.45 / 2.39 / 15.16 / 43.78 / 379.02 | 2 / 1 | 20.00 |

**Keep serialization native.** Even the entire measured local packing cost
fell below 0.10 ms/t before copying, validation, dispatch or improving the
inline remap. The second window missed the 100 ms target at the first
autosave, tick 6,000 (171.51 ms owner CPU, no reported GC). All 91 observed
writes were at counters 5,794 and 5,795. No owner-side chunk packing was
observed at the spike. Profile other save phases before changing the codec.
The cause of the stall is unresolved. The counters include between-tick
work, and these instrumented windows are not a speed comparison.

December 17, same hardware, JVM and pack build as [Provenance](#provenance).
Fresh normal terrain, seed 104729, two areas, no players, two off windows
with 100 warm-up ticks each. Other benchmark clients ran concurrently.
Raw: `/private/tmp/chronos4.0CLObWOx/chronos-lpz6lnc0`. Pack
`76110523be88b533aaad92a3c44312ab1c1cfea9`, Core
`00f7c29bed08e5c03e930a8f698dad4950689bf1`. The 625 loaded entries included
Auram 1.0.425 (`4e5234f63ee54eaa94ee8f62a765918f4225bcbae00a2040e787cd9a7fc59e54`)
and smoke 1.0 (`a796fe4656f4d7e4de05a3e69e7e60996ed12c94efc6ab2457748540bb947890`).
Both SHA-256 values matched staging. Exported classes showed both probes
and the existing zero-bit shortcut. Neither window dropped writes. All
dimensions saved and the process exited normally.

### Who writes level.dat?

The pack already moves this write off the server thread. In the exported
`LevelStorageSource$LevelStorageAccess`, Fabric's registry save runs at entry
and `ForgeHooks.writeAdditionalLevelSaveData` runs before the temporary file
is opened. FastAsyncWorldSave cancels the original method at that point for
the non-null save tag and submits the write to its executor. The call to
`NbtIo.writeCompressed` in the original method is **not** evidence that the
owner compressed the file. Moving that call to Chronos would not remove the
cost of constructing the tag or writing a separate registry file.

```sh
cd /private/tmp/chronos4.0CLObWOx/chronos-2rhd7pin
javap -p -c '.mixin.out/class/net/minecraft/world/level/storage/LevelStorageSource$LevelStorageAccess.class'
```

The exported preview pilot, terrain census and repeat A all staged
`fastasyncworldsave-1.20.1-2.6.jar` with SHA-256
`31283f2d8ad9462cb9619cc1bd2e61afa24939b91dcf46c87d5495e3c61207f7`.
No Chronos save or compression hook was added.

### Natural autosave profile

The second sparse, two-area `off,off` run from `native4` reached the
scheduled save at server tick 6000. That tick took **306.55 ms** full,
294.27 ms owner CPU, with 170,670,304 owner bytes allocated, no reported
GC and no scheduled generation. A separate spike at tick 5727 took 425.74 ms
full and 98.76 ms owner CPU near the recording start. Do not charge that
spike to the save. Another Java workload was active. This is one diagnostic
run, not a timing comparison.

| 3,050 ticks each | Owner / elapsed / process ms/t | Full mean / p50 / p95 / p99 / p99.9 / max ms | >50 / >100 | GC ms | TPS |
|---|---|---|---:|---:|---:|
| First | 2.156 / 2.181 / 8.519 | 1.90 / 1.77 / 2.75 / 4.36 / 6.06 / 9.43 | 0 / 0 | 20 | 20.00 |
| Second | 2.331 / 2.557 / 16.111 | 2.25 / 1.69 / 2.51 / 11.93 / 67.07 / 425.74 | 6 / 2 | 17 | 20.00 |

Perfkit #3 `autosave/owner-save.jfr` recorded 424 `Server thread` CPU
samples over 23.995 seconds. Of 124 inclusive `saveEverything` samples,
72 passed through FTB Quests `worldSaved` → `saveNow` → `writeDataFull`,
including 59 in FTB Library `SNBT.write`. Another 37 passed through
`ForgeHooks.writeAdditionalLevelSaveData`, including 34 in registry snapshot
creation. No server-thread sample matched Deflater, GZIP or compression.
These are nested sample counts, **not** durations or proof of zero cost.
Neither a live quest save nor a mutable registry snapshot is a detached
vanilla kernel. Leave both alone. A separate investigation should compare
the first and subsequent autosaves before generalizing the quest result.

Raw run `chronos-u7kg7m9w` under `/private/tmp/chronos4.0CLObWOx`, same
pack, Core, smoke and loaded hashes as the terrain census. `workshop=0`,
`machines=0`, `villagers=0`, `drops=0`, `capture=0`, `warmup=100`, `ticks=3050`,
no save census. `profile-autosave.sh` started a 24-second JFR profile on the
isolated server about 14 seconds before tick 6000, requesting a 1 ms period
for execution and native samples. Recording SHA-1 from perfkit:
`8ea0738df2b20e923760bac81f18f152d7bdb6b7`.

```sh
export AURAM_BENCHMARKS=/private/tmp/chronos4.0CLObWOx/phase4-jfr
performance/perf inventory
performance/perf ingest
performance/perf report autosave
performance/perf info owner-save.jfr
performance/perf top 3 --thread '^Server thread$' --by total --grep 'save|write|Compress|Deflater|GZIP|Registry'
performance/perf tree 3 --thread '^Server thread$' --focus 'MinecraftServer.saveEverything' --depth 5
performance/perf callers 3 --thread '^Server thread$' --frame 'SNBT.write$|RegistryManager.takeSnapshot$' --depth 12
```

## Standalone replay

On December 18, 2026 the same production jars ran in a full dedicated
server and a hidden integrated client. Forge registered the command and
tick subscribers from `art.arcane.auramchronos`. Both debug logs show
`ChronosHopper` and `ChronosBottles` loading from `mixins.auramchronos.json`.
The client also loaded the hidden window hook from the separate smoke jar.
The production mod does not require the fixture.

Both launches ran `off,shadow,apply0,off` on two bases and 36 stations.
Each window had 100 warm-up and 420 measured ticks. All eight windows
matched on the 15,120 station observations and 411 interruption rows per
window. Each produced 8 open, 16 unlocked, 8 unblocked and 212 feeding
transfers, 4 brews and 16 workshop smelts. In each apply window the hopper
path reused geometry for 3,444 empty and 8 occupied searches. Stands reused
5,020 unchanged bottle checks and handled 20 changes. Neither path skipped
the ticker. No machine trace dropped a span.

The integrated player moved between furnaces 96 blocks apart. All 32
client menu requests opened, with 12 teleports and one nearby player on
all 1,680 measured ticks. The first menu took 600.74 ms. Client scheduling
is part of this measurement. It was not a 600 ms server tick.

| Window | Dedicated p95 / max ms | Integrated p95 / max ms | Client menu median / max ms |
|---|---:|---:|---:|
| Off, first | 3.20 / 59.94 | 7.23 / 83.71 | 53.42 / 600.74 |
| Shadow | 2.21 / 19.57 | 5.47 / 34.93 | 53.90 / 56.52 |
| Apply, no workers | 2.04 / 13.67 | 5.07 / 27.38 | 51.25 / 51.94 |
| Off, last | 2.17 / 10.72 | 4.59 / 21.77 | 53.87 / 54.77 |

Both ticks over 50 ms were the first measured tick of the first off window,
server tick 141. Neither recorded GC. Only the integrated one included a
teleport. No other active Java client appeared in the 15-second samples.
These are traced correctness runs, not evidence of cheaper ticks. Off alone
went from 5.45 to 3.82 ms of owner CPU per integrated tick. Repeat with
interleaved controls and tracing off before comparing speeds.

Reproduce with the [machine replay and visits](CHRONOS_LAB.md#machine-parity-and-restart).
Raw output under `/private/tmp/chronos-4b.GFE7TsMf`: `chronos-b6e_a543`
and `client-proof/minecraft`, 626 and 713 loaded entries respectively.
`dedicated.compare` and `client-proof.compare` match. `visits.log` includes
the per-window menu and whole-tick tables. Both used the M4 Max, 16 cores,
128 GiB, Temurin 17.0.18, 2–12 GiB, Minecraft 1.20.1, Forge 47.4.10,
pack build 2083 at `636bcffc211d216a2ec12b3bcebe18ce0f21311d`.

| Input | Source revision | SHA-256 |
|---|---|---|
| AuramChronos 1.0.0 | `e819ba152cd5db9a1e159762dedb5b69c3935e08` | `821db595089d4cfd5dfedf87e3d845882d4fe2daf132aa6f8d06ada4ed4cc781` |
| Smoke 1.0.0 | Same Chronos revision | `87d339be88f1cf7f5549f63032c755db8cb2503b9cea0c5df53b88a920fa9774` |
| AuramCore 1.0.426 | `9afe8f51715f38eded85fe6c47368af9a31ef86e` | `7f19a99df76e5b47cbdad54201aa736154560efa36acf9630e538dd5d8ee85f2` |
| Dedicated `level.dat` | Stopped `native4`, seed 104729 | `114e3d29bb439a1e7db259cbf4dd8b2f78f86017c9954afeebf2f21aadc2ded7` |
| Client `level.dat` | Same stopped seed as nearby player trials | `9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa` |

### Worker replay after extraction

`chronos-vw2wjk2b` under the same output root ran the [paired dedicated
replay](CHRONOS_LAB.md#run-a-paired-replay) on a fresh flat world, seed
104729, with `off,observe,shadow4,apply0,apply1,apply2,apply4`. The seven
windows each had 80 warm-up and 160 measured ticks. All six comparisons
matched the 495 native rows. The server used 104 villager item orders in
each of the one-, two- and four-worker windows. `--verify` found 35 pairs
of accepted calculations overlapping across chunks with two workers and
60 with four. No trace dropped a span. See `workers.compare`.

The initial off window missed both reliability targets. Full-tick p95 was
26.10 ms. Ticks 121, 146 and 198 took 104.78, 52.51 and 67.67 ms. None
recorded GC or a scheduled generation probe. Tick 121 used 14.71 ms of
owner CPU. The remaining delay is unattributed. No later window exceeded
50 ms. This run proves the worker path still works, not a speedup. The
short windows ran in fixed order during startup, with process CPU falling
from 183.62 ms/t in apply0 to 16.44 in apply1.

### Moving player and furnace menus

**Keep pickup and bottles opt-in.** On December 18 the [mirrored player
trial](CHRONOS_LAB.md#moving-player-and-furnace-menus) repeated the two-base
route without tracing. The new reads won in only one of three JVMs. The
median saving was .025 ms/t versus off and .101 versus prior. Against the
faster existing path in each JVM it was **−.127 ms/t**. Neither direction
nor magnitude cleared the original test: three positive results and a median
above both .10 ms/t and .177 ms/t of off/off drift. The second off control
was faster in all three launches. A small loss is not established either.

| JVM | Owner ms/t off / prior / apply0 | Middle off pair ms/t | Drift | Saved vs best ms/t |
|---|---|---|---:|---:|
| A | 3.192 / 3.040 / 3.167 | 3.004 / 2.876 | .128 | −.127 |
| B | 3.345 / 3.536 / 3.238 | 3.316 / 3.068 | .248 | +.107 |
| C | 3.185 / 3.452 / 3.351 | 3.122 / 2.945 | .177 | −.166 |

Each launch ran three warm windows, three comparison windows, two off
controls and the three comparisons in reverse. The first comparison was
off in A, prior in B and apply0 in C. Prior ran only the existing hopper
cooldown optimization. Apply0 ran only pickup shapes and bottle flags.
No workers ran. All 33 windows matched on starting and ending counts for
144 stations. After 100 settling ticks each window ran 420 measured ticks
with one nearby player, three teleports and eight furnace opens. That made
99 teleports and 264 opens including warm windows.

Each window transferred 32 items in open hoppers, 64 after unlocking,
32 after unblocking and 816 in feeding chains. It completed 16 brews and
64 workshop smelts, plus 12 outputs from the separate base furnaces and
smokers. At 20 TPS that is 2.248 transfers/t or 44.95/s, .038 brews/t or
.76/s, .152 workshop smelts/t or 3.05/s and .029 base outputs/t or .57/s.
The counts exclude 208 feeding transfers and 16 workshop smelts before
measurement. The [traced run](#standalone-replay) checks individual states
and wake timing. These timing windows check totals, not intermediate order.

| 2,520 ticks each | Owner / elapsed / process ms/t | Owner KiB/t | Peak MiB | GC ms | Full mean / p50 / p95 / p99 / p99.9 / max ms | Probe p95 µs | Menu median / p95 / max ms |
|---|---|---:|---:|---:|---|---:|---|
| Off | 3.241 / 3.279 / 62.529 | 963 | 10,967 | 65 | 2.92 / 2.73 / 4.80 / 5.75 / 15.48 / 30.90 | 13.83 | 52.19 / 56.08 / 256.64 |
| Prior | 3.343 / 3.373 / 65.209 | 969 | 10,985 | 48 | 3.00 / 2.75 / 4.96 / 6.25 / 9.99 / 25.65 | 14.58 | 52.07 / 55.34 / 56.79 |
| Apply0 | 3.252 / 3.270 / 63.986 | 935 | 10,992 | 45 | 2.92 / 2.72 / 4.83 / 5.85 / 15.06 / 23.03 | 13.79 | 51.83 / 55.82 / 55.93 |
| Middle off | 3.055 / 3.100 / 69.837 | 958 | 10,985 | 90 | 2.71 / 2.46 / 4.44 / 5.14 / 15.76 / 19.61 | 14.21 | 51.73 / 84.50 / 142.51 |

All four arms held 20.00 TPS to two decimals. No comparison or drift tick
exceeded 50 ms. The only tick over 50 ms was C's first warm window, tick
165 at 53.18 ms with 39.89 ms owner CPU. It recorded no travel, scheduled
generation or GC. No tick exceeded 100 ms. The worst window p95 was 13.51
ms. Process CPU and heap include the client. Apply0 allocated 28 KiB/t less
than off overall but 4 KiB/t more in C. There was no consistent tail gain.

Each menu column pools 48 requests, not window percentiles. The first off
windows had maxima of 617.21, 563.59 and 557.91 ms. After warm-up, two off
requests in A took 104.67 and 256.64 ms. One middle off request in each of
A and B took 105.89 and 142.51 ms respectively. No matching long server
tick explains those waits. The samples do not isolate a client cause or
establish a menu speedup.

[Per-launch results](chronos-workshop-moving.csv) use the [standalone
jars, client seed and hardware](#standalone-replay) on pack build 2083,
`42daafe3f48bbb6e0831791767a50c9e672b8089`. All three launches loaded 713
entries. Debug logs show `ChronosHopper` and `ChronosBottles` from the
production mixin config. The 15-second samples showed no other game JVM.
One-minute load ranged from 3.02 to 7.99, 3.89 to 9.92 and 5.09 to 15.46.
Raw output in `/private/tmp/chronos-4b.GFE7TsMf`: `moving.sh`,
`moving-{A,B,C}/minecraft`, corresponding `.load` and `.visits` files,
`moving-ABC.json` and `moving-ABC.log`.

## Blocked barrel scan

**Keep the native fullness check.** In the workshop JFR, 204 of 266 server
thread samples under `HopperBlockEntity.ejectItems` went through Forge's
insertion hook. Another 24 went through destination lookup. Only 38 went
through stream evaluation, including the live inventory reads. These are
inclusive samples, not milliseconds or an estimate of removable work.

The [smoke probe](CHRONOS_LAB.md#blocked-barrel-scan) keeps Forge and the
destination lookup. It changes only the fallback fullness test for exact
vanilla hopper and unsided barrel pairs registered in the blocked row.
`slots` uses a loop in slot order instead of `IntStream.range` and
`allMatch`. Both paths read the current count and stack limit. We checked
the transformed hopper in the replay. The installed brazier exception
does not apply to these barrels. No worker or inventory cache participates.

### Replay and controls

The first replay matched station states but lacked site traces. The second
retained warm-up progress. Its first off window started with 44 feeding
transfers and no smelts instead of 52 and 4. Even the two off windows
disagreed on 4,612 observations. Neither run qualified as proof.

Resetting after warm-up gave identical starting states. Each window of
`off,apply0,slots,off` matched on all 15,120 observations across 36 stations
and 420 ticks. Each produced 8 open, 16 unlocked, 8 unblocked and 212 feeding
transfers, 4 brews and 16 smelts. The two enabled windows each reused 3,444
empty and 8 occupied pickup shapes, reused 5,020 bottle checks and saw 20
changes. Each window recorded 1,616 full results in 1,680 blocked hopper
visits. Only `slots` ran the direct loop. Forge handled all eight successful
transfers, each followed by seven cooldown ticks. This verifies the wakeups
but does not exercise an early return from the direct loop. The four hoppers
refilled their barrels on measured ticks 28, 29, 46 and 47, then 68, 69, 86
and 87. The scorer checks slot 0, the remaining carrots and the cooldown
on every tick, even if all four modes agree.

For timing, keep the warm-up progress and require identical starts and
block endpoints in every scored window. Each dedicated JVM warms `off`,
`apply0` and `slots` before eight [mirrored windows](#workshop-switchbacks).
Each window has 100 settling ticks and 380 measured ticks. Change arms every
19 measured ticks. `control` duplicates `apply0`, with pickup and bottles
enabled and zero workers. `slots` adds only the loop. All arms pay for the
probe. Count switch ticks in the primary result. Require a saving against
`apply0` in all three JVMs and a median above both .10 ms/t and the median
absolute difference between identical arms. A win against off alone cannot
distinguish the loop from the two production reads.

### Timed results

Each arm in each JVM saw 279,552 full-barrel checks in 760 ticks. The 384
blocked pairs were part of 3,456 stations across two bases. All 480 scored
block endpoints matched at corresponding steps, including the scan counts.
Each arm completed 1,536 open, 2,880 unlocked, 1,536 unblocked and 36,096
feeding transfers, 768 brews and 2,304 smelts per JVM. At 20 TPS that is
55.33 transfers/t or 1,106.5/s, 1.01 brews/t or 20.2/s and 3.03 smelts/t
or 60.6/s. No player, per-site census or per-tick replay ran during timing.

| JVM | Owner ms/t off / apply0 / slots / control | Saved vs apply0 | Baseline drift | Saved vs faster baseline | Saved excluding switches |
|---|---|---:|---:|---:|---:|
| A | 5.008 / 4.802 / 4.834 / 4.922 | -.032 | .120 | -.032 | -.030 |
| B | 4.787 / 4.629 / 4.529 / 4.598 | .100 | .0315 | .069 | .106 |
| C | 5.167 / 5.009 / 4.973 / 5.010 | .037 | .0004 | .037 | .028 |

The median saving was .037 ms/t against `apply0`, below .10 ms/t and
close to .0315 ms/t of drift. A lost time. Choosing the faster identical
baseline gives the same median. Dropping switch ticks gives .028 ms/t.
The .195 ms/t saving against off includes the existing pickup and bottle
changes. The loop cut allocation by 74 KiB/t against `apply0`, but the
native arms also pay for calling the original through the smoke wrapper.
Do not treat that difference as the cost of streams in the released jar.

| 2,280 ticks each | Owner / elapsed / process ms/t | KiB/t | Peak MiB | GC ms | Full mean / p50 / p95 / p99 / p99.9 / max ms | TPS | Read p95 µs |
|---|---|---:|---:|---:|---|---:|---:|
| Off | 4.988 / 5.007 / 9.540 | 5,727 | 10,122 | 5 | 4.79 / 3.69 / 8.94 / 11.93 / 16.39 / 18.47 | 20.02 | 8.25 |
| Apply0 | 4.813 / 4.835 / 9.677 | 4,722 | 10,105 | 29 | 4.63 / 3.56 / 8.87 / 11.88 / 15.45 / 21.41 | 20.01 | 8.08 |
| Slots | 4.778 / 4.793 / 9.050 | 4,648 | 9,957 | 10 | 4.59 / 3.54 / 8.73 / 11.37 / 14.92 / 17.19 | 19.98 | 8.25 |
| Control | 4.843 / 4.855 / 9.428 | 4,728 | 10,041 | 15 | 4.64 / 3.56 / 8.84 / 11.20 / 14.93 / 23.44 | 20.01 | 7.92 |

No scored tick exceeded 50 ms. Three first-off warm ticks did. A tick 147
took 52.84 ms and C tick 143 took 58.58 ms, both with similar owner CPU.
C tick 166 took 51.43 ms with 24.03 ms of owner CPU and 25 ms of recorded
GC. None recorded scheduled generation. No tick exceeded 100 ms. Worst
window p95 was 14.79 ms. The short intervals fluctuate around the 20 TPS
cap. There is no evidence of higher throughput.

On December 18, 2026 all launches used the [standalone hardware, JVM,
Core jar and stopped dedicated seed](#standalone-replay), pack build 2083
at `6bac7ae70273922a2248d81ca537330d776f5d25`. All loaded 626 entries.
The logs show `ChronosHopper`, `ChronosBottles` and `ChronosContactProbe`.
The 12-second samples showed only the lab JVM and an idle Gradle daemon.
One-minute load ranged from 3.53 to 8.04, 3.20 to 6.03 and 3.51 to 6.94.

AuramChronos `8fc4dfab73d10f67acce13c0005a8d36b9f51f35` produced lab
SHA-256 `8bd98ae081d7a0b7ee77138e1f136e0ef7b439a7839846a07d50632222abedc0`
and smoke `e795651cbddc71a2af2515a132a9c84b834964c70366d2e0155da625bebddb75`.
All 149 production archive entries matched the release byte for byte.
Only the smoke jar contains the alternate loop.

[Per-launch results](chronos-workshop-barrels.csv) include both samples.
Raw output under `/private/tmp/chronos-4c.m4JAnkeC`: rejected replays
`chronos-ohghl7qy` and `chronos-t94dysgi`, reset replay `chronos-tzj0vgry`,
then A `chronos-90bjidbz`, B `chronos-5bi10a1p`, C `chronos-u60gjmet` in
[lab order](CHRONOS_LAB.md#blocked-barrel-scan). See `proof3.json`,
`scored.json`, `run.sh`, `A.load`, `B.load`, `C.load` and `eject-tree.txt`.
The last is the `workshop/owner.jfr` server thread tree for
`HopperBlockEntity.ejectItems`, depth 4, minimum .15 percent.

## Held map survey

On December 18, 2026 a player carried a fresh filled map between two
workshops. This exercises `MapItem.update`, **not** explorer previews.
Across 420 updates of a scale-0 map, Chronos reused 437,916 of 444,281
corner choices. The owner still queried the live biome source on every
read. Every ordered block position, chosen source position and map pixel
matched a recording made before the new hook. All 59,224 reads on the
scale-2 control stayed native. This is a flat route, not a test of hills
or many players carrying maps at once.

The [matched trials](https://github.com/AuramMods/AuramChronos/blob/43d457c319c7ac54da4a37e8e668a9d19a07185f/tools/survey.md)
separate the cost of equipping the map from the next 419 updates. With
zero workers the map method saved a median .141 ms per later update. One
worker computed three strips on the equip tick and **nothing** on those
later ticks. All 18 scored strips arrived in time across three JVMs, but
first-update CPU savings versus inline were −.104, .110 and 2.040 ms.
Duplicate inline pairs differed by .089, .091 and 2.066 ms respectively.
The full equip tick took longer with one worker in every JVM, by a median
1.957 ms. Whole-window CPU differences were smaller than median control
drift. Do not count the reuse saving as a worker win.

All 264 menu requests opened without a competing game. Scored ticks stayed
below 50 ms, but the initial off window exceeded 100 ms on first equip and
travel in every launch. The worst of those three ticks took 140.517 ms.
With a competing game one additional launch lost owner CPU with a worker
and another missed two menu requests. Neither contributes to the medians.

The [production-only check](CHRONOS_LAB.md#production-only-survey-check)
also consumed three `Chronos-1` strips on the original tick. Two updates
at another center ran natively. In that same session pickup saw an item
after empty reads and brewing saw the changed bottle state. The barrel
received one carrot. No smoke jar, worker debt or dropped spans. This was
a functional check with a scripted, unconnected player, not a benchmark.

Use the [survey lab](CHRONOS_LAB.md#held-map-survey) and the trace viewer
to distinguish timed jobs from untimed per-update counts. Use zero workers
for this experiment. If new eligible maps recur in normal play, measure
cold and reused pools in the same session before changing dispatch again.

### Standalone inputs

The held map and machine repeats used Auram build 2083 at
`3230ad11d41f521c95db874ea1d41009a139dadd`, the [standalone machine,
JVM, Core jar and two stopped seeds](#standalone-replay), and an unreleased
AuramChronos source build. Both seeds use 104729. View and simulation
distances were 5 on the hidden client and 4 on the dedicated server. The
client was capped at 60 FPS. The local jar version still reads 1.0.0.
Build with `./gradlew clean build --offline --no-daemon` in AuramChronos.

| Input | Revision or SHA-256 |
|---|---|
| AuramChronos source | `43d457c319c7ac54da4a37e8e668a9d19a07185f` |
| Production | `1e4aa8d35a57f0303f6f7f768d2020b0e84106d9723e157892697b926ca90002` |
| Separate smoke jar | `301bf47ed018b2847758c26199dc650f403bbd4a4269ec80cb5bcb7160e808cd` |

Local root `/private/tmp/chronos-4h.GHwSAeWG`: integrated `proof2`,
`A`, `B`, `C`, `B2` and `C2` with 713 loaded entries. The matched proof
is `proof2.final.json`. See `C.driver.log` for the failed interaction
check. `chronos-dtux1vgs` is the dedicated production-only run.

## Standalone workshop switchbacks

Repeat the [workshop switchbacks](CHRONOS_LAB.md#workshop-switchbacks)
with the [standalone inputs](#standalone-inputs), one full dedicated server
at a time. No player, span capture, census or profiler. Each launch loaded
626 entries, including the smoke fixture. `off` and `control` disable
Chronos. `prior` applies only hopper cooldown. `apply0` applies only pickup
geometry and bottle flags. No site dispatches work in this comparison.
All arms use the same jar, so this does not measure the cost of installing
the mixins. Use the [individual family trials](#isolated-family-timings)
and [standalone replay](#standalone-replay) for attribution and state checks.

Each JVM warmed off, prior and apply0. The next four windows used rows
0123, 2031 or 3210 for A, B or C, followed by the reverse. Each window
had 100 settling ticks and 20 blocks of 19 measured ticks. Include every
switch in the primary comparison. Excluding boundary ticks gives 720
instead of 760 ticks per arm. Require positive savings against the faster
of off and prior in all three JVMs and a median above both .100 ms/t and
the absolute off/control drift.

At 3,456 stations all scored initial counts and block endpoints matched.
Each arm per JVM recorded 1,536 open, 2,880 unlocked, 1,536 unblocked and
36,096 feeding transfers, plus 768 brews and 2,304 smelts. At 20 TPS that
is 55.33 transfers/t (1,106.5/s), 1.01 brews/t (20.2/s) and 3.03 smelts/t
(60.6/s). The probe measures completed actions, not skipped tickers.

| JVM | Owner ms/t: off / prior / apply0 / control | Saved vs best | Drift | Saved excluding switch ticks | One-minute load |
|---|---:|---:|---:|---:|---:|
| A | 5.213 / 5.320 / 5.040 / 5.142 | .173 | .072 | .176 | 3.62–17.76 |
| B | 5.675 / 5.706 / 5.770 / 5.705 | −.095 | .030 | −.097 | 3.27–8.42 |
| C | 4.944 / 4.952 / 4.721 / 4.847 | .223 | .097 | .221 | 4.42–11.53 |

A, B and C failed the consistent-direction test. All three allocated less
on the owner, by 964, 943 and 959 KiB/t versus off. No scored tick exceeded
50 ms. The cold off windows in A and C included ticks 142 and 148 at
59.64 and 54.25 ms, without recorded GC or generation. No window had p95
above 14.75 ms. The 15-second samples showed Gradle activity before A's
scored windows. Another JVM was busy from the first scored window of B
(09:02:19 EST) through C's startup (09:07:20). A separate, short-lived
JVM appeared during C's fifth indexed window at 09:10:06. Timing overlap
does not establish why B lost.

The ordinary and sparse controls used order A. At 144 stations each arm
completed 64 open, 128 unlocked, 64 unblocked and 1,504 feeding transfers,
32 brews and 96 smelts. Owner CPU was 2.176 / 2.157 / 2.132 / 2.158 ms/t.
The .025 ms/t saving was below .100 ms/t, with .018 ms/t drift. One-minute
load ranged from 5.73 to 14.99. A busy external JVM overlapped the run from
09:12:36 to 09:17:37. With no stations, the same four arms measured
1.677 / 1.658 / 1.632 / 1.665 ms/t with .012 ms/t drift. There were no
machine actions to credit. Load was 4.18–23.17 with a short burst of other
JVM activity at 09:22:38. Neither control had a tick over 50 ms.

Across the three dense launches, pooled full-tick p95 / p99 / max in ms
were 9.61 / 12.72 / 28.15 off, 9.33 / 12.63 / 24.87 prior,
9.78 / 13.42 / 20.97 apply0 and 9.60 / 13.06 / 26.22 control.
All four averaged about 20 TPS. The [per-launch CSV](chronos-workshop-standalone.csv)
includes both scoring windows. CPU, elapsed time and owner allocation are
per tick. GC is total ms, heap is peak MiB and read p95 is in microseconds.
The raw directories under `/private/tmp/chronos-4h.GHwSAeWG` are
`chronos-s9qa6dy6`, `chronos-c9p5f137`, `chronos-w28iln0r`,
`chronos-4ae8w32g` and `chronos-xpl5oyku` in A, B, C, ordinary, sparse order.

## Idle body replay

The [dedicated replay](CHRONOS_LAB.md#idle-body-replay) tested whether a
machine could omit its entire native body **on the current call**. The
level still walks the list. Sable's plot check, eligibility, Forge timing
and the outer ticker still run. Nothing sleeps across ticks. No worker,
deadline, distance filter or catch-up is involved.

`campfire` accepts only a regular vanilla campfire. Lit fires need four
canonical empty slots. Unlit fires need four zero progress counters, even
when no food is visible. `standby` requires zero brew time, exactly 20 fuel,
the canonical empty ingredient and unchanged bottle flags. At that fuel
level the installed Deep Aether and Extra Alchemy hooks do not refuel.
An empty ingredient stops the recipe path. Recheck transformed bodies and
head hooks if the mod set changes. A soul campfire stays native.

Four windows ran off, shadow, apply with zero workers, then off. Each reset
32 stations across two bases after 40 warmup ticks and measured 420 ticks.
Every window matched on 13,440 station observations, eight completed brews
and 432 scripted control rows. Shadow predicted the same calls that apply
omitted. Independent method-entry probes counted every body in shadow and
both off windows. Timings here include tracing and probes, not net savings.

| Row | Visits in apply | Native entries | Bodies avoided | Ticker µs/t, first off / apply / last off |
|---|---:|---:|---:|---:|
| Empty stand | 3,360 | 8 | 3,352 | 2.76 / 2.25 / 2.11 |
| Bottle removal and replacement | 3,360 | 24 | 3,336 | 5.89 / 4.07 / 3.32 |
| Active brew and partial fuel | 3,360 | 3,360 | 0 | 21.13 / 13.49 / 14.88 |
| Lit and unlit fires | 3,360 | 240 | 3,120 | 4.04 / 2.57 / 1.97 |

The scripted controls made 429 guard calls at one position in one server
tick across six machine lifetimes. A bottle change or food insertion ran
the native body immediately, including after an earlier quiet call. The
replay checked in-place edits, a cached handler, menu and comparator state,
brew cancellation, replacement, saved progress and all eight unsupported
soul fire calls. An earlier run with `settled=true` started the first off
window at 367 brew ticks instead of 360. Reject its 2,912 differing brew
observations rather than comparing different ages.

On a separate production-only server the stand and two campfires received
84 visits each. The trace changed from `body-avoided` to native `BOTTLES`,
`INPUT` and `COOLING` on the respective edits. The stand and cooling fire
returned to quiet. Block data showed a water bottle and cooking progress
of 51 and 0. The exported classes contained the three ticker wrappers.
Chronos was off before and after the test.

### Cost with tracing off

One diagnostic launch ran all nine rows at 3,456 stations with no player,
capture or census. Warm off and apply once, then score off, apply, apply,
off. Each window had 100 settling and 380 measured ticks. Owner CPU in
order was 6.198, 5.550, 5.394 and 5.778 ms/t. The difference was .516 ms/t,
but off alone drifted .420 ms/t. A competing JVM exited and another started
during the scored windows. The sample cannot separate that change from the
guards. The worst tick was slower with apply. Keep both sites experimental.

| Per arm, 760 ticks | Off | Both guards, zero workers |
|---|---:|---:|
| Owner CPU / elapsed / process CPU, ms/t | 5.988 / 6.011 / 12.433 | 5.472 / 5.512 / 11.300 |
| Full tick p50 / p95 / p99, ms | 4.403 / 10.695 / 13.734 | 4.033 / 9.867 / 13.933 |
| Full tick p99.9 / max, ms | 18.269 / 18.269 | 25.702 / 25.702 |
| Ticks over 50 / 100 ms | 0 / 0 | 0 / 0 |
| Owner KiB/t / peak heap MiB / GC ms | 5,644 / 9,028 / 0 | 5,611 / 9,192 / 0 |
| Owner read p95, µs / TPS | 9.71 / 20.00 | 8.92 / 20.00 |

Each scored window started with the same counts and recorded 21,024
transfers, 384 brews and 1,152 smelts. The read probe is not a player
interaction. This screen compares two settings of the same instrumented
jar, not the cost of installing the mixins or the best Phase 3 path.

December 18, 2026, Auram build 2083 `bdad919628354d7ac227e16bfd33320536e9917d`,
[same hardware, JVM, Core and dedicated seed 104729](#standalone-replay),
626 loaded entries with the fixture. AuramChronos source
`c212137727afdd01a6becf7bb6ce225e22a51885`, unreleased 1.0.0 production
SHA-256 `f0a435108056ba548c93ae51a3c7e87c959764f8fa585412f7242e8a4fcdd87d`,
smoke `bf3238234995826becb831f4e73731be16521b37e3e59132b1098a67e43a81ff`.
Raw data in `/private/tmp/chronos-idle.mb1Zz0hl`: rejected `chronos-0xki8bcf`,
reset `chronos-o4_6svk8`, production `chronos-6kd_vmn3`, timing `chronos-2yh4l8y9`.
`run.sh`, `production.py`, `timing.load`, `verified.json` and `timing.json`
record the commands, host samples and comparisons.

## Bound campfire replay

**The probe predicted 876 quiet calls and removed zero visits.** It tests
one question: can an empty lit campfire tell when it needs attention again
without reading all four slots on every call? It does not yet answer how to
remove the machine from the level's tick list or whether that would pay.

The [replay](CHRONOS_LAB.md#bound-campfire-replay) used the same two bases,
32 stations and 420 measured ticks as the idle body test. Off, shadow,
apply with zero workers and off agreed on all 13,440 station observations
per window, 432 scripted rows and eight brews. The off windows kept the
normal slot list. Only the middle windows instrumented the fixture's
regular campfires. Each recorded 3,360 bound visits and 3,360 eligible
calls. Shadow entered all 3,360 native bodies. Apply entered 120 because
the existing guard omitted 3,240, **not** because of the probe. This
fixture feeds only two fires instead of four. Don't add these counts to
the earlier trial or compare their timings.

| Prediction in each middle window | Calls | What happened |
|---|---:|---|
| `CHECK` | 2,474 | Cold binding, occupied fire or unlit control. Inspect normally. |
| `SLEEP` | 876 | The earlier proof still held. All 876 live guards saw a quiet cook call. |
| `WRITE` | 4 | Two food insertions at step 24 and two insert/remove pairs at 64. |
| `DUE` | 6 | The two still-lit fires reached their next checks at 164, 264 and 364. |

At bound ticker entry the probe compares a slot-list write stamp with
the last verified stamp. Every successful `set` changes the stamp, even
when a second write restores the original value. The prediction belongs
to one binding. Only a verified call with four canonical empty slots on
a lit regular fire can authorize the next 99 eligible calls. Before the
installed ticker runs, the lab checks each prediction against the actual
block and inventory. It never cancels dispatch. Separate in-memory checks
exercise retained views, in-place stack changes, clear, load and a fresh
binding. These checks do not count as gameplay calls.

The first attempt failed in warmup with an unmatched bound entry. A visit
can return before calling the ticker. The corrected probe disarms on that
return, starts observing after reset and counts bound entries separately.
The scorer rejects mismatched counts in this controlled replay. It also
rejected a missed double write, a missed deadline and a probe in an off
window when tested against altered copies of the records.

This is still a check at every visit, not a wake notification. The changed
list class is test instrumentation, not a guarantee that every installed
mod reports its writes. The trial does not establish that Sable, Forge
timing, TT20 extra calls, eligibility changes or other callbacks can be
bypassed. Do not install this observer in production.

December 18, 2026, build 2083, pack `ea91b253f0e684e1a13b3bb1b6091a32ace6bab3`,
[same hardware, Java and stopped dedicated seed](#standalone-replay), 627
loaded entries. Core 1.0.427 SHA-256
`0e288547bd3bf43edd8a7fdbd70521b835b4c79a63e3054c0209f46014f10603`.
AuramChronos `0c3b7ea815a3504c92275942bfba0f1d65859194`, production
`95ca6a4d497667b262817429f101c8a91504ddc00794cebe712d96e585332f18`,
smoke `0f5bd0ff6b85c075e20799de31f59e38ec2ad703cb2e197e198d69696205ccb2`.
`/private/tmp/chronos-dispatch.TIEZnxqt` holds `run.sh`, failed `chronos-utt12tdt`
on the previous pack, `chronos-sfy51imw`, `proof2.load` and `proof2.json`.
These runs establish no performance gain.

## Bound dispatch replay

This [source-only experiment](CHRONOS_LAB.md#bound-dispatch-replay) moves
the decision one call earlier. The level still visits every wrapper in
order. A quiet machine can now bypass the bound ticker rather than just
returning early inside the machine body. No clock advances, no work queues
up and no worker participates.

Off, shadow, apply with zero workers and off matched at every one of 13,440
observations per window. Each completed eight brews and matched all 437
scripted rows. The lab counted wrapper visits, bound entries, calls into the
machine ticker and native body entries independently. In this replay each
bound entry led to one machine call. Shadow ran every body and predicted
exactly the bound skips recorded in apply.

| Apply, 32 stations over 420 ticks | Wrapper visits | Bound calls skipped | Body only avoided | Native bodies run |
|---|---:|---:|---:|---:|
| Empty stand | 3,360 | 3,352 | 0 | 8 |
| Bottle removal and replacement | 3,360 | 3,336 | 0 | 24 |
| Active brew and partial fuel | 3,360 | 0 | 0 | 3,360 |
| Lit and unlit fires | 3,360 | 882 | 2,358 | 120 |

An empty lit regular fire arms its proof at the normal guard. Every write
through its fixed list revokes that proof, even insertion and removal before
the next call. The changed fire runs the guard again. A new binding or
session cannot reuse the proof. Unlit fires still get bound calls. Stands
check live counters, ingredient and bottle flags at each visit. These are
the [same quiet conditions](#idle-body-replay) with different input edits
on half the lit fires, so do not subtract totals across the two replays.

Alongside the 429 direct same-tick controls, the wrapper script skipped
four calls, then woke on food insertion, a retained sublist write, loading
food and extinguishing. A replacement cooked on its first call. The first
attempt failed in the off control because saved progress arrays still
aliased the live fire. Copying both test snapshots fixed that fixture.

The exported production wrapper branches around its current bound call.
Level iteration, Sable checks, removal and rebinding stay intact. The gate
requires the installed guard, matching modes, a matching valid block state,
no pending invalid-state warning, inactive profiler and disabled Forge
timings. The bound method normally checks chunk eligibility and may return
without ticking. A bypass counts a bound call, **not** proof of an eligible
gameplay tick saved. TT20 can repeat the same ticker inside the bound call.
Only an effect-free operation may bypass those repeats. Audit these hooks
again if the pack changes.

With no smoke jar, each of three test positions recorded 87 decisions.
The stand skipped 85 calls and updated bottle flags twice. The lit fire
skipped 36 calls and cooked for 50 after insertion. The unlit fire took
six native cooling steps to reach zero. The operator exported the trace
and disabled Chronos. No smoke mixin supplied the production behavior.

December 18, 2026, build 2083, pack `cbfbbe5973783527e3954e2c5cfd2de7f3e9153f`,
[same hardware, Java and dedicated seed](#standalone-replay), 627 entries
with smoke. Core 1.0.427 SHA-256
`0e288547bd3bf43edd8a7fdbd70521b835b4c79a63e3054c0209f46014f10603`.
AuramChronos `589b975cedd9cbc693f58859e8b09fe2d505fa73`, production
`98efea3159aa318f5d081de3684bf19c73ded79e19a5c4ffc5d3d8100a18ac23`,
smoke `d72b69eb6c55d175c0c2b9702e3881881d07bb644f5e56d603abb7714a07b92b`.
Local root `/private/tmp/chronos-gate.LszyUoVY` contains `run.sh`, failed
`chronos-a7g6w1pw`, replay `chronos-xu_ns_a2`, `proof2.json`, production
`chronos-jn_25dyk`, `production.py`, `prod.log` and the two HTML excerpts.

### Dispatch cost with tracing off

**No demonstrated speedup.** On the same stopped seed, a single launch
at 3,456 stations saved .144 ms/t of owner CPU, less than the .224 ms/t
difference between the inline controls. The worst tick was 1.03 ms longer.
The prior guards already omitted the quiet bodies. The comparison measures
the additional dispatch change, not a worker or the cost of installing the
mixins. No player or active competing Java client appeared in the samples.

`chronos-c9ua89cg`, `timing.load` and `timing.json` record the seven windows.
Each had 100 warmup and 380 measured ticks. Warm off, inline and apply once,
then score inline, apply, apply, inline. Owner CPU in that order was 5.365,
5.342, 5.324 and 5.589 ms/t. Each scored window finished 384 brews, 1,152
smelts and 768 open, 1,440 unlocked, 768 unblocked and 18,048 feeding
transfers. No census, span capture or per-tick state replay ran during timing.

| 760 ticks each | Owner CPU / elapsed ms/t | Process CPU ms/t | Full tick p50 / p95 / p99 / p99.9 / max ms | Owner KiB/t | Peak heap MiB | Read p95 µs |
|---|---:|---:|---:|---:|---:|---:|
| Body guards | 5.477 / 5.498 | 10.901 | 4.40 / 10.10 / 12.90 / 14.53 / 14.53 | 5,500 | 9,587 | 7.42 |
| Guards plus dispatch | 5.333 / 5.344 | 10.639 | 4.38 / 9.35 / 12.47 / 15.55 / 15.55 | 5,496 | 9,523 | 7.63 |

Both stayed near 20 TPS with six milliseconds of GC and zero ticks over
50 or 100 ms. These windows give no evidence about a busy player, a stalled
server or the cost of removing machines from the active list.

## Sleep and wake replay

**The level really skipped visits. The server did not get measurably faster.**
Only an exact, lit, regular campfire with four canonical empty slots can
park. The first quiet call establishes the inventory proof. A subsequent
quiet dispatch marks the current slot. `TickOrder` jumps to the next awake
slot in the level's normal pass. It never removes the wrapper from the
public list. Other readers, direct calls and pending additions still use
Minecraft's order. No worker runs a live ticker or advances a timer.

The transformed loop drains Forge's fresh and pending lists, checks removal
and position, then checks block and Sable plot eligibility before dispatch.
This experiment relies on those eligibility checks having no required
effect for a sleeping fire. Recheck them on pack changes. Inventory writes
and lifecycle hooks clear the sleep bit. A shifted list, invalidated session
or active timing observer restores visits. Unlit fires and brewing stands
have externally writable state and cannot park on this proof.

The [four-window replay](CHRONOS_LAB.md#sleep-and-wake-replay) compared off,
shadow, apply with zero workers, then off. Each window matched 13,440
station observations, 444 control rows and eight completed brews. The
independent iterator probe saw 3,360 campfire visits in each control and
2,492 in apply. The missing 868 slots matched quiet calls in shadow. Of
the remaining visits, 14 skipped bound dispatch, 2,358 avoided only the
body and 120 ran native code. Stands kept all 10,080 visits, skipped 6,688
bound calls and ran all 3,360 active brewing calls. Server-wide totals
include other fires: 9,175 visits skipped, 98 parks, four write wakes,
two lifecycle wakes and three list resets. Parks overlap dispatch skips.

Two live tickers bracketed a separate fire. Food inserted before its turn
cooked on step 4. Food inserted after its turn on step 9 first cooked on
step 10. Extinguishing before its turn cooled progress from 8 to 6 on step
14. Replacement on step 20 left the new fire at zero until step 21. The
scorer requires the parks and intervening gaps as well as these outcomes.
The first off-control fixture omitted the cooling total and vanilla clamped
progress to zero. The corrected fixture sets the total to 200 in all modes.

Without smoke, a fire went 37 intervening ticks without dispatch before
food woke it. Disabling sleep restored 30 consecutive decisions. Enabling
it again produced one guard, one park and one dispatch decision. On a
separate production-only server, save and removal of the force-load ticket
made `execute unless loaded` succeed. The old fire parked at tick 13 with
lifetime 27. The reloaded fire got lifetime 28 at tick 96, parked at 97 and
ran native cooking at 155 after insertion. Its saved progress went from 0 to
51. This checks one unload and reload, not arbitrary mod lifecycle hooks.

### Cost of skipping visits

One launch with 3,456 stations, no nearby players or competing game JVMs,
zero workers and no tracing, census or iterator probes. Each window warmed
for 100 ticks and measured 380. Warm off, bound and sleep, then score bound,
sleep, sleep, bound. Owner CPU was 5.060, 5.086, 5.053 and 4.878 ms/t.
Sleep used **0.100 ms/t more** than bound dispatch, within the 0.182 ms/t
control difference. Both sleep windows recorded 47,208 skipped server visits,
308 parks and 192 write wakes. Each scored window finished 384 brews, 1,152
smelts, 768 open, 1,440 unlocked, 768 unblocked and 18,048 feeding transfers.

| 760 ticks each | Owner CPU / elapsed ms/t | Process CPU ms/t | Full tick p50 / p95 / p99 / p99.9 / max ms | Owner KiB/t | Peak heap MiB | Read p95 µs |
|---|---:|---:|---|---:|---:|---:|
| Bound dispatch | 4.969 / 4.979 | 10.036 | 3.64 / 8.52 / 11.65 / 24.25 / 24.25 | 6,075 | 9,062 | 9.08 |
| Bound plus sleep | 5.070 / 5.098 | 10.421 | 3.64 / 9.19 / 12.12 / 23.57 / 23.57 | 6,058 | 8,972 | 8.92 |

Both stayed near 20 TPS with zero ticks over 50 or 100 ms. GC took 0 ms
in bound and 7 ms in sleep. Neither the mean nor p95 supports enabling the
experiment. This compares the two runtime modes in one JVM, not the cost of
installing the mixins or an async speedup. There was no integrated run here.

December 18, 2026. Auram build 2083 `8dcb2b237f89ab0dcb001f97ba9a04fc572a15b0`,
same [hardware, JVM and stopped dedicated seed](#standalone-replay), 627
loaded entries with smoke. Core 1.0.427 SHA-256
`0e288547bd3bf43edd8a7fdbd70521b835b4c79a63e3054c0209f46014f10603`.
AuramChronos `2088debfc9088f806a8ed79065b10425d2ff8a08`, production SHA-256
`e5bdff9c38275019a62acbb15d9ac4295f2208f0760cc59af7b69b7949d23fb0`,
smoke `7fad495519a0ce41d465e17382b5ff312558aa46b42166c84f8d8fd9d90ec49a`.
The first smoke-free check used a build with identical uncompressed entries,
SHA-256 `48d3d3a955e7c8eef2263a12b1354cb07c7285af1cdcd3708e5befcf7b264844`.
Local root `/private/tmp/chronos-sleep.88za5KQ2` contains `run.sh`, the failed
`chronos-j_01skfi`, replay `chronos-5h_k1gwz`, timing `chronos-zxmq4vk1`,
`proof3.json`, `timing.json`, `timing.load`, `sleep.html`, the transformed
class dumps and production runs `live/chronos-2l0azaq_` and `reload/chronos-q1wfcoyw`.

## Storage rack replay

The scheduler skipped **3,816 of 4,032 box visits** in the [two-base
replay](CHRONOS_LAB.md#storage-rack-replay). All 64 cross-chunk transfers
arrived on their native ticks. The box can receive items while its lid
ticker sleeps. The hopper, inventory handlers and insertion hooks still run.

| 32 boxes, 126 ticks per window | List visits | Bound calls skipped | Native animation calls |
|---|---:|---:|---:|
| Off, then shadow, each | 4,032 | 0 | 4,032 |
| Bound dispatch | 4,032 | 3,944 | 88 |
| Bound plus sleep | 216 | 128 | 88 |
| Off again | 4,032 | 0 | 4,032 |

After 40 warm-up ticks the replay checked each box's NBT, feeder count
and both lid positions every turn. Four boxes opened at step 24 and closed
at 64. Each motion needed ten native turns and one more to settle the old
position. Only the exact uncolored server box with both fields at the same
endpoint can park. The transformed open-count hook clears its ticket before
callbacks. Block movement, pushes and neighbor effects remain native.

All 12 order markers matched. An earlier ticker opened a separate box at
step 4 and saw 0.1 after its turn. A close after its turn at 16 left it at
1.0 until its turn at 17, then 0.9. Two events before its turn at 18 left
it at 1.0. The replay also exercised campfire writes, rebind and replacement.
The viewer's 6,733 omissions include other tickers on the server. The table
uses only the rack's independent list probe. A park is also a bound skip,
never an additional missed visit.

Without the smoke jar or campfire site, a hopper at x=336 fed a box at
x=335. The first read showed 5 carrots inside and 59 left, with 43 skipped
visits. Turning sleep off restored 36 visits, then re-enabling it skipped
36. The counts rose to 14 and 22. A replacement at the same position got
a new lifetime and five items. A red box never entered the site. The loaded
classes contained the ticker binding, wake hook and Supplementaries insertion
hook. This check did not simulate a player opening the box.

### Rack timing

The census timed 245,760 native calls at **4.617 ms total**, about .014 ms/t
inside the ticker. The timing question was whether skipping traversal as
well could pay. Four bases held 768 boxes and 96 hopper feeds. Each measured
window started with 1,440 items and transferred another 3,840 in 320 ticks,
12 per tick or about 240 per second. Each sleep window reported 242,688
skipped visits, 960 parks and 192 input wakes. Workers, capture, census and
order markers were off. Both startup flags were present even in off windows.

Each launch warmed off, bound and sleep, then measured off, bound, sleep,
sleep, bound, off. Each window had 120 warm-up ticks. Another build JVM
overlapped both measured sleep windows in A. Keep that launch separate.
The eight-second process samples in B showed no other active Java job.

| 640 ticks each | Owner CPU / elapsed ms/t | Process CPU ms/t | Full tick p50 / p95 / p99 / p99.9 / max ms | Owner KiB/t | Peak heap MiB | GC ms | Read p95 µs |
|---|---:|---:|---|---:|---:|---:|---:|
| A off | 1.712 / 1.708 | 5.809 | 1.453 / 2.291 / 2.585 / 3.399 / 3.399 | 937 | 6987 | 0 | 8.92 |
| A bound | 1.839 / 1.835 | 5.847 | 1.593 / 2.386 / 2.754 / 3.513 / 3.513 | 937 | 9027 | 4 | 9.79 |
| A sleep | 2.006 / 2.004 | 5.921 | 1.652 / 2.461 / 3.749 / 5.876 / 5.876 | 940 | 8543 | 0 | 11.29 |
| B off | 1.978 / 1.974 | 6.045 | 1.676 / 2.671 / 3.088 / 3.777 / 3.777 | 915 | 8234 | 0 | 8.58 |
| B bound | 1.934 / 1.931 | 5.564 | 1.630 / 2.614 / 3.090 / 3.661 / 3.661 | 884 | 8792 | 0 | 8.58 |
| B sleep | 1.682 / 1.698 | 5.689 | 1.371 / 2.352 / 2.673 / 3.397 / 3.397 | 887 | 9001 | 12 | 7.50 |

No measured tick exceeded 50 or 100 ms. All arms ran at 19.99 to 20.01 TPS.
The read probe is a local inventory read, not player round-trip latency.
Compared with off, sleep cost .294 ms/t in A and saved .296 ms/t in B.
Compared with bound, it cost .167 and saved .252 respectively. Within-launch
off/off drift was .001 and .051 ms/t. B cleared the .100 ms/t threshold in
one launch, not three. The reversal does not establish a cause or repeatable
savings. This is a dense storage screen, not evidence about typical bases.

December 18, 2026. Auram build 2083 `3c78c60b4c66f1e67caa84697b44e4e5c01e079a`,
627 loaded entries with smoke. No integrated run. These dedicated runs
precede the pack update to Core 1.0.428 and AuramInterface. Same
[host, JVM and stopped save](#standalone-replay), seed 104729, `level.dat`
SHA-256 `114e3d29bb439a1e7db259cbf4dd8b2f78f86017c9954afeebf2f21aadc2ded7`.
Core 1.0.427 `0e288547bd3bf43edd8a7fdbd70521b835b4c79a63e3054c0209f46014f10603`.
AuramChronos `a457ecf1af23968023639830450822ddc24aa2ce`, production
`38f778d4675b3264c61affd7234746716097816e7c8fbdcf88851542d01e100d`, smoke
`54c67de00f2ce419027417bfb04cab6ec695a88627d64917243405cdb2c5b3ee`.
The earlier off-only census used production
`a15a3aaf5badd159c866df9a004e61dc51dfa38d82a23792edc4b82abfeac5a1` and
smoke `535630e0c18f8812098e5931fcc76e8deedfb08091bcef8f41c45a6537295679`.
Local root `/private/tmp/chronos-racks.Z2kPdf1Q` contains `run.sh`,
`production.py`, census `chronos-7olgkia2`, replay `chronos-lpjjdnou`,
production `chronos-yzqsbfpu`, A `chronos-gaf43qhy`, B `chronos-g31cj30r`,
the `.load` logs, `proof3.json`, `timingA.json`, `timingB.json` and `rack.html`.

## Whole path searches

**Keep whole pathfinding native.** At eight gate closures, a changed walk
target visible after fixture inputs matched 227 of 229 searches. In two
windows with ordinary villager AI, the same signal matched **zero of 194**.
The script writes new targets for the entire crowd at the start of the
tick. Ordinary AI can decide where to go inside the entity tick itself.
Building a worker around the scripted signal would overstate its reach.

The [notice probe](CHRONOS_LAB.md#whole-path-search-notice) timed the
whole finder on the owner. Each cell below gives searches and total CPU
milliseconds. Columns overlap. No worker ran and no call was replaced.

| Window | All | Previous walk | Changed walk | Repeated key |
|---|---:|---:|---:|---:|
| Shuttle off | 273 / 189.07 | 7 / 3.89 | 211 / 180.86 | 2 / 0.14 |
| Shuttle indexed 1 | 255 / 139.52 | 4 / 4.08 | 204 / 127.80 | 1 / 0.06 |
| Shuttle indexed 2 | 275 / 106.26 | 7 / 3.13 | 206 / 96.91 | 1 / 0.81 |
| Ordinary off | 105 / 33.19 | 15 / 19.46 | 0 / 0 | 10 / 1.33 |
| Ordinary indexed | 89 / 29.40 | 7 / 13.32 | 0 / 0 | 3 / 0.46 |

In the two indexed shuttle windows, the finder used 17.71 to 43.13 ms
of owner CPU per closure. Every changed match had at least 1 ms of lead,
but removing earlier searches would shorten later leads. The previous
walk never predicted a closure under the same gate revision. Ordinary
indexed AI exposed 854 start-of-tick walk signals. Only seven searches
matched, worth at most 0.0222 ms/t over 600 ticks before capture or
validation. Four were partial routes to targets two blocks higher. A
solver for clear, level floors alone would miss the hard cases.

The gate revision covers scripted edits across both villages, not every
change to blocks, entity state or path costs. Transformed `WalkNodeEvaluator`
also runs Sable coordinate hooks and Adapt's `climbNodes`. Reusing a result
requires accounting for those hooks and every explored alternative, not
just checking the returned path. No production cache or async solver was
added. A future trial needs a real source of clustered advance demand.

These are instrumented windows, not paired speed comparisons. The two bases
had 40 scripted walkers or 16 autonomous walkers in total. Shuttle arrivals
varied from 22 to 35 per window. The table keeps the first tick and all
outliers. The final two percentiles coincide because each window has fewer
than 1,000 samples. Both launches ran at approximately 20 TPS.

| Window | Owner CPU / elapsed ms per tick | Full p50 / p95 / p99 / p99.9=max ms | >50 / >100 ms |
|---|---:|---:|---:|
| Shuttle off | 10.41 / 10.57 | 7.45 / 22.50 / 46.72 / 197.80 | 3 / 1 |
| Shuttle indexed 1 | 7.35 / 7.45 | 6.05 / 8.77 / 28.06 / 102.35 | 1 / 1 |
| Shuttle indexed 2 | 6.32 / 6.36 | 5.35 / 7.27 / 28.83 / 37.46 | 0 / 0 |
| Ordinary off | 7.27 / 7.35 | 5.89 / 10.64 / 16.24 / 54.05 | 1 / 0 |
| Ordinary indexed | 5.21 / 5.28 | 4.57 / 6.61 / 10.46 / 33.03 | 0 / 0 |

Both shuttle spikes above 100 ms missed the reliability target. Neither
reported generation or GC. The first was the initial measured tick, with
43.22 ms inside the probe and the remainder outside it. Tick 1031 closed
the gate. Searches accounted for 43.13 of 101.21 ms owner CPU there. The
probe cannot attribute the remainder. Other Java processes sampled during
both launches used at most 1.2% CPU. Host load varied.

Auram 2083 at `35d003e5a53a9d38c2bdd77ff1b61c63f0d6ecba`, AuramChronos
`5500909eedcd4cf359cbe45b1b0694cc4c8ee068`, 715 loaded mods on Forge
47.4.10, 16-core Apple M4 Max, Temurin 17.0.18, 20 GiB heap. SHA-256:

- Core 1.0.428 `812e31de6b57fd6756ea4492747b509c2238b22827972ee9a9deb0ae256dc6f0`
- Chronos 1.0.0 `b96c51b2a80d909635db1dfc36f8efb5d7dd204227854fddf87a07dbae7c63c9`
- Smoke `09165399084f538b23b13144dbb8f9f58967b416990768801e0b3c0331996001`
- Stopped seed `level.dat` `9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`

Local root `/private/tmp/chronos-routes.y0KlnNea` contains `run.sh`,
`shuttle` then `ordinary`, both `.load` logs, JSON reports and exported
`PathFinder.asm` and `WalkNodeEvaluator.asm`. Only the shuttle launch
exported mixins, with `mixin.debug.export=true` and filter `net.minecraft.world.**`.
The stopped save was `/private/tmp/chronos2/client-seed/minecraft/saves/auram-world-startup-smoke`.

## Double-chest unloading

**Leave the scan native.** In the [unloading lab](CHRONOS_LAB.md#double-chest-unloading),
even removing every failed 54-slot search for free would target only
0.080 and 0.089 ms/t of measured elapsed time in the two warm windows.
Both are below the 0.10 ms/t screen before paying for invalidation.
The smoke mixin timed Forge's resolved handler loop. It did not skip work,
time capability lookup, run a worker or establish a server CPU saving.

All six windows delivered 5,184 carrots in 240 ticks. The 96 continuously
fed lines delivered 30 each and 288 intermittent lines delivered eight each.
Each census saw 92,160 hopper calls, 5,184 successful pulls and 46,656 failed
pulls on exact double-chest wrappers. Each four-item burst used four pull
turns with seven cooldown ticks each, then seven more cooldown ticks after
the final ejection. That leaves `288 × (240 − 2 × 39)` failed pulls,
including the pull on each final ejection. No other handler was observed.

| Native window | All hopper bodies, ms/t | Failed / successful pulls, ms/t | Owner CPU / elapsed, ms/t | Full p50 / p95 / p99 / max, ms | Over 50 / 100 ms |
|---|---:|---:|---:|---:|---:|
| 0 cold census | .451 | .072 / .035 | 3.594 / 3.633 | 2.95 / 4.61 / 7.22 / 18.65 | 0 / 0 |
| 1 census | .448 | .080 / .030 | 3.216 / 5.095 | 2.58 / 9.38 / 55.39 / 115.99 | 3 / 1 |
| 2 control | | | 2.726 / 2.759 | 2.35 / 3.30 / 3.50 / 3.56 | 0 / 0 |
| 3 control | | | 2.737 / 2.767 | 2.30 / 3.26 / 3.64 / 4.12 | 0 / 0 |
| 4 census | .439 | .089 / .031 | 2.541 / 2.601 | 2.17 / 3.08 / 3.44 / 11.77 | 0 / 0 |
| 5 control | | | 2.428 / 2.426 | 2.08 / 2.93 / 3.32 / 3.53 | 0 / 0 |

All windows averaged 20 TPS. With 240 samples p99.9 equals max. The
115.99 ms spike at server tick 663 missed the target without reported GC,
generation or travel. The narrower owner interval took 101.153 ms of wall
time but used only 4.412 ms of owner CPU. The two timers cover different
intervals. The data neither identifies the stall nor supports treating the
whole spike as machine computation that could move to a worker. Control
windows 2 and 3 differed by .011 ms/t of owner CPU, but the first and last
warm controls differed by .299 ms/t. Do not infer probe overhead from that
drifting baseline. Other Java processes sampled at most 1.5% CPU.

December 18, 2026. Auram 2083 `0c7475bde8d5124577fc03ffb0fdd5fca7eb94ed`,
AuramChronos `30d556c91ecfa6b7976b498889bc9fcd08597d4b`, 628 loaded entries
on dedicated Forge 47.4.10, 16-core Apple M4 Max, Temurin 17.0.18, 12 GiB
heap. Seed 104729, stopped `native4` copy. SHA-256:

- Core 1.0.428 `812e31de6b57fd6756ea4492747b509c2238b22827972ee9a9deb0ae256dc6f0`
- Chronos 1.0.0 `f26f2736ad8ee213c8c5dc53d2c8b157131c414a301c3db6675e8ae1fa7e66b0`
- Smoke `b51722df6e29cb5a849408f40868f318f43c1678f7d0fd5974ee42a513d1c53a`
- Seed `level.dat` `114e3d29bb439a1e7db259cbf4dd8b2f78f86017c9954afeebf2f21aadc2ded7`

Local root `/private/tmp/chronos-factory.flfgq0DM` contains `run.sh dense`,
`chronos-ibol2_xu`, `dense.load`, `dense.report` and `forge-hopper.live`.
The exported hook invokes the original simulation and extraction calls.

## Removing a ticker

The server used to discard every sleep ticket in the level when its
iterator removed one ticker. In the [rack replay](CHRONOS_LAB.md#storage-rack-replay),
three unrelated removals caused 88 visits to boxes that were already quiet.
`TickOrder` now removes the public entry immediately and keeps the other
tickets valid. It adjusts shifted tickets once before the next pass. This
still costs a scan of the affected sleepers after a removal. It is not
constant time and does not change which machines can park.

| 32 boxes over 126 ticks | List visits | Already quiet revisits | Visits omitted | Native lid calls | Transfers |
|---|---:|---:|---:|---:|---:|
| Before, sleep | 216 | 88 | 3,816 | 88 | 64 |
| After, sleep | 128 | 0 | 3,904 | 88 | 64 |

All 4,032 observations per window matched before and after, including box
NBT, feeder counts and lid motion, in off, shadow, bound, sleep and off
again. The independent list probe counted the visits. `--require-local-wakes`
rejects the old run and passes the new one. The order markers followed the
rack, so this replay preserved earlier slots but moved no sleeping tickets.
The [campfire replay](CHRONOS_LAB.md#sleep-and-wake-replay) also passed,
with 876 visits omitted, 120 native fire calls, eight brews and 444 control
rows. Neither replay used workers.

To exercise the other direction without smoke, place an uncolored box at
334 240 2 before the fed box at 335 240 0 and its west-facing hopper at
336 240 0. Use the manual rack switches, let both boxes park, remove the
first box, then export. The production run recorded `shifted=1`, `resets=0`
and one park for the fed box. It went from four to ten carrots. Replacing
it gave the new box its own lifetime. Turning sleep off restored 36 visits.
Turning it back on skipped 35. The red box at 335 240 3 never qualified.
The exported `Level` class uses the Chronos pass before `Iterator.remove`.
The transformed box handles the open-count event before its callbacks.

December 18, 2026. Same dedicated setup, Core and seed as
[double-chest unloading](#double-chest-unloading). Auram 2083 at
`8c66896304fe2822314d61bdfd702361794c8df0`, 628 loaded entries with smoke.
The baseline used the production and smoke jars from that test at `30d556c`.
AuramChronos `d35e20d0f9ec5c881f23d30dcd47bab9ce6c34dd` SHA-256:

- Production `0380236aebd38778453b3acff07a72cf13a1a150b82e8d6b64aab8eb5c7d7c6a`
- Smoke `ffc62ae594b2eaeafd2dcd7aff4f33f74cbed22d83db17a5c5798e5743b84e98`

Local root `/private/tmp/chronos-order.cyx7vqTx` contains `run.sh`, the
before and after rack runs `chronos-1ppxf87w` and `chronos-vkk85xqj`,
the idle replay `chronos-a2_srg0g`, `production.py` and its server
`chronos-hr8s13yt`. Run `bash "$root/run.sh" before-rack after-rack after-fire`
from the pack or use the linked lab commands with your own build.

### Steady rack control

`bash "$root/run.sh" after-timing` ran the [rack timing](#rack-timing)
sequence in `chronos-kpd5q_fk` with the new build. No trace, census,
order markers or workers ran. Each 320-tick window transferred 3,840
items across 96 feeds. Both measured sleep windows skipped 242,688 visits
and recorded 192 writes, zero shifts and zero resets. This checks the
steady path, not the cost of moving tickets during a mass unload.

| 640 ticks each | Owner CPU / elapsed / process ms/t | Full tick p50 / p95 / p99 / p99.9=max ms | Owner KiB/t | Peak heap MiB | Read p95 µs |
|---|---|---|---:|---:|---:|
| Off | 1.783 / 1.779 / 5.990 | 1.504 / 2.304 / 2.717 / 3.305 | 888 | 8,045 | 8.63 |
| Bound | 1.891 / 1.887 / 5.531 | 1.620 / 2.404 / 2.749 / 3.012 | 887 | 8,321 | 8.92 |
| Sleep | 1.543 / 1.545 / 5.116 | 1.220 / 2.043 / 2.580 / 7.823 | 873 | 8,832 | 7.29 |

All modes held about 20 TPS with zero reported GC time and no ticks over
50 or 100 ms. The apparent .240 ms/t saving versus off was smaller than
the .280 ms/t difference between the two off windows. A Gradle child JVM
also reached 153% CPU in one six-second sample during the first measured
bound window's warm-up. Do not count this single launch as a CPU or tail win.

## Mixed scheduler trial

Can skipping two kinds of ticker together save time while the surrounding
factory works? [Run the mixed workshop](CHRONOS_LAB.md#mixed-scheduler-trial)
to compare the combined zero-worker path with off, hopper cooldown alone
and a second off control. The test keeps the earlier nine rows and 3,456
stations by replacing empty stands with boxes. It is a dense stress case,
not an estimate of the machine mix in a player's base.

### State and wake order

At eight copies per row in each of two areas, all 31,680 station observations
per window and seven order markers matched across off, shadow, apply and off
again. The server transferred 632 items, including 56 into the shulker boxes,
and finished 32 smelts. Brewing was still in progress at tick 220. Two fires
received food and then went out. Two fed boxes opened and closed.

| Apply, 16 machines per row | Due turns | List visits | Bound calls | Native bodies |
|---|---:|---:|---:|---:|
| Campfire | 3,520 | 400 | 384 | 120 |
| Shulker box | 3,520 | 64 | 44 | 44 |
| Fueled bottle stand | 3,520 | 3,520 | 48 | 48 |
| Brewing | 3,520 | 3,520 | 3,520 | 3,520 |

The independent list probe counted 6,576 omitted visits. A further 3,472
bottle reads never occurred because dispatch bypassed the stand, not because
the stand slept. Server-wide counters included other machines, so their
10,943 skips are not the fixture count. No spans dropped. The first attempt
kept warmup progress, started the cold off arm with different inventories
and dropped 32,519 shadow spans over 420 ticks. Reject that comparison.
The table uses a fresh reset at the measurement boundary and 220 ticks,
within the existing 65,536-span limit.

### Timing protocol

Use the [standalone rule](#standalone-workshop-switchbacks): positive
owner CPU savings against the faster of off and prior in three launches,
and a median above both .100 ms/t and median absolute off/control drift.
Score all 760 ticks per arm, including admission after a switch every 19
ticks. Removing the first tick of each block is a sensitivity check only.
No player, trace, census, order probes or worker jobs run during timing.
These are comparisons of live modes with the same mixins installed.

December 18, 2026. Same [dedicated setup, Core and stopped seed](#double-chest-unloading),
Auram 2083 `9f8d7a5a48c4833a9e9c9bd290dca91ebf07ce63`, 628 entries.
AuramChronos `5734b425f9be42876265e90db7861ba9cd56d0ef`, SHA-256:

- Production `25b3fb8e4cf4be565dbb4b9f12584faab799572cab8d11c241506068c43078a2`
- Smoke `e12917442c9b3ab53aa1e93c4ecf982947e0ef443b795cbab308463782379ad4`

Local root `/private/tmp/chronos-scheduler.YhzDjwbS` contains `run.sh`,
the rejected `proof` (`chronos-gsl98ks9`), `proof2` (`chronos-ru89eb4j`),
`verified.json`, launch manifests and six-second Java process samples.

### Dense results

The combined path cleared the CPU rule. Even choosing the fastest of both
off arms and prior in each launch leaves a median .166 ms/t. The first
launch alone was inside control drift. All figures in this table are
server-thread CPU in ms/tick. The last column excludes switch ticks.

| JVM, order and local directory | Off | Control | Prior | Apply0 | Saved vs best of off and prior | Drift | Interior saved |
|---|---:|---:|---:|---:|---:|---:|---:|
| A 0123 `chronos-l5w3882u` | 4.361 | 4.481 | 4.531 | 4.252 | .109 | .120 | .114 |
| B 2031 `chronos-g7bouzdj` | 4.437 | 4.539 | 4.454 | 4.184 | .253 | .102 | .267 |
| C 3210 `chronos-pkqms1cj` | 4.709 | 4.639 | 4.802 | 4.473 | .236 | .071 | .254 |

All block endpoints matched. Each arm in each launch made 46,560 transfers,
including 4,512 into boxes, 768 brews and 2,304 smelts in 760 ticks.
That is 61.26 transfers, 1.01 brews and 3.03 smelts per tick. At measured
TPS the arms delivered 1,225 to 1,226 transfers, 20.21 to 20.23 brews and
60.62 to 60.68 smelts per second. Each apply arm recorded 29,936 parks,
519,328 skipped visits and 288 write wakes server-wide. No ticket shifted
or reset. The controls recorded no sleep. These totals cannot separate
the cost of sleep from dispatch, standby, pickup and bottle reuse.

Pooled `ABC.json`, 2,280 ticks per arm. CPU columns give owner CPU, owner
elapsed and process CPU in ms/t. Allocation is owner KiB/t. Heap is peak
sampled MiB and GC is total ms. Full ticks include switches and probes;
the owner timer excludes command setup and endpoint recording. Reads are
p95 for the server inventory probe in microseconds, not player menu latency.

| Arm | CPU / elapsed / process | Allocation | Heap / GC | Full ms mean / p50 / p95 / p99 / p99.9 / max | TPS | Read |
|---|---|---:|---:|---|---:|---:|
| Off | 4.503 / 4.529 / 9.188 | 5,592 | 10,018 / 43 | 4.32 / 3.32 / 8.58 / 11.47 / 15.14 / 17.24 | 20.02 | 7.42 |
| Control | 4.553 / 4.594 / 9.618 | 5,586 | 10,065 / 49 | 4.38 / 3.34 / 8.63 / 11.59 / 15.57 / 26.44 | 20.00 | 7.67 |
| Prior | 4.596 / 4.615 / 9.283 | 5,632 | 9,822 / 29 | 4.42 / 3.37 / 8.84 / 11.87 / 14.52 / 15.98 | 20.00 | 7.38 |
| Apply0 | 4.303 / 4.342 / 9.376 | 4,595 | 9,846 / 52 | 4.16 / 3.17 / 8.26 / 11.45 / 15.32 / 24.90 | 20.00 | 7.54 |

The gain buys owner headroom. Process CPU sits between the off controls,
p99 barely changes against off, and no scored tick exceeded 50 or 100 ms.
Cold off exceeded 50 ms twice, B step 148 at 54.73 ms and C step 100 at
61.12 ms. Neither recorded GC or generation. No window exceeded p95 of
25 ms. Other Gradle JVMs were active during A's measured sequence and B's
warmup. C had no other Java process sampled above 1% CPU. No competing
Minecraft client appeared in the samples. Do not infer a TPS increase,
an async gain or lower worst-case latency.

### Small workshop control

For one independent size check, repeat A with `mixed_time 8` instead of
`mixed_time 192`. Score the directory alone with `--scheduler`. This is
`Asmall.json` and `chronos-uc0hyn4s` under the same root. No other JVM
sampled above 1% CPU. All four arms made 1,948 transfers, 32 brews and 96
smelts in 760 ticks at about 20 TPS. Apply recorded 34,672 server-wide
skips, 2,014 parks and 12 write wakes. Same units as the dense table.

| Arm | CPU / elapsed / process | Allocation | Heap / GC | Full ms mean / p50 / p95 / p99 / p99.9 / max | TPS | Read |
|---|---|---:|---:|---|---:|---:|
| Off | 1.574 / 1.573 / 5.751 | 871 | 8,887 / 0 | 1.39 / 1.24 / 2.57 / 3.18 / 6.16 / 6.16 | 20.01 | 6.08 |
| Control | 1.590 / 1.588 / 5.329 | 870 | 8,867 / 0 | 1.40 / 1.28 / 2.45 / 3.19 / 4.01 / 4.01 | 19.99 | 5.88 |
| Prior | 1.601 / 1.597 / 5.105 | 874 | 8,726 / 0 | 1.42 / 1.28 / 2.52 / 3.23 / 3.70 / 3.70 | 20.00 | 6.63 |
| Apply0 | 1.564 / 1.579 / 5.355 | 824 | 8,707 / 0 | 1.42 / 1.27 / 2.58 / 3.11 / 11.48 / 11.48 | 20.01 | 6.21 |

At 144 stations the .010 ms/t saving was inside .016 ms/t drift and well
below .100 ms/t. The interior saved .015 ms/t. Apply had the highest
scored maximum. No tick exceeded 50 or 100 ms, including warmup. This
single launch establishes neither a repeatable gain nor a tail regression.

### What does sleep alone save?

The [family switchback](CHRONOS_LAB.md#isolate-sleep-by-family) compares
visiting every wrapper with parking only fires, only boxes or both. The
same dispatcher, idle guards, pickup and bottle reads run in every arm.
`bound` and `control` both visit every wrapper. Use the faster one as the
baseline. Require three positive launches and a median saving greater than
both .100 ms/t and median control drift. Neither layout below has three
launches. These tests check attribution, not a recommendation to enable sleep.

December 18, 2026. Dedicated full pack 2133 at
`37e9e5d9562aafb00addadd56daeb29092f52bdc`, AuramChronos
`18e815c35c95ece90173c2f3ff4fb3dd55c4ea39`, 628 loaded entries with smoke,
M4 Max, 16 cores, Temurin 17.0.18, 2 to 12 GiB heap, Forge 47.4.10.
Stopped seed 104729. SHA-256:

- `level.dat` `114e3d29bb439a1e7db259cbf4dd8b2f78f86017c9954afeebf2f21aadc2ded7`
- Core 1.0.429 `fb4e83d95cd50b0921bd66873bb8b8dc6cbc63cab5b43f1667add673d9e267d7`
- Chronos production `61b78d18094207cc2246beda6d68cccd630e6d5fcc0f74eb261436f27c4e2d95`
- Chronos smoke `478e4324c7a11f2b746ef1d67349a874f8e09a4245925d6dd74d7448472091e5`

Local files in `/private/tmp/chronos-policy.eqvX9tZN`: `run.sh small A`,
`small.json`, `A.json`, matching `.load` logs and the two run directories.
Both used order 01234 then 43210, 760 ticks per arm, no workers or timing
probes inside machines. Each 19-tick block had the same completed work in
every arm at that position. Parks, skipped list visits and write wakes
for both families equaled the sum of the individual arms in each direction.
These counts cover the entire server, not just the workshop.

At 144 stations, `chronos-y2s7r3e6`, fires skipped 23,244 visits and woke
on four writes. Boxes skipped 11,428 and woke on eight writes. Together
they skipped 34,672 visits. All arms made 1,948 transfers including 188
into boxes, 32 brews and 96 smelts, about 51.3, .84 and 2.53 per second
respectively at 20 TPS. Another client launched during scoring. The changes
in owner CPU were smaller than .047 ms/t control drift. Both rules together
cost .012 ms/t, or .024 ms/t excluding each first tick after a switch.

At 3,456 stations, `chronos-2ohmcjol`, fires skipped 245,056 visits with
96 write wakes and boxes skipped 274,272 with 192. Together they skipped
519,328. Each arm made 46,560 transfers including 4,512 into boxes, 768
brews and 2,304 smelts, about 1,225, 20.2 and 60.6 per second at 20 TPS.
Fires alone cost .022 ms/t. Boxes alone saved .076. Both saved .112 ms/t
against .018 drift, or .128 excluding switch ticks. Full-tick p95 was
10.35 ms with both versus 10.21 for bound. A client launched again during
scoring. One contended launch cannot establish a speedup. Neither layout
had a recorded tick above 50 or 100 ms or a window above 25 ms p95.

CPU is owner / elapsed / process ms/t. Allocation is owner KiB/t, heap is
peak sampled MiB, GC is total ms and read is server probe p95 in µs.

| Stations / arm | CPU | Allocation | Heap / GC | Full ms mean / p50 / p95 / p99 / p99.9 / max | TPS | Read |
|---|---|---:|---:|---|---:|---:|
| 144 bound | 2.332 / 2.391 / 8.574 | 895 | 9,851 / 35 | 2.11 / 1.85 / 3.69 / 5.02 / 8.11 / 8.11 | 20.01 | 11.54 |
| 144 control | 2.379 / 2.385 / 8.588 | 896 | 9,817 / 0 | 2.14 / 1.86 / 3.87 / 4.58 / 7.02 / 7.02 | 20.03 | 11.63 |
| 144 campfire | 2.337 / 2.364 / 11.556 | 894 | 9,723 / 0 | 2.12 / 1.85 / 3.74 / 5.22 / 8.60 / 8.60 | 20.00 | 11.71 |
| 144 shulker | 2.317 / 2.355 / 7.890 | 892 | 9,835 / 0 | 2.12 / 1.85 / 3.70 / 4.62 / 14.16 / 14.16 | 20.00 | 11.71 |
| 144 both | 2.344 / 2.357 / 7.069 | 896 | 9,795 / 0 | 2.11 / 1.85 / 3.70 / 4.31 / 7.30 / 7.30 | 20.02 | 11.63 |
| 3,456 bound | 5.657 / 5.747 / 11.896 | 4,719 | 8,752 / 0 | 5.51 / 4.34 / 10.21 / 14.35 / 16.24 / 16.24 | 20.06 | 11.42 |
| 3,456 control | 5.674 / 5.813 / 11.704 | 4,706 | 8,782 / 10 | 5.58 / 4.14 / 10.95 / 15.94 / 29.40 / 29.40 | 20.02 | 11.13 |
| 3,456 campfire | 5.678 / 5.739 / 11.026 | 4,664 | 8,738 / 4 | 5.50 / 4.17 / 10.62 / 13.85 / 16.96 / 16.96 | 20.01 | 11.04 |
| 3,456 shulker | 5.581 / 5.637 / 10.885 | 4,703 | 8,701 / 0 | 5.40 / 4.08 / 10.39 / 14.65 / 20.08 / 20.08 | 20.02 | 10.92 |
| 3,456 both | 5.545 / 5.619 / 11.397 | 4,715 | 8,765 / 6 | 5.39 / 4.02 / 10.35 / 15.68 / 18.46 / 18.46 | 19.98 | 11.42 |

Without the smoke jar, `production.py` checked the three positions across
chunks 20 and 21 in `chronos-gffkq665`. All ten exports matched the selected
families with zero dropped spans. Changing worker count retained the detector
selection. It woke on schedule with parking enabled or disabled. `javap`
confirmed the level iterator, both chunk wrappers and all three wake tickets
in the transformed classes. Discard the earlier `chronos-b6kp6l8z` export:
startup processed placement and export in the same tick. The rerun waited
for the server's actual game time to advance before each export.

### How much of a factory tick can this reach?

Five earlier AuramBench `factory.megabase` captures put the stress test in
context. These are inclusive CPU samples on `Server thread`, in ms/tick,
from `take-1/server-cpu.sparkprofile` in each run. They are not paired
Chronos measurements.

| Run and source | `Level.tickBlockEntities` | `MinecraftServer.tickServer` |
|---|---:|---:|
| standalone01 #19 | 0.494 | 7.08 |
| dual02 #13 | 0.575 | 8.21 |
| dual04 #13 | 0.819 | 11.70 |
| dual05 #13 | 0.900 | 11.69 |
| production02 #3 | 0.220 | 1.80 |

The block-entity column includes **all** vanilla and modded work under that loop,
including necessary effects. Only a fraction can sleep. It excludes other
tick handlers and entity AI. These averages cannot tell us what caused a
particular slow tick. Before porting more machines, find a costly interval
on those ticks and establish what can interrupt it.

To reproduce from the local captures, set `run` and `id` from the table.
The per-run indexes and reports are in `/private/tmp/chronos-play.rmjF6Hn7`.

```bash
export AURAM_BENCHMARKS=/private/tmp/auram-bench.X4tW8Cp8/$run
db=/private/tmp/chronos-play.rmjF6Hn7/$run.sqlite
performance/perf inventory
performance/perf ingest --only take- --db "$db"
performance/perf report take-1 --db "$db"
performance/perf info "$id" --db "$db"
performance/perf top "$id" --db "$db" --thread '^Server thread$' --per tick \
  --by total --grep 'Level.tickBlockEntities$|MinecraftServer.tickServer$' -n 100
```

## Scheduling and worker overlap

Two scheduler bugs reproduced on AuramChronos `5734b42`. Grouping jobs by
chunk after sorting gave one chunk four turns before its neighbor got one.
With a worker held inside the first job, expiring eight tickets left all
eight slots occupied. The [new grouping rule](CHRONOS_PORTING.md) gives
the two chunks turns A1, B1, A2, B2, A3, A4. Expiry frees seven slots and
700 of 800 bytes immediately. The eighth remains charged until the worker
returns. `PredictionLaneTest` also checks cancellation of the queued head,
shutdown during a batch and admission of fresh demand behind a busy worker.

The [combined replay](CHRONOS_LAB.md#sleeping-machines-with-worker-jobs)
used the same nine rows and 144 stations as the mixed correctness test.
All seven windows matched native on 31,680 observations, seven order markers,
632 transfers, 32 smelts and the pixels of 11 map actions each. Every active
window skipped 3,120 campfire and 3,456 box visits. No worker ran a machine.
One worker supplied 55 of 63 eligible map bands. Eight late answers fell
back to inline. Two and four workers supplied all 63 each, with 44 and 128
overlapping pairs on distinct workers and starting chunks. Shadow matched
63 bands. No active window dropped spans or retained a map job.

The [integrated villager replay](CHRONOS_LAB.md#moving-item-sensors)
exercised grouped dispatch with real AI, not map jobs. One, two and four
workers formed 45, 50 and 39 batches. The server used 343, 386 and 346
worker answers at their original calls. The multi-worker windows had 110
and 197 overlapping cross-chunk pairs. Shadow matched 335 worker answers.
The world reopened with every site off. AI demand varied. These are
correctness checks, not scaling measurements.

December 18, 2026. Auram 2083 `1b8f2d806ce312634fdae442f1a4a994edba43ed`,
AuramChronos `8e0d81f5d3d092d65338b1f625cac0fe237f64db`. Same [hardware,
JVM, Core and stopped dedicated seed](#double-chest-unloading), 12 GiB
heap, 628 dedicated and 715 integrated entries. SHA-256:

- Production `187127107ee80b581101771e738b88b8e250dd88d21ee890d2c5b45ba50a2374`
- Smoke `551a24f5f9d7333c18528992fe72f443abd172bb6e78910f789993012b2e7574`
- Integrated `level.dat` `9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`

Local root `/private/tmp/chronos-combined.nbxjsNgQ` contains `repro.log`,
`run.sh proof` output `chronos-4_oft7tj`, `verified.json`, `machines.json`,
`combined.html`, `forage.sh`, `forage/minecraft`, `forage.json` and
six-second Java process samples. No competing game JVM appeared in either
replay.

### How much time could the worker save?

**At this frequency, even free previews could save only .060 ms/tick.**
The inline action took 1.201 ms once every 20 ticks. One worker reduced
that to .833 ms, or .018 ms/tick of direct savings. Whole-tick owner CPU
differed by .078 ms/tick, inside .174 ms/tick of inline control drift.
The p95 difference was .021 ms against .603 ms of drift. The map operation
cannot explain a large sustained change. Stop here rather than increase
demand or repeat the launch to seek a positive result.

One mirrored launch, `run.sh A`, `chronos-t1p_sha2`, `A.csv` and `A.json`
in the same root. No other JVM sampled above 1% CPU. All 15 windows had
576 stations, 60 warmup ticks and 260 scored or control ticks. Each made
2,888 transfers, 128 smelts and 13 identical previews across modes. Brewing
was still in progress. Each active window counted 164 parks, 36,264 skipped
visits and 24 write wakes server-wide. Per-site machine spans and call
timers were off. The replay above, not the timing totals, verifies which
fixture tickers slept. Compare workers against inline, not off.

Each scored arm covers 520 ticks, about 222 transfers and 9.9 smelts per
second. CPU is owner / elapsed / process ms per tick. Allocation is owner
KiB/tick, heap is peak sampled MiB, GC is total ms, read is p95 probe µs.

| Arm | CPU | Allocation | Heap / GC | Full ms mean / p50 / p95 / p99 / p99.9 / max | TPS | Read |
|---|---|---:|---:|---|---:|---:|
| Off | 2.587 / 2.587 / 7.858 | 1,617 | 8,184 / 0 | 2.45 / 1.81 / 5.07 / 7.60 / 34.48 / 34.48 | 20.03 | 8.17 |
| Inline | 2.426 / 2.426 / 6.877 | 1,449 | 7,604 / 0 | 2.32 / 1.80 / 3.97 / 4.98 / 32.61 / 32.61 | 20.04 | 7.29 |
| One | 2.348 / 2.381 / 6.649 | 1,456 | 8,480 / 4 | 2.28 / 1.74 / 3.95 / 5.91 / 32.82 / 32.82 | 20.05 | 7.46 |
| Two | 2.292 / 2.288 / 6.344 | 1,453 | 8,176 / 0 | 2.22 / 1.77 / 3.73 / 4.57 / 34.69 / 34.69 | 20.04 | 7.25 |
| Four | 2.359 / 2.358 / 6.864 | 1,451 | 7,638 / 0 | 2.27 / 1.80 / 3.94 / 4.96 / 29.55 / 29.55 | 20.05 | 7.54 |

One worker supplied 139 bands and missed 43. Per action, worker CPU was
.564 ms including .123 ms unused. Summed queue delays were 2.178 ms,
not owner waits. The input supplier took .00055 ms. The action timer also
includes setup, validation, fallback and painting. Two and four workers
supplied all 182 eligible bands each and spent .594 and .620 ms of worker
CPU per action. Neither arm beat whole-tick drift. No scored tick exceeded
50 ms. The first cold off step took 62.10 ms without GC or generation.
No window exceeded 100 ms or a p95 of 25 ms. One launch cannot establish
a speedup or a regression.

## Mixed village tick costs

**The recurring cost and the worst stalls were different.** Of 2,880 ticks,
seven exceeded 50 ms. Six were the first measured ticks, when the lab rebuilt
the fixture. Both misses above 100 ms were among those six. The other stall,
tick 326, took 88.63 ms with 78 ms of GC. Villager brains took 82.44 ms of
elapsed time but only 3.86 ms of CPU there. The finder used 1.93 ms. No
window reported generation or travel. The timers do not establish that
machine or path work caused a stall.

The [probe](CHRONOS_LAB.md#where-a-slow-tick-went) ran two villages with
20 autonomous villagers, six composters and 144 workshop stations each.
No script changed walk targets or gates. All windows counted 19,160 villager
tick increments, 1,920 feeding transfers, 240 rack transfers, 32 brews and
128 smelts. Navigation activity varied from 1,051 to 1,830 samples. The
four instrumented windows each measured 19,200 brain calls. `indexed` used
the existing ground and POI paths with zero workers. No sleep rule ran.

| Window | Owner CPU / elapsed ms/t | All block entities CPU ms/t | Five-target partial searches / repeated inputs | Partial CPU ms/t | Full p50 / p95 / p99 / p99.9=max ms | >50 / >100 ms |
|---|---:|---:|---:|---:|---:|---:|
| 0 off | 10.67 / 10.94 | .484 | 444 / 4 | 1.588 | 9.26 / 17.36 / 25.38 / 166.99 | 2 / 1 |
| 1 indexed | 8.35 / 8.48 | not timed | 460 / 7 | 1.193 | 7.53 / 11.94 / 16.01 / 106.42 | 1 / 1 |
| 2 indexed | 8.06 / 8.07 | .398 | 452 / 7 | 1.138 | 6.91 / 11.51 / 15.71 / 77.15 | 1 / 0 |
| 3 indexed | 7.58 / 7.59 | .397 | 453 / 7 | 1.144 | 6.81 / 10.32 / 12.10 / 69.89 | 1 / 0 |
| 4 indexed | 6.94 / 6.95 | not timed | 461 / 11 | 1.149 | 6.20 / 9.54 / 11.75 / 63.37 | 1 / 0 |
| 5 off | 7.96 / 8.00 | .352 | 453 / 2 | 1.662 | 7.13 / 11.68 / 15.19 / 60.66 | 1 / 0 |

Every five-target partial search pointed at workshop barrels at Y 112,
116 or 120, above the village floor at Y 96. This layout repeatedly sends
villagers looking for unreachable workstations. Each window also had 12
successful five-target searches. Even ignoring target order and villager
identity, fewer than 3% of partial requests repeated. A whole-route cache
would miss most of the cost. A failed search is not a no-op: transformed
`PathNavigation` records the chosen target and reach range and resets its
stuck timer even for a partial path. Keep these searches native. Any shared
terrain calculation would have to preserve those effects, the search order
and the [installed evaluator hooks](#whole-path-searches).

All windows held about 20 TPS. Across indexed windows owner CPU fell
continuously, including when the stage timers switched on and off. That
drift and the varying AI demand prevent a timer cost or speedup claim.
These are inclusive costs in one layout, not recoverable savings.

December 18, 2026. Auram 2133 `0a571245238edc0ee2842ffd3ff66270e103daaf`,
AuramChronos `33932db88db671e54bcab8a4795fb100384275d8`, M4 Max, 16 cores,
Temurin 17.0.18, 20 GiB G1, Forge 47.4.10, 715 loaded entries. Same stopped
integrated seed as [the combined run](#scheduling-and-worker-overlap),
villager seeds 104729 plus spawn index. Six windows, 140 warm-up and 480
measured ticks each. Local `/private/tmp/chronos-tails.lIHCK8DG` contains
`run.sh auto`, `auto/minecraft`, `scored.json` and `auto.load`. No competing
game JVM appeared in six-second samples. Loaded SHA-256:

- Core 1.0.428 `812e31de6b57fd6756ea4492747b509c2238b22827972ee9a9deb0ae256dc6f0`
- Chronos 1.0.0 `e76dfa3fe6a90a5fd8bda93e15bc94e4d8d38bf11b96b83ce8136dda574b5f8b`
- Smoke `a05ac92ca8baeab5028d813cbd223f35a56393d9454fc573a699c70b4297ec0e`

## Advance notice for villager searches

**The retry schedule gives advance notice. It does not give permission to
reuse a path.** In the two indexed windows with fixed gates, 747 of 913
forecasts matched the next request, with a median lead of 29 ticks in both
windows. Changing the gates every 80 ticks reduced that to 496 of 902.
The probe rejected 280 forecasts on gate changes alone in those two windows.
The [lab command](CHRONOS_LAB.md#predict-the-next-villager-search) observes
the retry state after vanilla updates it. No worker ran or replaced a search.

Each five-target partial search produced one forecast. A match needs the same
behavior, due tick, gate revision, grounded origin, unordered targets and
search limits. Each window ended with 28 forecasts due after measurement.
The miss columns count the first difference, excluding those 28. No scan
overflowed. Candidate CPU is the inclusive cost of matching native searches
per measured tick, **not time saved**. It includes work that may have to stay
on the server thread.

| Gates, window | Match / offered | Gate / moved / context / targets | Lead ticks, median | Candidate CPU ms/t | Owner CPU / elapsed ms/t | Full p50 / p95 / p99 / p99.9=max ms |
|---|---:|---:|---:|---:|---:|---:|
| Fixed 0 off | 402 / 458 | 0 / 28 / 0 / 0 | 30 | 1.276 | 10.64 / 10.82 | 9.13 / 16.59 / 24.73 / 161.70 |
| Fixed 1 indexed | 379 / 457 | 0 / 41 / 9 / 0 | 29 | .910 | 8.21 / 8.35 | 7.31 / 11.44 / 13.14 / 111.22 |
| Fixed 2 indexed | 368 / 456 | 0 / 46 / 14 / 0 | 29 | .832 | 7.76 / 7.77 | 6.98 / 10.54 / 12.83 / 71.49 |
| Fixed 3 off | 398 / 464 | 0 / 37 / 0 / 1 | 28 | 1.243 | 8.33 / 8.41 | 7.51 / 12.35 / 17.48 / 66.40 |
| Moving 0 off | 267 / 449 | 140 / 14 / 0 / 0 | 29 | .769 | 10.59 / 10.68 | 9.10 / 17.42 / 21.92 / 168.86 |
| Moving 1 indexed | 243 / 451 | 140 / 40 / 0 / 0 | 30 | .547 | 8.83 / 8.98 | 7.73 / 12.93 / 22.94 / 90.16 |
| Moving 2 indexed | 253 / 451 | 140 / 30 / 0 / 0 | 28 | .534 | 7.73 / 7.78 | 6.87 / 10.44 / 12.41 / 77.20 |
| Moving 3 off | 253 / 462 | 140 / 41 / 0 / 0 | 28 | .726 | 8.55 / 8.68 | 7.71 / 12.35 / 15.69 / 66.03 |

Both launches used the [mixed village](#mixed-village-tick-costs) with
autonomous villagers. Each window matched the earlier machine totals and
19,160 villager tick increments, with 12 successful five-target searches.
Navigation samples varied from 965 to 2,207. Moving gates caused ten edits
per window. TPS ranged from 20.04 to 20.10. Only the fixture reset exceeded
50 ms in each window, with no GC on those ticks. Three resets exceeded
100 ms. This layout does not establish a reliability gain. A real offload
must also validate terrain, preserve goal tie order and account for the
[installed evaluator hooks](#whole-path-searches).

December 18, 2026. Auram 2133 `550325bc9c64e2229b4bac1a2fcc5f4cb0235382`,
AuramChronos `d7ddbc22da6aea1747da9f506a096c1da0e09464`. Same hardware,
JVM, Core, seed and 715 entries as the mixed village. Both launches used
four windows of 140 warmup and 480 measured ticks, all with stage timers.
Local `/private/tmp/chronos-deadlines.5Fh71B3f` contains `run.sh auto 0`,
`run.sh gates 80`, each trial's `minecraft` directory, `.json` report and
`.load` samples. No competing game JVM appeared. One sample during the gate
trial included an offline Java check. Loaded SHA-256:

- Chronos 1.0.0 `e24b62f73f6d14de2e069164a32d23059efba986fb758587057856cd44407b3e`
- Smoke `bde5dd3c9e4b4662f8fba691ed0005a2421de299bfd83b65c6d0d713057eca5b`

## Whole-route comparison

**The scheduler got whole paths ready before the decision. It saved no
searches.** In four worker windows, 1,584 predictions matched the native
partial path. Nine more failed the terrain check. The inline prediction
window added 385 matches and four terrain rejections. No comparison found
a different path. Vanilla ran every search and chose every result.

The [route replay](CHRONOS_LAB.md#compare-a-whole-route) used the same
autonomous villagers and workshop as the [retry probe](#advance-notice-for-villager-searches).
The probe checks for any gate edit since the previous scan. The scheduler
waits until the tick before the predicted call to copy terrain. An edit
before that copy can be part of the new input. Those two rejection counts
measure different intervals.

| Gates, window, workers | Notices | Submitted | Matched | No ticket / terrain | Matches by thread, in order |
|---|---:|---:|---:|---:|---|
| Fixed 1, one | 449 | 397 | 395 | 26 / 0 | 395 |
| Fixed 2, two | 454 | 417 | 415 | 10 / 0 | 209 / 206 |
| Moving 1, four | 455 | 394 | 388 | 35 / 4 | 97 / 94 / 94 / 103 |
| Moving 2, one | 459 | 391 | 386 | 40 / 5 | 386 |
| Moving 3, inline | 458 | 392 | 385 | 41 / 4 | Server thread 385 |

Thread counts start at `Chronos-1`. Each window ended with 28 notices
pending, some already submitted. There were 40 cold calls per window
except fixed 2, which had 41. No queue declines, expirations or late
answers appeared. The lane held at most four tickets at once.

`DeadlineQueue` keeps at most 256 route notices. At the end of each tick
the server checks the next bucket, reserves 512 KiB per admitted job and
reads a 63 by 63 grid from already loaded chunks. Workers receive copied
column types, coordinates and search limits. The grid recognizes flat
stone or smooth stone, tall walls and a step onto an empty composter. The
search declines unknown neighbors, grid edges and goals within vertical
reach. It retains tied partial paths so the server can use the actual
target iteration order.

At the original call the server checks the request, chunk and section
lifetimes and classified columns. After vanilla runs, it compares the
target, reachability, gap, length, node positions, predecessors, types,
costs, walked distance and heap state. Unit tests also compare the kernel
with Minecraft's search on 120 generated grids using a controlled neighbor
evaluator. Neither test proves that skipping the installed evaluator would
preserve its hooks, collision queries or hazards outside the grid. Keep
this site in shadow. Do not install the path on the strength of a match.

Times are milliseconds per measured tick. Forecast, preparation, checking
and the native search on matched calls are elapsed components. Preparation
includes the kernel for zero workers. Kernel CPU includes all predictions,
even unused ones. These counters omit some probe overhead and cannot be
subtracted from each other to estimate a net win.

| Gates, window | Forecast / prepare / check | Kernel CPU | Matched native elapsed | Owner CPU / elapsed | Full p50 / p95 / p99 / p99.9=max |
|---|---:|---:|---:|---:|---:|
| Fixed 0 indexed | – | – | – | 9.61 / 9.73 | 7.93 / 16.29 / 21.86 / 185.53 |
| Fixed 1 one | .016 / .063 / .049 | .056 | 1.021 | 8.28 / 8.41 | 7.38 / 11.49 / 14.25 / 102.01 |
| Fixed 2 two | .015 / .058 / .041 | .050 | .936 | 7.82 / 7.87 | 6.96 / 10.68 / 15.02 / 73.44 |
| Fixed 3 indexed | – | – | – | 7.40 / 7.50 | 6.57 / 9.59 / 13.55 / 68.57 |
| Moving 0 indexed | – | – | – | 9.55 / 9.60 | 7.72 / 16.13 / 20.55 / 160.48 |
| Moving 1 four | .016 / .063 / .048 | .061 | .778 | 8.10 / 8.14 | 7.06 / 11.20 / 16.01 / 96.78 |
| Moving 2 one | .015 / .053 / .038 | .042 | .749 | 7.98 / 8.02 | 7.01 / 11.33 / 15.95 / 75.01 |
| Moving 3 inline | .015 / .091 / .040 | .042 | .766 | 7.32 / 7.37 | 6.40 / 9.97 / 13.81 / 66.27 |

Each window recorded the same workshop totals, 19,160 villager tick
increments and 12 successful five-target searches. Navigation samples
varied from 809 to 1,801. Each moving window had ten gate edits. TPS ranged
from 20.04 to 20.11. Only the eight fixture resets exceeded 50 ms, three
exceeded 100 ms and none coincided with GC. Even the unchanged indexed
controls differed by 2.21 ms/tick of owner CPU. Do not interpret window
order as a speedup.

The native cost includes work the reduced algorithm avoids even inline.
The moving inline kernel itself used .042 ms/tick. Before trying to offload
that, establish whether a synchronous search at the actual call can safely
avoid the native work without predicting, copying twice or validating stale
answers. Otherwise keep the native path. Adding threads cannot remove the
cost of collecting and checking those inputs.

The same queue also replaced the per-tick scan of pending item sorts.
The [moving item sensor replay](CHRONOS_LAB.md#moving-item-sensors) in
`orders` compared 360 worker answers in shadow. Unlike routes, the server
**used** 353, 297 and 328 answers with one, two and four workers. Two
workers had 113 overlapping pairs of accepted jobs from different chunks;
four had 236. The verifier found no missing spans or wrong use ticks. On
reopen all sites stayed off for 60 ticks. This checks that real work still
reaches the server. Different AI demand and tracing rule out a timing claim.

December 18, 2026. Auram 2133 `db3ad9b185bd41504f2aceedb3a459060de31f4d`,
AuramChronos `06dde95a1ef6d4564e9a9a64133720cd2c96232b`.
Same M4 Max, Temurin 17.0.18, 20 GiB G1, Forge, Core, stopped seed and
715 loaded entries as the mixed village. Both route runs used four
windows of 140 warmup and 480 measured ticks with stage timers. Local
`/private/tmp/chronos-walk.QzYlHD3I` contains `run.sh`, `auto`, `gates`,
the scored `auto-scored.json` and `gates.json`, and `.load` samples. No
competing game JVM appeared. Gradle test processes overlapped startup of
the fixed run. Loaded SHA-256:

- Chronos 1.0.0 `04d11b62bbbecd451733057e1b7e7c31c969f6b9bfafee179f4fccc664b73471`
- Smoke `663ee439db366bfc3c24e550daae4af945e8d4cbbb3d86aecd73f0b3d0dfc16b`

## Mixed terrain within a search

**A whole search is the wrong unit for a flat-floor shortcut.** With the
workstations in place, 1,390 of 1,393 five-target searches crossed both
clear and irregular ground. All 795 searches that matched a retry notice
also visited both. Rejecting an entire route on the first irregular cell
would discard every one of those opportunities.

The [expansion probe](CHRONOS_LAB.md#check-individual-search-expansions)
checked 240,533 clear expansions out of 457,548. Of those, 145,232 spanned
chunk boundaries. It found no differences in neighbor order, cached types
or node state, including 883,853 closed neighbors omitted from the result.
The remaining 217,015 expansions failed the terrain screen. No shape or
cache conflicts occurred. This does **not** test the effect of bypassing
mod callbacks. Every expansion still ran in Minecraft.

Times are instrumented elapsed ms/tick, not CPU saved. Screen includes
failed attempts. The last column restricts clear time to calls predicted
by the retry probe, not the production worker.

| Window | Clear / all | Screen | Native clear / other | Compare | Predicted clear / time |
|---|---:|---:|---:|---:|---:|
| 0 indexed | 80,182 / 153,243 | .261 | .892 / .720 | .049 | 46,468 / .418 |
| 1 shadow, one worker | 80,060 / 152,278 | .155 | .868 / .747 | .029 | 46,799 / .467 |
| 2 indexed | 80,291 / 152,027 | .159 | .719 / .699 | .029 | 45,995 / .410 |

`Chronos-1` independently matched 396 complete routes. Eight more answers
failed terrain validation. None replaced a search. The kernel used .079
ms/tick of worker CPU. Forecast, preparation and validation took .025,
.089 and .102 ms/tick of server elapsed time. These numbers cannot justify
dispatching a job per expansion. The next comparison should keep native
edge handling and measure the best inline clear-ground path before charging
another terrain copy to a worker.

The other game JVM used 641% to 1,152% CPU in six-second samples. This run
establishes coverage only. Each window had ten gate edits, 19,160 villager
tick increments, 12 successful five-target searches, 1,920 feeding transfers,
240 rack transfers, 32 brews and 128 smelts. Navigation samples varied from
765 to 1,815. Both the p95 and 100 ms reliability targets failed.

| Window | Owner CPU / elapsed ms/t | Full p50 / p95 / p99 / p99.9=max ms | >50 / >100 | GC ms | TPS |
|---|---:|---:|---:|---:|---:|
| 0 | 18.44 / 22.61 | 15.62 / 50.45 / 97.56 / 555.86 | 25 / 4 | 50 | 20.51 |
| 1 | 13.27 / 14.95 | 12.56 / 26.77 / 49.12 / 161.81 | 4 / 1 | 0 | 20.11 |
| 2 | 12.23 / 13.15 | 11.73 / 21.82 / 31.29 / 128.31 | 1 / 1 | 40 | 20.08 |

Three of the six ticks over 100 ms were fixture resets without searches.
The rest were in window 0: ticks 183, 193 and 233. Tick 183 included 26 ms
of GC. Searches used at most 3.79 ms of CPU on those three ticks. None
reported generation or travel. The remaining delays are unattributed.

December 19, 2026. Auram 2133 `b3160a0f8a669a4e4604875c48a98e2ea2ade2f9`,
AuramChronos `ff5d16e2af2c987c5f4516486dfe815ddd0971e8`, M4 Max, 16 cores,
Temurin 17.0.18, 20 GiB G1, Forge 47.4.10, 715 loaded entries. Two rooms
with 20 villagers each, seeds 104729 plus spawn index. The local directory
`/private/tmp/chronos-expansion.cZHv9i0O` holds `run.sh moving 80 true`,
`moving/minecraft`, `moving.load`, `moving.json` and `verified.json`.
SHA-256:

- Stopped `level.dat` `9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`
- Core 1.0.430 `ab1258395c679fcf054f88b049a43cf172f39cd9f946bd2757f211d47c6e3103`
- Chronos 1.0.0 `7469f17ae9c8af15d4aaebd0280a023acfc2a31c76f79d7f6aad14dca727a0d9`
- Smoke `4f630a9a7be4630616cafb69379ef8df40fb038cd05016deb84078b749698f86`

## Who gets the last slot?

The old scheduler sorted jobs **after** reserving space. With one slot left,
the first request at 144 blocks got a snapshot. A request at 16 blocks with
the same deadline never reached the sort. The regression now copies only
the near request. At this revision item orders, route comparisons and cooking
forecasts ranked their own groups before copying. The [shared scheduler](#live-work-versus-forecasts)
later combined those groups. Neither revision changes live ticker order.

In the [one-slot replay](CHRONOS_LAB.md#one-slot-replay), tick 1475 had four
eligible requests. Chunk `21,0` asked first at 13.7 blocks. The third request,
from `20,0` at 3.9 blocks, got the slot. On tick 1476 the server ran two
sorts inline, used `Chronos-1`'s answer for villager 48, then ran the fourth
inline. Open `priority.html`, select **Last slot**, then **Show use 1476**.
Look at the four rows with owner tick 1476. The timeline also includes work
submitted on 1476 for the next tick.

| One job slot, one worker | Calls | Contested deadlines | Nearer than first | Winners linked to a call | Linked wins over another chunk | Capacity declines |
|---|---:|---:|---:|---:|---:|---:|
| Shadow | 600 | 97 | 42 | 96 | 24 | 233 |
| Apply | 601 | 93 | 45 | 92 | 21 | 217 |

`--verify-admission` checked that the closest eligible request won every
contest in this fixture. It joined tickets to the right tick and chunk.
Shadow compared 122 worker answers, including uncontested requests, with
no mismatches. It replaced zero sorts. Apply used 139 of 141 submissions
and reused 177 previous orders. The other calls ran inline: 137 budget,
86 stale, 60 cold and two unexpected slots. A capacity decline counts a
request for advance work. The eventual live call can have different inputs
or reuse a cached order, so not every decline becomes a `budget` fallback.

At the normal 256-slot limit, [the same fixture](CHRONOS_LAB.md#moving-item-sensors)
had no capacity declines. Shadow matched 322 worker answers. The zero-worker
control submitted nothing. One, two and four workers supplied 372, 361 and
352 accepted answers. Two and four workers had 115 and 182 overlapping pairs
of accepted jobs from different chunks. Both runs reopened for 60 ticks with
all sites off.

**This tests scheduling, not speed.** Each run had a single 200-tick window
per mode after 100 warmup ticks, with tracing and unequal AI call counts.
Inline and one worker took 28.40 and 29.00 ms/t of server CPU with one slot,
29.94 and 30.04 at normal capacity. Their respective full-tick p95s were
29.91 and 34.10 ms, 32.01 and 32.37 ms. Every window missed 25 ms p95.
Ten ticks exceeded 100 ms: six in cold off, three in observe and one in
normal-capacity two-worker apply at 124.42 ms. Eight coincided with gate
closures and two with the first measured tick. None reported GC or generation.

The [moving-gate route control](CHRONOS_LAB.md#compare-a-whole-route) ran
the same queue with 80-tick edits, 140 warmup and 480 measured ticks per
window. After the indexed baseline, four workers, one worker and inline
matched 394, 398 and 377 paths. Terrain changes invalidated 5, 6 and 4
answers respectively. No comparison disagreed. Vanilla still ran every
search. Full-tick p95 ranged from 9.69 to 17.02 ms. The indexed control's
first measured tick took 156.47 ms, without recorded GC or generation.
The Java samples showed no competing game JVM in any of the three runs.

December 18, 2026. Auram 2133 `47959f73ecb463068c3d4edbad2f98f2f2269514`,
AuramChronos `9cfc74c0ea1f5b2b2d187211b9638fa77747515c`. Integrated Forge
47.4.10, 715 loaded entries, 16-core M4 Max, Temurin 17.0.18, 20 GiB G1.
Local `/private/tmp/chronos-priority.ADzdD2Jd` contains `Before.java`,
`before.log`, `run.sh`, the `pressure`, `orders` and `routes` copies, their
manifests, scores, six-second Java samples and offline reports. SHA-256:

- Chronos 1.0.0 `2738b8ec46b5368de150b16c1a21744fdfbb99c545f313f4d50e3683fdf9822b`
- Smoke `f338d36b698c457fcab4cb95b8e98ecae66f022b53bfd0f33631d25ff96f9580`
- Core 1.0.428 `812e31de6b57fd6756ea4492747b509c2238b22827972ee9a9deb0ae256dc6f0`
- Stopped `auram-world-startup-smoke/level.dat` `9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`

## Clocked wakeups

The original detector guard still visited every ticker. The new iterator
can pass a whole run of sensors without entering their wrappers. At a game
time divisible by 20 it lets the sensors through in their original order
while event sleepers stay parked. The time comes from the level, not a
prediction made at the start of the server tick. A unit test changes the
clock between two groups in one pass. Another skips 2,048 consecutive
clock tickets with one decision.

The [replay](CHRONOS_LAB.md#clocked-wakeups) put four shaded detectors
beside the mixed workshop. The dedicated and integrated runs started at
different clock phases, respectively 1 and 2 modulo 20. Both produced
the following counts in each 220-tick window after 100 warmup ticks.

| Mode in order | Actual detector visits | Omitted visits | Clock tickets issued | Native signal updates |
|---|---:|---:|---:|---:|
| Off | 880 | 0 | 0 | 44 |
| Shadow | 880 | 0 | 0 | 44 |
| Apply, zero workers | 57 | 823 | 13 | 44 |
| Off again | 880 | 0 | 0 | 44 |

The 57 visits include 13 quiet turns to park or rearm a sensor. The other
44 ran the original signal calculation. On the first detector inversion at
step 31 led to power 15 on the next boundary. Replacement at step 67
produced a new trace lifetime and power 7, then 0 on the next boundary.
Two opposite writes at step 104 woke the slot despite restoring its old
state. Power, redstone output and update timing matched native on every
turn. The independent probes also matched all 31,680 workshop observations
and seven order markers per window. The fires and boxes still skipped
6,576 visits. Neither run dropped a span. The client reopened with all
sites off for 60 ticks.

This proves timed sleep, not a speedup. No worker ran. The detector has no
intermediate work to reconstruct, unlike an active furnace. These counts
do not qualify as a new machine family or as a live fast-forward result.
The dedicated export shows `MachineDispatch.Detector` at ticker creation,
the block entity's clock ticket and the original game-time test ahead of
`updateSignalStrength`. The smoke hook counts entry into that method.

December 18, 2026. Auram 2133 `b0bc0a90e0a430d519ab0b7526a9fcccd1c42cc1`,
AuramChronos `ccb1190c89a487aec92fd74b8841b4bed8b94760`. Forge 47.4.10,
16-core M4 Max, Temurin 17.0.18. Dedicated server: 628 loaded entries,
12 GiB heap. Integrated: 715 entries, 20 GiB G1. Other Java processes
were active during the integrated run. Local `/private/tmp/chronos-cadence.vov9UQ3R`
contains `run.sh`, `chronos-0nnynsps`, `client`, six-second load samples,
manifests and identical `proof.json` and `client.json` scores. Build with
`./gradlew --offline --no-daemon clean build`. SHA-256:

- Chronos 1.0.0 `8074bc5c977d2ee06c92decfbf42364e3e4364b865c122ece34fa52dece30f13`
- Smoke `2cee40a9dd3874e736e4e10734fd951cf8d7bd351d13f88a2c18b309f0e77ebc`
- Core 1.0.428 `812e31de6b57fd6756ea4492747b509c2238b22827972ee9a9deb0ae256dc6f0`
- Dedicated seed `level.dat` `114e3d29bb439a1e7db259cbf4dd8b2f78f86017c9954afeebf2f21aadc2ded7`
- Integrated seed `level.dat` `9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`

## Player distance during flight

**Keep player distance propagation native.** The integrated server processed
all 123 measured sweeps between Forge END and the next START. The elapsed
time from the last source update to propagation was shorter than the native
CPU cost in every case, before paying for a snapshot or applying an answer.
Even deleting propagation entirely would recover only .069 ms of server CPU
per tick on average in this flight. That is not a measured MSPT saving.

This was worth checking because the earlier `flow.whiplash` profile put
.194 ms/tick under the player ticket tracker's graph update. That is an
inclusive CPU sample on `Server thread` across 640 ticks in `standalone01`,
`take-2/server-cpu.sparkprofile` #46, not a claim about when the work ran.
Use the [factory profile commands](#how-much-of-a-factory-tick-can-this-reach)
with `take-2`, `run=standalone01`, `id=46`, then run:

```bash
performance/perf tree 46 --db "$db" --thread '^Server thread$' --per tick \
  --focus 'DistanceManager.runAllUpdates' --depth 9 --max-lines 40 --min-pct 2
```

The [flight probe](CHRONOS_LAB.md#player-distance-during-flight) followed a
single player across the same loaded corridor, not the benchmark route.
Each window had 140 warmup and 760 measured ticks. CPU and lead are medians
per sweep in ms. The last column reports vanilla tick elapsed time in ms.

| Window | Sweeps | CPU | Lead | Full p50 / p95 / p99 / p99.9=max |
|---|---:|---:|---:|---:|
| 0 | 41 | 1.283 | .780 | 3.75 / 5.61 / 7.76 / 23.47 |
| 1 | 41 | 1.270 | .682 | 3.21 / 4.59 / 6.30 / 45.62 |
| 2 | 41 | 1.273 | .643 | 2.83 / 3.79 / 4.81 / 30.35 |

Both ticks above 25 ms coincided with GC, 42 and 26 ms respectively. None
exceeded 50 ms. All windows held about 20 TPS. Work between ticks can still
delay a busy server, but these results do not implicate it in either stall.
The probe excludes later ticket notifications, including Voxy's player
demand hook. It does not justify skipping them, changing simulation
distance or predicting moves from the flight script.

In a separate launch, two 480-tick windows recorded 28 and 26 crossings.
Each direction's first move in each window wrote 3,202 levels. All 50
subsequent sequences matched their direction's first sequence after
translation. This makes reuse on the server thread a relevant comparison
if larger workloads ever justify another look. It proves nothing about
overlapping players or other directions. No worker ran and no writes were
replayed.

December 18, 2026. Auram 2133 `d45683d71f9126d890640efbed92584dcba0c576`,
AuramChronos `d9d00adc16c2408e954946f23f3ed2dc5f9c0f62`, 16-core M4 Max,
Temurin 17.0.18, 20 GiB G1, Forge 47.4.10, 715 loaded entries. Local
`/private/tmp/chronos-owner.0yfpWFgg` contains `run.sh cost1 order2`, the
two run directories, `.load` samples and scored JSON. Both reopened with
all sites off. No other JVM appeared in six-second samples during timing.
Other Java processes appeared on the final sample of the order run, after
recording. Mixin export was enabled for `net.minecraft.server.level.**`.
SHA-256:

- Stopped seed `level.dat` `9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`
- Core 1.0.429 `fb4e83d95cd50b0921bd66873bb8b8dc6cbc63cab5b43f1667add673d9e267d7`
- Chronos 1.0.0 `947ea16f2786c0fc9aee14830cd4a701a7bae7aa720bf1af651f658bc832dd98`
- Smoke `e1e4fce20c7452f96e8e60b3e4b6a8e1ef353210eac83149735845ba121dcddd`

## Inactive chunk visits

**A loaded machine can cost a list visit even when Minecraft won't tick
it.** The [native range replay](CHRONOS_LAB.md#loaded-chunks-outside-ticking-range)
held nine chunks loaded, enabled ticking twice for 30 ticks at a time and
disabled it again. All nine sampled hopper clocks advanced on exactly
those 60 ticks. The other 80 ticks had no fixture wrapper calls. Minecraft
still visited every fixture entry on every tick. Chronos was off.

| Machines | List visits | Wrapper calls | Inactive visits | Most contiguous runs per pass |
|---:|---:|---:|---:|---:|
| 144 | 20,160 | 8,640 | 11,520 | 11 |
| 3,456 | 483,840 | 207,360 | 276,480 | 9 |

One chunk can occur in several runs. A ticker in between can change the
answer. The installed Sable redirect can also allow a plot to tick when
vanilla distance would deny it. A future grouping rule must honor removal
and the actual range decision in list order. Distance from a player alone
is not a sleep rule.

A separate launch kept the nine chunks inactive. No per-entry recording
ran. Each window had 90 warm-up ticks and 180 measured ticks. In order,
mean server CPU in `tickBlockEntities` across all dimensions was:

| Added machines | 0 | 144 | 3,456 | 0 | 0 | 3,456 | 144 | 0 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ms/t | .322 | .221 | .399 | .151 | .126 | .360 | .107 | .066 |

The dense windows cost .248 and .234 ms/t more than their adjacent empty
controls. Against **all** empty windows, the dense difference was .213 ms/t
and the small difference was −.002 ms/t. Empty windows varied by .257 ms/t.
A Prism client restarted during the run. The largest full tick was 16.56 ms,
with no ticks over 50 or 100 ms. This estimates the cost available to remove
in one launch, not a speedup. It does not justify a persistent wake index.
No production tick policy changed.

December 18, 2026. Auram `8c87ddf6fd1895f974aca4a01c1833b91fd094c8`,
AuramChronos `f5db539f02b007d15c70b3fe7dfa09479b260cf9`. Same hardware,
JVM, Core and stopped seed as [the sleep trial](#what-does-sleep-alone-save).
Both dedicated runs loaded 628 entries. SHA-256:

- Production `58967a8e7be4a3a44a20b966625684eeb7822468f63db8c103ed05877780e8d4`
- Smoke `fdb31a5a0d8893e8d696057b78c6e65ecf60fe9cc77e2e58cfc352e8f379a227`

Local root `/private/tmp/chronos-range.gDbIUsMq` contains the audit
`chronos-t5xuxabb`, timing `chronos-wr2sfku6`, `probe2.json`, `A.json`
and their `.load` samples. The lab commands reproduce both runs.

## Sharing a chunk decision

**Keep `range` off.** We replaced a native range check per machine with one
check per uninterrupted group, plus a binding check per machine. The latter
still walks the whole group. Fewer visits to the outer loop did not buy
time. None of these machines would have done productive work while inactive.

In the [range audit](CHRONOS_LAB.md#share-an-inactive-chunk-decision), each
size ran off, shadow, apply with zero workers, then off again. All four
windows had the same 60 active and 80 inactive ticks. Both off windows and
shadow visited every entry. The smoke probe compared wrapper identities in
order against the original list on every measured tick. It replaced one
machine twice at each of four steps per window. Both retired wrappers left
the list in that pass. All nine hopper clocks advanced exactly when due.

| Machines | Inactive visits off or shadow | Inactive visits apply | Active visits and dispatches in every window |
|---:|---:|---:|---:|
| 144 | 11,520 | 880 | 8,640 |
| 3,456 | 276,480 | 800 | 207,360 |

The production-only check placed 256 furnaces in chunk 28,1 and kept chunk
26,1 forced. With both chunks forced there were zero omitted checks. Removing
the furnace chunk's ticket left it loaded but inactive. Shadow counted
12,750 adjacent followers and skipped none. Apply skipped 12,750 over 50
passes, including after disabling and re-enabling the site. Forcing that
chunk again returned the count to zero. Campfire sleep remained active.
In the transformed `Level.tickBlockEntities` from both launches, the
Chronos hook saw Sable's return value immediately before the dispatch branch.

Two separate timing launches used no identity probes or replacements. Each
window had 90 warmup and 180 measured ticks. The comparison keeps the JVM
flag on and changes only the range command. Machine CPU covers the full
block entity stage across dimensions. Each pair shows off then apply, in
ms/tick. The last column is the spread of mean owner CPU across off windows.

| State | Machines | Ticks per arm | Machine CPU | Owner CPU | Full p95 | Off spread |
|---|---:|---:|---:|---:|---:|---:|
| Inactive | 0 | 360 | .187 / .153 | 2.106 / 1.845 | 2.979 / 2.061 | 1.076 |
| Inactive | 144 | 360 | .083 / .098 | 1.574 / 1.535 | 1.756 / 1.737 | .006 |
| Inactive | 3,456 | 720 | .200 / .214 | 1.598 / 1.604 | 1.752 / 1.833 | .156 |
| Active | 144 | 360 | .285 / .235 | 2.294 / 1.973 | 3.113 / 2.197 | 1.012 |
| Active | 3,456 | 360 | 1.350 / 1.533 | 2.800 / 3.041 | 3.285 / 3.607 | .169 |

The dense inactive arm saved no CPU. The active dense control omitted zero
checks and averaged .241 ms/t **more** owner CPU. Its two apply windows
differed by .571 ms/t. This is a regression risk, not a repeatable estimate
of overhead. A separate Prism client ran throughout and exceeded 100% CPU
in samples from both trials. Each layout has one launch. No arm exceeded
50 or 100 ms, the worst full tick was 17.50 ms and throughput stayed near
20 TPS. Do not repeat the same scan to seek a win. A different design would
need to bypass the binding walk itself and still detect every removal.

December 18, 2026. Auram 2133 `46bc03428f77987330fd27b26a30f3e8bbc9f58d`,
AuramChronos `6a0cbadf39b2a2bceeb7754a480bc9118a5d63b7`. Same Core,
JVM, hardware and stopped seed as the native range test. All three smoke
launches loaded 628 entries. SHA-256:

- Production `bf386d38a430ef6abcaaa2b4790b81099229883ad160b4f8fcb8f661cfcbcb3c`
- Smoke `a608363a7b3a68028e99daf2549c4301a6fa14422cbb2ce7fd308bb467e76184`

Local root `/private/tmp/chronos-groups.ONyTa3k0` contains `run.sh`, the
audit `probe1` in `chronos-3ovv9gay`, inactive `A` in `chronos-o4r6ggxv`,
active `active` in `chronos-j1g_bdfu`, `production.py` and the production
check in `chronos-2iwusoig`. `A.json` and `active.json` contain each
window. `score.py` calls the same scorer and pools raw ticks by machine
count and mode in `A-grouped.json` and `active-grouped.json`, including
allocation, heap, GC, process CPU, elapsed time and full tick percentiles.

## Remembering group membership

The earlier scan still inspected each inactive machine. With
`-Dauramchronos.range=true -Dauramchronos.runs=true` and `/chronos apply range`,
the server remembers [which bindings form a group](CHRONOS_PORTING.md#range-membership)
and checks the first member again on every pass. If Minecraft or Sable
allows the turn, every machine runs. No worker participates. Leave both
flags off outside the lab. `/chronos off range` stops grouping immediately.

The [replacement audit](CHRONOS_LAB.md#share-an-inactive-chunk-decision)
ran off, shadow, apply and off at each size. All eight windows included
four double replacements and 60 active ticks out of 140. All nine sampled
hopper clocks, wrapper order and removals matched. Both controls and shadow
visited every entry. Shadow reused nothing. The last column counts all
dimensions, including warmup, not just the measured fixture.

| Machines | Visits off | Visits apply | Active calls in either | Bindings not rechecked in apply |
|---:|---:|---:|---:|---:|
| 144 | 20,160 | 9,520 | 8,640 | 9,975 |
| 3,456 | 483,840 | 208,160 | 207,360 | 258,450 |

Without the smoke jar, the server loaded 256 furnaces in chunk 28,1 and
kept 26,1 forced. While 28,1 was active no checks were skipped. With its
ticket removed, shadow measured 12,750 adjacent entries. Apply built one
group, skipped 13,005 checks and reused 12,750 bindings over 51 passes.
Turning the site off and back on rebuilt the group once with the same
counts. Restoring the ticket returned both counts to zero. Campfires
continued sleeping in all modes.

The production bytecode showed the range hook, both chunk wrappers, the
shared token on the furnace base and hopper, and invalidation on block
entity changes and rebind. A scan of 204,007 staged classes found direct
position writes for ProjectRed multipart tiles and a position setter call
for mounted toolboxes, not the three eligible vanilla types. That does
not exclude reflective writes or changes in another pack.

Two launches turned off visit probes and replacements. Each window used
90 warmup and 180 measured ticks, zero workers and the same two JVM flags.
Only the range command changed. The [lab commands](CHRONOS_LAB.md#share-an-inactive-chunk-decision)
give the complete order. Values are off / apply in ms/t. Spread measures
the difference between the highest and lowest off window mean owner CPU.

| State | Machines | Ticks per arm | Machine CPU | Owner CPU | Full p95 | Off spread |
|---|---:|---:|---:|---:|---:|---:|
| Inactive | 0 | 360 | .349 / .294 | 4.465 / 3.872 | 6.960 / 4.960 | 1.776 |
| Inactive | 144 | 360 | .171 / .183 | 3.235 / 3.214 | 4.134 / 4.130 | .052 |
| Inactive | 3,456 | 720 | .686 / .162 | 3.744 / 3.229 | 4.867 / 4.057 | .077 |
| Active | 144 | 360 | .477 / .500 | 4.119 / 4.369 | 7.657 / 5.602 | 3.805 |
| Active | 3,456 | 360 | 1.584 / 1.770 | 3.211 / 3.424 | 3.464 / 3.885 | .164 |

With 3,456 inactive machines each apply window reused 617,013 followers.
The machine stage saved .524 ms/t and the server thread saved .515 ms/t.
All four apply windows used less owner CPU than any of the four off windows.
At 144 the difference fell inside drift. In the dense **active** control
the server reused nothing and spent .214 ms/t more CPU. Its two apply
windows differed by .712 ms/t. The earlier scan also cost time in the
active control. These comparisons cannot isolate the cost of membership
from the cost of the range iterator. Do not enable it by default.

A separate Prism client peaked above 1,200% CPU in both launches. This is
one contended observation per layout, not a repeatable speedup. No measured
tick exceeded 50 or 100 ms, the maximum was 35.89 ms, GC reported zero ms
and all arms held about 20 TPS. The fixture measures dispatch overhead,
not player latency or faster crafting.

December 18, 2026. Pack 2133 `bbb23cd14f5195833ccfc01d2acdcc9ba2912b4b`,
AuramChronos `308b697cf01c4719f6d0bb23d03c74fd8c6f9fde`, Core 1.0.430.
M4 Max, 16 cores, Forge 47.4.10, Temurin 17.0.18, 2 to 12 GiB heap,
stopped seed 104729. SHA-256:

- `level.dat` `114e3d29bb439a1e7db259cbf4dd8b2f78f86017c9954afeebf2f21aadc2ded7`
- Core `ab1258395c679fcf054f88b049a43cf172f39cd9f946bd2757f211d47c6e3103`
- Production `3172159475ab491c16a38510077611511a923f10ac02535a4aeb635da201fa68`
- Smoke `a1631234b2941fd8284a8a83711fada8e2543147cff1023a957e1ee8b814dc05`

Local root `/private/tmp/chronos-runs.rvVUu2pV` contains `run.sh probe`,
`chronos-puxbwvex`, `audit.json`, `writers.log`, `production.py`,
`chronos-cdca2ubc` and `prod.log`. The previous scan-only capture fails
the new `--require-runs` check as expected.
`run.sh A active` produced `chronos-c1le6z_o` and `chronos-v0vuixh9`.
Each smoke launch loaded 628 entries. `A.json` and `active.json` contain
the `--pool-range` reports with raw window means, process CPU, allocation,
peak heap, elapsed time and full tick percentiles. The `.load` files sample
JVM load every six seconds.

## When to stop grouping

The previous active control paid for the grouping cursor even when there
was nothing to group. With the same cache flags, apply now switches back
to the normal iterator after a pass without eligible denials. This decision
is per level. Sleep still needs the cursor. Neither path changes a machine's
eligibility, tick order or worker settings.

The [iterator audit](CHRONOS_LAB.md#share-an-inactive-chunk-decision) caught
two bad admission rules. Reacting to every denial kept the cursor in use
for all 140 steps. Reacting to the membership interface alone alternated
between iterators, returning to the cursor at step 22. Both versions passed
the earlier call and order checks. The final version uses the same chunk
classifier on either path. The list remembers one bit of demand, not a
world reference or a result granting permission to skip.

At both sizes the smoke probe saw the native iterator on 60 of 140 apply
passes, all 140 off passes and no shadow passes. All four double replacements
per window, nine hopper clocks and exact wrapper identities matched. The
two extra full walks at steps 50 and 110 paid for detecting that machines
had become inactive. No inactive machine got a turn. The next pass grouped
again. The original cache visited 208,160 entries in the larger replay,
so this change deliberately visits 6,892 more during those transitions.

| Machines | Off or shadow visits | Apply visits | Active calls in every mode | Visits avoided |
|---:|---:|---:|---:|---:|
| 144 | 20,160 | 9,786 | 8,640 | 10,374 |
| 3,456 | 483,840 | 215,052 | 207,360 | 268,788 |

**Keep grouping off.** Each of the four active apply windows used the
ordinary iterator on 179 of 180 scored ticks. None skipped a check. Despite
that, the server spent .392 ms/t more CPU with 3,456 active machines.
The off windows differed by .364 ms/t. In the dense inactive trial the
machine stage saved .269 ms/t, but the .288 ms/t owner saving fell inside
the .344 ms/t off spread. Every dense inactive apply window reused 617,013
bindings. The zero-machine fixture still had unrelated machines in the
world. No worker participated. These results don't justify further tuning
of this iterator or a claim that the admission rule fixed the active cost.

One launch per layout, same flags and [window order](CHRONOS_LAB.md#share-an-inactive-chunk-decision)
as the previous timing comparison, active first. Probes and replacements
off, 90 warmup and 180 measured ticks per window. CPU columns are ms/t.
Full tick percentiles are in ms. Each arm has 360 ticks except the dense
inactive arms, which have 720 each. The p99.9 equals the maximum here.

| State | Machines | Mode | Machine | Owner CPU / elapsed | Process | Full p50 / p95 / p99 / max | Owner KiB/t | Peak MiB | GC ms |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| Active | 144 | Off | .343 | 2.716 / 2.740 | 18.073 | 2.198 / 3.576 / 4.619 / 21.262 | 905 | 8,126 | 0 |
| Active | 144 | Apply | .309 | 2.425 / 2.435 | 8.081 | 2.058 / 2.559 / 3.417 / 4.267 | 837 | 8,460 | 0 |
| Active | 3,456 | Off | 1.658 | 3.451 / 3.503 | 8.551 | 3.155 / 3.921 / 4.798 / 18.107 | 2,910 | 8,640 | 14 |
| Active | 3,456 | Apply | 1.877 | 3.843 / 3.863 | 9.541 | 3.576 / 4.167 / 4.628 / 8.230 | 2,931 | 8,277 | 0 |
| Inactive | 0 | Off | .251 | 2.859 / 2.973 | 18.999 | 2.307 / 3.733 / 5.447 / 18.190 | 757 | 8,374 | 0 |
| Inactive | 0 | Apply | .204 | 2.498 / 2.505 | 9.802 | 2.081 / 2.601 / 3.344 / 4.620 | 695 | 8,187 | 0 |
| Inactive | 144 | Off | .123 | 2.240 / 2.266 | 8.188 | 1.951 / 2.570 / 3.119 / 3.574 | 636 | 7,288 | 0 |
| Inactive | 144 | Apply | .146 | 2.351 / 2.389 | 10.657 | 1.921 / 2.879 / 3.447 / 5.155 | 638 | 7,543 | 0 |
| Inactive | 3,456 | Off | .379 | 2.346 / 2.386 | 7.408 | 2.037 / 2.717 / 3.319 / 4.957 | 635 | 8,000 | 0 |
| Inactive | 3,456 | Apply | .110 | 2.059 / 2.089 | 7.466 | 1.743 / 2.355 / 3.130 / 5.237 | 635 | 8,423 | 0 |

A Prism client started during the dense active control. It peaked at
699% CPU in the active launch and 1,420% in the inactive launch. Both
comparisons are contended. No tick exceeded 50 or 100 ms. All arms held
19.996 to 20.009 TPS. The timing fixture checks hopper clocks, not recipe
throughput, client response or productivity.

**One inactive smoker can keep a level on the grouping cursor.** The
production jar alone skipped 13,005 checks over 51 passes with 256 inactive
furnaces in chunk `28,1`. Shadow skipped none. Reactivating the chunk
stopped the skips. With sleep off, the first two controls still failed the
expectation of sustained native iteration. A smoker at `486 25 30` was
outside the fixture. Adding a ticket for its chunk gave one native pass
before other denials appeared.

In a fresh disposable copy, `setblock 486 25 30 minecraft:air` removed
only that smoker without expanding the tickets. The next two exports
showed 55 more native passes with no new denials. Removing the furnace
ticket brought grouping back, with 25,245 checks skipped and 24,990
memberships reused at the next export. Restoring it gave another 55 native
passes between settled exports, with no new skips. The hint tracks the
whole level, even when the only denied machine has no followers. These
are correctness checks, not evidence of a speedup.

December 18, 2026. Pack 2133 `9f379fc472679ee78163e8c3a14383d7363c7e32`,
AuramChronos `9796afe1d67e7665566ac03e8ac6ac84473e3aa2`. Same M4 Max,
JVM, Forge, seed 104729, `level.dat` and Core 1.0.430 hashes as the
[membership trial](#remembering-group-membership). SHA-256:

- Production `aca758fa1e06de76a2f8b97cc16ba8ff802bdc0cb9142375a2907423fdd2def0`
- Smoke `6883da087caabe67127ab34dac5b713875593822521ba48e254dab2fd157b9f6`

Local root `/private/tmp/chronos-demand.0tAFZR3T/shared`. `run.sh probe active A`
produced `chronos-2x1ovsus`, `chronos-apfd1ruq` and `chronos-azo_ai_9`,
each with 628 loaded entries. `audit.json` records `--require-bypass`.
`active.json` and `A.json` record `--pool-range`. The production controls
are `chronos-nmw1hu4p`, `isolated/chronos-ugqr8420` and `clean/chronos-cujme3bu`,
each beside its `production.py` and `prod.log`. `prod.bytecode` and
`probe.bytecode` show the range hook following Sable's decision.

## Live work versus forecasts

**A finished comparison could keep a live order out of the worker pool.**
The villager code tried to reserve a slot before cooking released the previous
tick's forecast. In a one-slot replay 91 of 95 contested villager groups got no
ticket. The server used only 5 worker orders in 600 calls. The other 192
jobs were cooking forecasts. In shadow all 197 jobs went to cooking.
This required shadow cooking to be enabled. It does not explain ordinary
frame or server stalls with comparisons off.

Chronos now retires spent tickets across families, then ranks their next
requests together. Optional work the server can **use** precedes comparisons.
The owner never waits for a running job to release its slot. In that case
the original call still does the work on time. Running workers only see
copied inputs. See the [porting rules](CHRONOS_PORTING.md#submit-a-prediction).

With the fix, live orders won all 156 contests. The server used 154 of those
answers and one uncontested answer in 602 calls. It ran 152 sorts inline
after capacity declines. Of 198 jobs, 157 were villager orders and 41 cooking
batches. The latter verified 164 samples. The shadow window compared 136
worker orders and verified 228 cooking samples. No trace dropped a contest.
Open `live.html` at tick 1525. A cooking request at 22.7 blocks arrived
first. The third request at 8.2 blocks won. The server used `Chronos-1`'s
answer on tick 1526. The villagers were nearer here. `PredictionLaneTest`
also puts the comparison nearer and proves it still loses to live work.

The [replay](CHRONOS_LAB.md#live-work-versus-forecasts) uses 60 autonomous
villagers, 768 moving drops, four active smokers, four furnaces with pack
recipes and four idle machines. All 17 windows produced 12 smelts and the
same 215 CSV rows, including 200 consecutive steps with all machine counters
and lamp state. All three saves reopened with sites off for 60 ticks.
This verifies machine state, not identical AI trajectories. Traced sensor
demand varied from 599 to 602 calls. One scan saw one fewer candidate.

Each launch ran off, observe, shadow with one worker, inline and one worker
in order. The last launch added two and four workers. Below, CPU is server
thread ms/tick. Full tick times use `vanillaTickNanos` in ms. With 200 ticks
per arm the nearest-rank p99.9 is the maximum. Pairs count accepted jobs
that overlapped on different workers in different chunks.

| Capacity, build, workers | Used / pairs | CPU | p50 / p95 / p99 / max | >50 / >100 | TPS |
|---|---:|---:|---|---:|---:|
| 1 before, 0 | 0 / 0 | 29.93 | 27.68 / 35.25 / 81.15 / 98.91 | 3 / 0 | 20.09 |
| 1 before, 1 | 5 / 0 | 29.41 | 27.32 / 35.30 / 79.89 / 88.62 | 4 / 0 | 20.08 |
| 1 after, 0 | 0 / 0 | 29.97 | 27.66 / 36.96 / 76.14 / 89.08 | 4 / 0 | 20.08 |
| 1 after, 1 | 155 / 0 | 29.54 | 27.34 / 34.49 / 75.64 / 86.98 | 3 / 0 | 20.08 |
| 256 after, 0 | 0 / 0 | 30.75 | 28.37 / 36.36 / 77.67 / 117.31 | 5 / 1 | 20.08 |
| 256 after, 1 | 346 / 0 | 31.52 | 28.54 / 41.08 / 75.34 / 90.30 | 5 / 0 | 20.07 |
| 256 after, 2 | 382 / 131 | 30.33 | 27.91 / 37.08 / 76.11 / 85.49 | 3 / 0 | 20.07 |
| 256 after, 4 | 302 / 161 | 29.61 | 27.55 / 36.09 / 65.13 / 79.57 | 5 / 0 | 20.06 |

**This fixes priority, not tick cost.** At normal capacity one worker spent
14.97 ms of CPU in kernels across 200 ticks, including 1.80 ms unused. The
owner spent 7.20 ms on shared admission and dispatch, 2.22 on sensor
preparation, 4.44 on sensor capture, 9.42 validating and 2.80 installing.
One worker lost to inline in that run. Tracing, fixed order, variable AI
and a single launch per condition prevent a speed or scaling claim.
Another game JVM peaked at 131% and 1,083% CPU in the first two launches.
None appeared in the third. All arms missed 25 ms p95. Off, observe and
shadow had 5/1/1, 4/1/0 and 2/1/0 ticks over 100 ms by launch. The additional
inline spike was step 150. None of the 16 spikes had a generation, travel
or GC marker. The cause is unresolved. Keep the sites opt-in.

December 18, 2026. Integrated Auram 2133 `14b4799ed9a16275b548a537ea3cda129730e0cc`,
715 loaded entries. Same stopped world, Core, 16-core M4 Max, Forge 47.4.10,
Temurin 17.0.18 and 20 GiB G1 as [the one-slot replay](#who-gets-the-last-slot).
100 warmup ticks per window. Local `/private/tmp/chronos-shared.BhnwQoDa`
contains `run.sh`, `before-shared`, `after-shared`, `after-workers`, the
matched jars, load samples and `--csv` exports including CPU, allocation,
heap, GC and interaction probes. `browser.py` checked submission and use in
both viewer versions at 390 and 1,280 pixels. Loaded SHA-256:

- Before `6a0cbadf39b2a2bceeb7754a480bc9118a5d63b7` plus just the smoke option:
  `1657c912d96f42af477aa8c1de4000c00ab8c44aaf051ec2080621186f5b5c5d`.
- After `d741cb47578bce565c1a49bfc0d1dc9871480a9f`:
  `c976dd6ffa2a3819526e0db521bf179f7119364fe15747e3e891a1ebb685f447`.
- Smoke before `32e50f5cdb0b92a2f958581a946b2021ba7607bf940aaa1b3d468828b5984927`,
  after `2b04499c83ae487da408e6e9dfd03dbcae8b4c8b96d195b46d190b4c10889f32`.
  All uncompressed archive members matched.

## Nearby player and sleeping machines

**Skipping visits worked. It did not make this base faster.** The earlier
nearby control measured pickup and bottles. This one includes sleeping
campfires and boxes, dispatch and standby. The [integrated recipe](CHRONOS_LAB.md#open-a-sleeping-box)
keeps one stationary spectator at a 144-station workshop in two areas for
all 11 windows. The seed and all three final saves have `playerGameType=3`.
This measures a nearby client, not an interacting player or survival play.
Three fresh launches used the [mixed trial rule](#timing-protocol), with
orders 0123, 2031 and 3210 followed by their reverses. No captures, menu
requests, extra test box or worker jobs ran in the timing arms.

Each arm made 1,948 transfers, including 188 into boxes, 32 brews and 96
smelts in 760 ticks per launch. At 19.98 to 20.01 TPS that is about 51.2
transfers, .84 brews and 2.53 smelts per second. All block endpoints agreed.
Apply recorded 1,214 parks, 21,072 skipped list visits and 12 write wakes
per launch across the server. The counters do not isolate the workshop.

Server CPU saved against the faster of off and prior was -.040, +.015 and
+.006 ms/t. Median .006 missed both .025 control drift and the .100 floor.
Using the faster off control gave -.001. Removing switch ticks gave +.006.
Pooled results include all 2,280 ticks per arm. Times are ms/t, allocation
is server KiB/t, heap is peak MiB and GC is total ms. Process CPU, heap and
GC include the client. The read probe is server p95 in microseconds.

| Arm | Server CPU / elapsed / process | Allocation | Heap / GC | Full ms mean / p50 / p95 / p99 / p99.9 / max | TPS | Read |
|---|---|---:|---:|---|---:|---:|
| Off | 3.202 / 3.222 / 46.76 | 1,005 | 13,869 / 39 | 2.84 / 2.65 / 4.76 / 5.58 / 7.27 / 10.07 | 20.00 | 11.38 |
| Control | 3.232 / 3.262 / 48.09 | 1,011 | 13,813 / 40 | 2.88 / 2.63 / 4.83 / 5.76 / 12.48 / 37.96 | 19.98 | 11.42 |
| Prior | 3.251 / 3.284 / 46.10 | 1,014 | 13,857 / 66 | 2.92 / 2.68 / 4.77 / 5.76 / 17.66 / 52.74 | 20.01 | 11.17 |
| Apply0 | 3.208 / 3.223 / 45.17 | 966 | 13,754 / 24 | 2.88 / 2.67 / 4.73 / 5.58 / 8.47 / 37.57 | 20.01 | 11.04 |

No p95 exceeded 8.19 ms, including warm windows. Only B exceeded 50 ms,
once at server tick 2400 in prior. Neither generation nor GC was recorded.
No tick exceeded 100 ms. No competing game JVM appeared in six-second
samples. Gradle ran during B's boot and the Python tests overlapped part
of B's `4-switch0` window. Treat B as potentially contended. A and C alone
also disagree on the direction of the change.

December 18, 2026. Integrated Auram 2133 `06b45fdb61a80fee348431c23ad6b4f11a488c8d`,
715 loaded entries, Forge 47.4.10, M4 Max with 16 cores, Java 17.0.18,
20 GiB G1. Local root `/private/tmp/chronos-near.UaAUqJ8I` contains
`run.sh`, `nearA`, `nearB`, `nearC`, `ABC.json`, manifests and load logs.
Each run copied the stopped `chronos2/client-seed` save. SHA-256:

- `level.dat` `9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`
- Core 1.0.429 `fb4e83d95cd50b0921bd66873bb8b8dc6cbc63cab5b43f1667add673d9e267d7`
- Chronos `d741cb47578bce565c1a49bfc0d1dc9871480a9f`, production `4d53e21c71ce9ffd4e00dedf213228f4d0b2d4d9a362830b9042921176b5a5bb`
- Smoke `61288a9301c68fa0e3aa1be9a90bd6c957b78cbd6874730d9bf523e394849b8a`

### Opening a sleeping box

The box at `335 98 8` needed **49 of 220 visits** with sleep enabled.
The lid moved for ten turns and settled for one on each of four transitions.
Five more visits parked it. The scheduler omitted 163 visits while closed
and eight while open. Both off windows made all 220 visits. We checked
both progress fields every turn against the actual server menu transitions,
not against when the client sent its request.

The hopper at `336 98 8` delivered carrots on steps 5, 13, 21, 91, 99,
107, 115 and 123 in every window. The player took three, then five. All
14 requests showed the right stack. Request to first correct stack took
51.60 ms at the median and 121.20 ms at worst. The first two attempts,
`menu` and `menu2`, failed at step 91. The saved player was a spectator:
the menu showed the carrots but the lid stayed shut and the stack never
moved. Only this disposable interaction test now switches to creative.

We ran off, shadow1, apply0, apply1, apply2, apply4 and off in that order.
Each window matched 31,680 workshop observations. Only the map calculation
ran in shadow during `shadow1`. Machines applied the same sleep settings
in all five non-off windows. Each live worker window consumed 63 map bands,
reused eight and computed nine inline. Two and four workers overlapped on
53 and 115 pairs respectively. No worker owned the box or the hopper.
The world reopened with all sites off for 60 ticks.

This was a traced correctness run. Full-tick p95 stayed at or below 11.14 ms.
The first measured turns of off and shadow1 took 136.38 and 62.99 ms at
server ticks 281 and 741. Neither recorded generation or GC. These were the
only ticks over 50 ms. The first exceeded the 100 ms target. The replay
does not establish a latency improvement.

Same integrated pack, seed and host as the stationary comparison. Use the
[menu recipe](CHRONOS_LAB.md#open-a-sleeping-box) with
`--property mixin.debug.export=true --property 'mixin.debug.export.filter=net.minecraft.world.**'`.
Local run `/private/tmp/chronos-near.UaAUqJ8I/menu3`, reports `menu3.json`
and `menu3-proof.json` alongside it. `javap -c -p` on the loaded transforms
showed `MachineDispatch.pass` before the independent list probe in `Level`,
the bound guard and visit probe in the chunk wrapper, `Wake.inputChanged`
on shulker count changes and `ExplorerPreview.open` in `MapItem`.
AuramChronos `587df29456b5421ad47bd44a0f86dbc469f5b4f3`, version 1.0.0,
loaded SHA-256:

- Production `ffbf0d5b9912b1ae0d4195c9e75248f7ad84f2e2472038e9d4249a5b6fb732ca`
- Smoke `ff7be3c0cf0bd9ae19318faf7ad6035a59f32fbbf99a00ed2c98f16bc15fa3c6`

### Where the skipped visits went

The [menu replay](CHRONOS_LAB.md#open-a-sleeping-box) now checks each
sleep interval of the player's box against independent visits. Across all
five enabled windows, the same 45 parks accounted for all 6,754 omitted
visits per window. Twelve ended on input changes and two on lifecycle
events. The remaining 31 were still parked at export. No list resets or
lost spans. No detector was part of this replay.

| Overworld chunk | Family | Skipped visits | Input wakes | Lifecycle wakes | Still parked |
|---|---|---:|---:|---:|---:|
| 20,0 | Shulker box | 1,899 | 6 | 0 | 9 |
| 26,0 | Shulker box | 1,728 | 2 | 0 | 8 |
| 20,0 | Campfire | 1,579 | 3 | 2 | 7 |
| 26,0 | Campfire | 1,548 | 1 | 0 | 7 |

The 144 workshop stations accounted for 3,120 campfire and 3,456 shulker
skips, checked by position against the list probe. The player's box added
171. The other seven came from the order test fire at `328 104 8`. In
`apply1`, the player's box skipped 40, 4, 73, 4 and 50 visits. The second
open arrived one tick later than in `apply0`, which recorded 40, 4, 72,
4 and 51. The server totals alone would hide that difference.

Each of seven windows matched 31,680 observations. The player took eight
carrots in each. One, two and four workers supplied 59, 63 and 62 explorer
map bands respectively. Four, zero and one late bands fell back to the
owner. The two multi-worker windows had 47 and 123 overlapping pairs.
Full-tick p95 reached 11.63 ms. The first measured ticks of off and shadow1
were 142.42 and 58.94 ms at ticks 281 and 741, with no recorded generation
or GC. Only the first missed the 100 ms target. No competing game JVM
appeared in the samples. Tests and report inspection overlapped this run.
This checks attribution, not speed. The world reopened for 60 ticks with
all sites off.

December 18, 2026. Same host, seed, JVM, Core and commands as the menu
replay, including mixin export. Pack source `6b3144d59263c86b6a6a5a4619a7c995a5f66930`,
715 entries. Local root `/private/tmp/chronos-near.UaAUqJ8I` contains
`sleepProof`, `sleepProof.json`, `sleepProof-proof.json`, `sleepProof.html`
and the load and bytecode records. The transformed level, wrapper, shulker
and map item retained the hooks listed in the menu replay. AuramChronos
`4d0b89ba170e9978014f2eea41a38e95f83c4a04`, loaded SHA-256:

- Production `1706e5cbf1430fcdbebaae1742aa5fb2ef4bf377867049a4cd2993d1fcab48ad`
- Smoke `5d175c1729a4216fd9a8f7bb17a0159530473edc997d584ba8cfc22e04f3e771`

## Repeated budget losses

**Distance alone let one chunk win all 12 contests in a regression test.**
With one free slot and three live chunks, the nearest now wins the first
three. The other two win the next two. Three requests from the same chunk
count as one lost opportunity. [The rule](CHRONOS_PORTING.md#schedule-work-for-a-future-call)
affects optional work only. It never queues a missed tick for later.

In the [one-slot mixed replay](CHRONOS_LAB.md#live-work-versus-forecasts),
the longest streak fell from 16 denied opportunities in an offline replay
of distance order to 3 in the actual run. Both use the **same requests**.
These counts refer to deadlines where a chunk asked for work, not elapsed
ticks. Three is not a guaranteed maximum. Multiple waiting chunks can
compete, and the lane remembers only 256 of them.

The live window had 143 contests and 54 solo cooking forecasts. The server
used 141 of 143 worker orders, including 13 of the 14 that beat a nearer
live request. At tick 1414, chunk `20,-1` at 12.30 blocks beat `20,0` at
1.80 blocks after three losses. The server accepted `Chronos-1`'s order.
At 1416 neither sensor call used the promoted answer. Both ran synchronously
with stale inputs. The lane declined 335 requests before capture. Of 599
sensor calls, 111 ran inline due to budget, 84 had stale inputs, 62 were
cold and 201 reused a prior order. Shadow had zero promotions. All five
windows matched 215 machine rows and completed 12 smelts each.

**The change did not fix slow ticks.** The one-slot inline and one-worker
windows used 30.49 and 31.33 ms of server CPU per tick. Their p95s were
34.68 and 41.61 ms. Both missed the 25 ms target. At step 250 the worker
window took 101.38 ms. The server spent 43.07 ms of CPU on 39 path
requests that tick. The JVM also recorded 18 ms of GC. The worker sorted
items, not paths.
Across the entire window, admission and dispatch took 5.17 ms on the server.
Workers spent 6.73 ms of CPU, including .76 ms unused. Off, observe, shadow,
inline and one worker had 6, 3, 6, 4 and 5 ticks over 50 ms respectively.
Off had three other spikes over 100 ms and observe had one. None of the
five spikes had a generation or travel marker. The AI made 601 inline and
599 one-worker sensor calls. These traced windows cannot establish speed.

With the normal 256 slots, the server accepted results from all configured
workers. An overlap counts a pair of accepted orders from different chunks
and threads whose computation intervals intersected. It does not measure
time saved. The machine observations matched again. Each window completed
12 smelts. Sensor calls varied from 598 to 601.

| Workers | Accepted orders | Overlapping pairs | Server CPU ms/t | Full p50 / p95 / p99 / max ms | >50 / >100 ms |
|---|---:|---:|---:|---|---:|
| Inline | 0 | 0 | 30.54 | 27.77 / 37.12 / 76.66 / 99.13 | 3 / 0 |
| One | 364 | 0 | 30.72 | 28.38 / 36.59 / 73.97 / 94.87 | 3 / 0 |
| Two | 341 | 117 | 29.93 | 27.58 / 36.03 / 80.09 / 88.01 | 4 / 0 |
| Four | 384 | 247 | 29.56 | 27.14 / 34.27 / 69.92 / 98.33 | 3 / 0 |

The off, observe and shadow controls had 9, 6 and 3 ticks over 50 ms.
One, two and one exceeded 100 ms respectively, without GC, generation or
travel markers. Both saves reopened with all sites off after 60 ticks.

December 18, 2026. Integrated Auram 2133 `358a20d816d849dc7d0320f97f278040c0474bb7`,
AuramChronos `80192192d3765357a1fcb041bfb325a2f94c0c1f`. Same stopped world,
16-core M4 Max, Forge 47.4.10, Temurin 17.0.18 and 20 GiB G1 as the
[mixed replay](#live-work-versus-forecasts). Run the [two lab commands](CHRONOS_LAB.md#live-work-versus-forecasts)
in order. Each window has 100 warmup ticks and 200 measured ticks. Both
launches loaded 715 entries. Six-second samples found no competing JVM.
Local `/private/tmp/chronos-turns.aFRqFHe6` contains `run.sh`, `turns-shared`,
`turns-workers`, both CSV exports, `verified-shared.json`, `verify-workers.txt`
and the transformed `NearestItemSensor` and `AbstractFurnaceBlockEntity`
disassembly. Loaded SHA-256:

- Core 1.0.429 `fb4e83d95cd50b0921bd66873bb8b8dc6cbc63cab5b43f1667add673d9e267d7`
- Chronos 1.0.0 `4c1b0d63d8b6502d8429dfe9d1792af3db67469915f6bef3e82d4eadea0c2132`
- Smoke `a6b1874be62bf86eaf60d22f0cf51e534f4af30dc7edad95e31226ae0b589b3d`

## Scheduled block ticks

**Keep the native queue.** In the [observer replay](CHRONOS_LAB.md#scheduled-block-ticks),
1,024 clocks across 16 chunks gave the scheduler advance notice. But the
entire `LevelTicks.drainContainers` call cost just .1004, .1015 and .1017 ms
of server CPU per tick in three consecutive off windows. Elapsed costs were
.1022, .1032 and .1037 ms/t. Even a free replacement would barely reach
the .10 ms/t threshold. A worker would still need the owner to check and
remove entries and publish the original ticks in order. No worker path was
added. The timer excludes chunk eligibility, block callbacks and neighbor
updates. This says nothing about the total cost of redstone.

All three windows delivered 109,568 observer entries to the ready queue in
80 of 160 ticks after 80 warmup ticks. The queue order, power and pending
tick fingerprints matched at every step. Across 480 ticks the server used
10.06 ms CPU and 10.31 ms elapsed per tick. Full p50/p95/p99/p99.9/max were
10.40/20.41/24.80/43.44/43.44 ms, none above 50 ms, at 20.00 TPS. The
integrated process used 95.55 ms CPU/t, owner allocation was 14,429 KiB/t,
peak used heap 13,002 MiB and GC 73 ms. This single instrumented launch
measures the available work, not a speedup or a production baseline.

December 18, 2026. Auram 2133 `f61bc919182c728a71a252470dcb8a4eb6215502`,
AuramChronos `2367b21ea77485ad6313d14dec71f19eca0e9df0`, M4 Max, 16 cores,
Temurin 17.0.18, 20 GiB G1, Forge 47.4.10, 715 loaded entries. Only the lab
JVM appeared in the load samples. The save reopened with all sites off.
`/private/tmp/chronos-pulse.BCjxSJRp` holds `base-proof/minecraft`,
`base-proof/run.json`, `base-proof.load` and `LevelTicks.asm`. SHA-256:

- Stopped `level.dat` `9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`
- Core 1.0.429 `fb4e83d95cd50b0921bd66873bb8b8dc6cbc63cab5b43f1667add673d9e267d7`
- Chronos 1.0.0 `ce0478da7dea502948e26748af76804d084bc0dfc8fd17166a499dcd92259205`
- Smoke `9b89a6d8b43ec8ff6d2cf6de3dc132076bb52ca45cd20c0b6ee28639d55c72eb`

## Water flush replay

**Water routing accounts for much of the slow-tick cost.** In the [eight-deck
replay](CHRONOS_LAB.md#water-flush-replay), the server spent 13.03 to
19.59 ms of CPU in water slope searches on all ten ticks over 25 ms.
Mean search CPU was only .771, .750 and .752 ms/t across the three off
windows. These are costs, not savings. No worker ran a fluid update.

Each window had 8,576 directional searches on 13 of 160 ticks. All had a
water tick pending at the origin one turn earlier. 2,496 found an outlet.
Search order and result fingerprints, bucket counts, water levels and
pending tick fingerprints matched each step. The decks drained before
the next cycle. Across 480 measured ticks, full p50/p95/p99/p99.9/max were
3.60/14.12/28.51/35.65/35.65 ms at 20.00 TPS, none above 50 ms. One
instrumented launch can't establish a speedup or a production baseline.

**Keep the live search on the server.** The transformed `FlowingFluid`
consults Cubism's planet layout, Create's water wheel checks and Streams
Reflowing's flow rules. An earlier spread can also change the next route
in the same tick. A pending position identifies a chance to prepare work,
not a snapshot of those dependencies. A future experiment should compare
detached predictions against the actual directional decisions before
replacing any call, including when a neighbor changes mid-burst.

December 19, 2026. Auram 2133 `eaae25692bb02761712305215c59109bcb0ee1ca`,
AuramChronos `a72e9adc699030a5d16fcfb29e8972f76e420a32`, M4 Max, 16 cores,
Temurin 17.0.18, 20 GiB, Forge 47.4.10, 715 loaded entries. Only the lab JVM
appeared in load samples. The save reopened with all sites off. See
`/private/tmp/chronos-flow.fEnKXhbx` for `farm/minecraft`, `farm/run.json`,
`farm.load`, `scores.txt` and `integrated.asm`. SHA-256:

- Stopped `level.dat` `9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`
- Core 1.0.430 `ab1258395c679fcf054f88b049a43cf172f39cd9f946bd2757f211d47c6e3103`
- Chronos 1.0.0 `b6acf87d1b4d8420f927014dbe6df45a73726b14c87230d431f550ea5825fa54`
- Smoke `46ced3f0fa8e1d398491aaae8868f343a2b6286a27d548565746ed11e0bbac3d`

## One table and one slot

**Choosing a worker count used to change the navigation algorithm.** With
one worker, navigation built a whole terrain table instead of scanning just
the neighbors it needed. In the [one-slot replay](CHRONOS_LAB.md#share-workers-with-indexed-navigation),
`Chronos-1` built the table for Overworld chunk 19,0 at Y 96 on tick 1363.
The server reused it 10,786 times. It still held the only slot and 3,072
bytes at tick 1540, with an idle worker, an empty queue and a deadline of
1683. No priority rule could admit a job during those 177 ticks.

Ground now keeps the short scan at every worker count. Explicit `ground-memo`
and `ground-burst` experiments can still retain slots. This change does not
evict a table or interrupt a running job. Use `/chronos off` to reset both.

| One worker, one slot, 60 villagers | Before | After |
|---|---:|---:|
| Deadlines with no reservation, out of 198 | 177 | 0 |
| Of those with a live request, blocked / total | 139/141 | 0/145 |
| Item orders used from `Chronos-1`, out of 601 calls | 2 | 142 |
| Cooking forecast batches | 19 | 53 |

After the fix the server used all nine promoted orders. The longest losing
streak was three turns versus ten replaying the same requests by distance.
Other requests still lost individual contests. There were 145 synchronous
budget fallbacks. Shadow compared 135 orders instead of four. Neither run
lost admission records, job records or general spans. The live windows lost
33,237 and 40,212 terrain details respectively, so they cannot establish
per-cell attribution. Both runs matched 355 scripted route observations per
strategy across seven strategies, including explicit tables and bursts.

This is a scheduling result, **not a speed comparison**. Gradle overlapped
the first launch. Autonomous arrivals differed, 24 versus four in live mode.
In the second launch one worker spent 6.845 ms of CPU over 200 ticks,
including .803 ms unused. The owner spent 28.71 ms/t against 28.84 inline.
Full p50/p95/p99/p99.9/max were 26.78/32.22/73.06/75.90/75.90 ms, with
three ticks over 50 ms and none over 100 at 20.06 TPS. The inline p95 was
31.34 ms. Both missed 25 ms. The first live run exceeded 100 ms at steps
150 and 250, with 11 ms of GC at 150 and no generation at either step.

At normal capacity with 30 villagers, the server used 193, 182 and 175
orders on one, two and four workers. The two larger pools recorded 28 and
24 overlapping pairs across chunks, with no lost terrain details. A second
client ran concurrently. The 0/1/2/4-worker p95s were 26.68/26.19/41.73/29.43
ms. Inline step 150 measured 109.15 ms elapsed and 110.06 ms on the
separate owner CPU clock. Two-worker step 298 took 102.96 ms with 35.18 ms owner CPU
and 25 ms GC. Neither tick generated terrain. The traces do not explain
the remaining elapsed time. Do not infer scaling from these windows.

All three launches matched 215 cooking observations per window including
200 consecutive steps and 12 smelts. Each reopened with all sites off for
60 ticks. On December 18, 2026, run order was `before-one`, `after-one`,
`after-many` in `/private/tmp/chronos-lead.3IyM3Hqw`. Use the linked recipe
with `heap=20G` and the same stopped world. The first run used Chronos
`2367b21ea77485ad6313d14dec71f19eca0e9df0` with the new indexed fixture.
The other two used `a2d08009153390126972a34b49ed5e257d359b78`. All used
Auram 2133 `69fa1109fdd5a89f9ca4af3bd70c110efb6b2bf9`, 715 loaded mods,
16-core M4 Max, Temurin 17.0.18 and G1. The exported `WalkNodeEvaluator`
contained the Chronos hazard hook in each launch. SHA-256:

- Seed `level.dat` `9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`
- Core 1.0.429 `fb4e83d95cd50b0921bd66873bb8b8dc6cbc63cab5b43f1667add673d9e267d7`
- Before production `4d7b7965a5627be3d32fb5a2999347501e3651b3b5abbdccf576eef8d705e8f9`
- Before smoke `c98f4d6f8723c1b3b2d3f2b0136dde2c106e4c59c1971c612cebcbffee85d53f`
- After production `e69d5e0cfb6028801ff0b4ca5d001deee7f900940458f62b41aa6596c88d0937`
- After smoke `ced00ebdd886ca5d2daaae97436494f87a05695917877a28aa9abc3b7dcf746d`

## When comparisons fill the pool

**The workers were idle but the scheduler was full.** Two chunks of smokers
had finished their diagnostic calculations. The owner kept both answers
until the end of the next tick. A map preview at the start of that tick
could not submit any work. Sorting the worker queue could not help because
the request never reached the queue.

The [two-slot replay](CHRONOS_LAB.md#competing-forecasts) ran nine fresh
scale-2 previews per window. Each has one inline band and seven requests.
Six previews arrived with both slots occupied by cooking comparisons.
The other three used both slots even before the fix. Each row below held
for **each** of one, two and four workers, not the sum across modes.

| Live preview measure | Before | After |
|---|---:|---:|
| Worker answers used during contention, out of 42 requests | 0 | 12 |
| Worker answers used across all 63 requests | 6 | 18 |
| Immediate inline fallbacks on reservation denial | 57 | 45 |
| Cooking batches admitted | 434 | 434 |
| Individual cooking comparisons verified | 3,424 | 3,328 |

The owner gave up 12 finished comparisons of eight smokers each. It did
not give up any smelting progress. The map shadow control reclaimed zero
slots and still used six worker answers for comparison. Both parallel live
windows had nine pairs of overlapping answers after the change. The 45
remaining denials are expected: seven requests compete for two slots at
once. No job exceeded the limit, and no pending map result survived export.
The two final cooking batches accounted for all 8,192 retained bytes.

All seven windows per run matched the native reference and the other build
on 31,680 ordered station observations, seven order markers, 632 transfers,
32 smelts and all pixels from 11 actions. In each active window the existing
scheduler skipped 3,120 campfire and 3,456 box visits in the fixture. Those
are not new savings. One worker spent 4.225 ms of CPU in 220 ticks after
the change, including forecasts and 2.679 ms of unused work. This proves
priority under pressure, **not a tick-time improvement**. Without optional
forecasts there is no reservation to reclaim. Repeating the [map timing
trial](#how-much-time-could-the-worker-save) cannot measure this policy.

The first scored off tick (server tick 141) took 148.12 ms before and
197.87 ms after. Both missed the 100 ms target with no recorded generation,
travel or GC. All other ticks stayed below 50 ms. These captured runs are
not paired timing evidence. The baseline overlapped Gradle builds.

December 18, 2026. Auram 2133 `e58b4cb3b73560893780c87e4380702f13dd52fc`,
AuramChronos `a2d08009153390126972a34b49ed5e257d359b78` with the new smoke
switches versus `2f7ccd8f569ab57b7925c69852b85cc6d39153c1`. M4 Max, 16 cores,
Temurin 17.0.18, G1 2–12 GiB, 628 loaded entries, seed 104729. Apart from
the two lab artifacts all 569 installed jar hashes matched. Exported
`MapItem`, `Level` and `AbstractFurnaceBlockEntity` bytecode contained
the preview, dispatch and cooking hooks in both runs. SHA-256:

- Stopped `level.dat` `114e3d29bb439a1e7db259cbf4dd8b2f78f86017c9954afeebf2f21aadc2ded7`
- Core 1.0.430 `ab1258395c679fcf054f88b049a43cf172f39cd9f946bd2757f211d47c6e3103`
- Before production `3ec7433656dcee0a00658b69a97d7100552f4005be3c8e4fc7bda633450af2ac`
- Before smoke `1470ab57a894d942aebf392a261c3dc6feadbc53b33184d5e0898da9ce64b107`
- After production `f5e6c3f95c9574708e851b873e2c5d93f296f34da16c35e897b497b34a0e7064`
- After smoke `87cd6af6600f95c919bec91a1efce9463180311ae80e90e34ec9f502a4a0e0f0`

The [normal-limit control](CHRONOS_LAB.md#sleeping-machines-with-worker-jobs)
had the same gameplay results, no forecasts, no yields and zero retained
jobs. One worker supplied 49 of 63 requested bands. The other 14 fell back
immediately. Two and four workers supplied all 63, with 48 and 119
overlapping pairs. Only the first off tick exceeded 50 ms (145.81 ms, no
GC, generation or travel). Other JVMs were active during this control.

Local root `/private/tmp/chronos-live.vhITkp1c` holds the launcher `run.sh`,
`matched-proof` (`chronos-x3zc2eko`), `after-proof` (`chronos-kkq0m516`),
`after-normal` (`chronos-tg8i8ewh`), `before.json`, `after.json`, `normal.json`,
`one.html`, `four.html` and six-second process samples. The earlier
`chronos-kfuni54q` on Core 1.0.429 is not part of the comparison.

### Sharing slots with villager routes

The original rule released finished cooking comparisons but left route
comparisons holding the same scarce slots. All scheduled predictions now
use the [same handle](CHRONOS_PORTING.md#disposable-comparisons). A live
request due now may reclaim a finished comparison. It cannot take a live
prediction or interrupt a worker. With comparisons off there is nothing
to reclaim. **This fixes priority, not steady tick time.**

The [integrated replay](CHRONOS_LAB.md#route-comparisons-and-live-previews)
used two slots. Each window had 20 fresh previews with seven worker requests
each, one repeat and one unsupported action. At most 40 of 140 requests
could get a slot. Each cell with two values shows before then after.

| Workers | Contested previews | No slot for the preview | All worker answers used | Used from reclaimed slots after |
|---:|---:|---:|---:|---:|
| 1 | 10 → 16 | 6 → 0 | 24 → 39 | 24 of 25 |
| 2 | 14 → 11 | 7 → 0 | 19 → 40 | 16 of 16 |
| 4 | 10 → 9 | 5 → 0 | 25 → 40 | 14 of 14 |

One band was late at trace tick 1450. The server computed it immediately
and retired the ticket. Both multi-worker windows had 20 overlapping pairs
after the change. Shadow previews and inline controls reclaimed no slots.
One worker spent 12.107 ms of CPU across 220 ticks, including 8.627 ms
unused, versus 9.854 and 7.941 ms before. These totals include route work.
Villager demand differed across runs. The server still computed every path.
No recorded comparison disagreed. No submission or operation traces dropped,
but the separate ground-use log dropped up to 3,974 entries per window.

All seven windows in both builds agreed on every map pixel and action step,
31,680 ordered machine observations, seven order markers, 632 transfers and
32 smelts per window. The existing sleep rules skipped 3,120 campfire and
3,456 box visits per active window. Full-tick p95 stayed below 25 ms. The
first measured tick in **every** window exceeded 50 ms. Both first off
windows missed the 100 ms target at tick 181, 208.34 and 265.49 ms, with
no recorded GC, travel or generation. No other tick exceeded 50 ms.
These are two instrumented launches, not a timing comparison.

December 19, 2026. Integrated Auram 2133 `17a31ba553e9b0509580a7160f6c1356eb941d6f`,
AuramChronos `ff5d16e2af2c987c5f4516486dfe815ddd0971e8` with the smoke switch
versus `75d29fd284bf114ddafcdb375974d68a536820a8`. M4 Max, 16 cores, Forge
47.4.10, Temurin 17.0.18, G1, 20 GiB heap limit, seed 104729. Both loaded
715 entries. All 612 other jars matched. Six-second samples saw only the
lab JVM. Local `/private/tmp/chronos-priority.1sldnCHQ` holds `run.sh`,
`before.patch`, `after.patch`, both `minecraft` directories under `before`
and `after`, JSON reports and load logs. SHA-256:

- Stopped `level.dat` `9bb0f1b37685d904877e175f0d460f17a10ea2c332ccea36729ca03d98e765fa`
- Core 1.0.430 `ab1258395c679fcf054f88b049a43cf172f39cd9f946bd2757f211d47c6e3103`
- Before production `65c0916ed6616703cad12b9f71c8f30a6e54c7a0cff351364d38903df7908557`
- Before smoke `97b6b19580832a0c6611df0a0c658bd1ede1d3fe5cbd4a5f0766e796210b29ec`
- After production `ca051724f8afe064876f3909703ada0b6416f41778ae72f3088d57d9c782d856`
- After smoke `69d28ab388f26690b3e096cfd740b035d7419031a7ab5232d29c8b1d12a5072a`

## Recommendation

Keep the existing Phase 3 settings. The two new machine reads reduced
allocation, but the CPU saving in the early dense switchbacks did not hold
across launches. Neither change skipped a machine tick. One worker replaced
real sorts without improving owner CPU. More workers did not consistently help. The
contention, variable AI progress and observed spikes also rule out a claim
of control non-regression. Keep the experiments behind independent
commands. Lower host load alone did not make the machine gain repeatable.

For hoppers, keep the real section search. Do not cache absence across
calls or bypass Pehkui. The section screen measured only a small saving
even before accounting for the remaining queries and live validation.
Keep [barrel traversal](#blocked-barrel-scan) native too. The direct loop
missed the CPU threshold even with 384 blocked hoppers.

The [storage repeats](#storage-repeats) did not justify raising the machine
count again. Keep [locked contacts](#locked-hopper-contacts) native too.
The [switchbacks](#workshop-switchbacks) cleared the primary CPU threshold
on the dense mix, but not with a stationary player in the ordinary workshop.
The [moving player trial](#moving-player-and-furnace-menus) also failed to
show a repeatable gain without competing clients.

To test the narrow async win, run `/chronos apply explorer` and compare
`/chronos workers 0` with `/chronos workers 1` on **new** scale-2 previews.
Use `/chronos off` to stop. A repeated grid can reuse the previous answer
without a worker. One worker saved owner time under lower load, not reliably
under contention. More map trials would not address steady workshop latency.

**Stop expanding by visit count.** A second event source proves the scheduler
can be reused. It does not justify chasing cheaper and cheaper tickers.
The [unloading lines](#double-chest-unloading) rule out a wake index for
empty chest scans alone. Start the next investigation with the largest
contributors to real slow ticks, then identify which can sleep or be
prepared independently before adding a binding. A blocked
hopper still invokes live insertion hooks. It cannot sleep on a local slot
change alone.

For workers, the [whole search probe](#whole-path-searches) ruled out using
the shuttle script as evidence of ordinary advance demand. Prioritize
optional preparation, never delay a due transfer or a mob's decision.
