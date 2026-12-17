# Chronos Phase 4: machine reads and async computation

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
