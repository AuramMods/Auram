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
256 brews and 1,024 smelts. Use `--csv RUN` for per-window rates and timers.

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
