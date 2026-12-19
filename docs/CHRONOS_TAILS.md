# Chronos: natural autosaves

**No change for players.** Recurring saves used less server-thread CPU in
all three dedicated runs, but the median save-time difference (63.50 ms)
was smaller than the median variation between native saves (95.69 ms).
We removed the patch. Neither a shorter pause in a player world nor the
absence of new stalls was established. See the [decision](#confirmation).

## Why test the registry, not quest writes?

On December 19, 2026, two unchanged dedicated saves took **84 and 98 ms**.
Both spent most of the Forge hook on the server CPU rebuilding ordered
registry snapshots. Neither rewrote quests. The earlier [306.55 ms
sample](CHRONOS_WORKSHOP.md#natural-autosave-profile) had caught both jobs
together. That combination was real but did not recur on unchanged saves.

### What ran

No stopped player base was available. The [isolated replay](../scripts/chronos_tails/README.md)
used the same stopped workshop world on an M4 Max (16 cores, 128 GiB),
Temurin 17.0.18, 2–12 GiB, Forge 47.4.10. No players on **D3** (dedicated,
5/10 view/simulation). No stations there: this measures server-wide save
work, not dedicated gameplay. **I1** ran a hidden integrated client at 5/5,
60 fps cap, shaders off, one stationary player, two areas × eight copies ×
nine station types. No travel or generation in recorded windows. The
clocks and hosts stay separate. Other Java processes used median 559% and
482% CPU respectively (15 s samples, 100% = one core). Neither was idle.

Both ran 30 Chronos-off windows of 100 setup/warm-up plus 900 measured
ticks, server ticks 141–30040 with the gaps retained in the outer log.
No forced save. The last two saves followed actual title edits 200 ticks
earlier. The scorer checked the loaded mod hashes, completed windows,
quest flags and writes across 39 levels per save. Both chapter files
contained the first edit before the second, then the second after shutdown.
I1's earlier pause save meant its first **scheduled** save was already clean.

### Natural events

Milliseconds. Pairs are elapsed / current server thread CPU. Tick is the
game's tick timer. Save is inclusive `MinecraftServer.saveEverything`.
Full quest write includes SNBT and file writes. Snapshot is
`RegistryManager.takeSnapshot(true)`; encode is the **subsequent** 117
(I1: 118) `Snapshot.write` calls. Do not add nested columns. MB are
decimal bytes allocated on the owner during save. No collection time
increment on these ten ticks.

| Host / tick | Tick | Save | Full quest write | Snapshot | Encode | MB |
|---|---:|---:|---:|---:|---:|---:|
| D3 6000 | 456.18 | 452.64 / 347.00 | 224.51 / 186.70 | 112.91 / 71.71 | 12.45 / 12.59 | 158.54 |
| D3 12000 | 85.24 | 83.95 / 60.83 | 0 | 38.38 / 38.34 | 7.35 / 7.42 | 72.89 |
| D3 18000 | 100.02 | 98.18 / 91.72 | 0 | 58.65 / 58.66 | 12.67 / 12.77 | 73.24 |
| D3 24000 | 187.88 | 185.76 / 144.04 | 93.87 / 72.60 | 46.01 / 45.98 | 8.88 / 8.95 | 152.41 |
| D3 30000 | 165.16 | 162.62 / 155.34 | 75.71 / 74.87 | 51.75 / 51.65 | 10.15 / 10.13 | 151.92 |
| I1 6000 | 152.51 | 142.80 / 133.27 | 0 | 73.48 / 72.81 | 14.16 / 14.29 | 75.69 |
| I1 12000 | 99.53 | 92.92 / 83.07 | 0 | 57.63 / 48.78 | 10.38 / 10.45 | 74.98 |
| I1 18000 | 184.03 | 174.58 / 139.87 | 0 | 69.30 / 69.20 | 14.96 / 15.09 | 76.01 |
| I1 24000 | 238.86 | 227.61 / 221.42 | 113.39 / 112.46 | 66.43 / 63.55 | 11.58 / 11.68 | 154.68 |
| I1 30000 | 243.08 | 236.45 / 232.88 | 107.00 / 105.72 | 68.04 / 68.03 | 14.86 / 15.00 | 154.31 |

The unchanged D3 level saves outside metadata took 30.16 / 7.12 and
14.11 / 8.13 ms. That first gap is not recoverable registry CPU. Across
both hosts the FastAsyncWorldSave handoff itself took 0.005–0.016 ms;
that says nothing about later IO. Each dirty save cleared `shouldSave`
once and called SNBT 246 times. None of the four clean controls called
it. Absolute drift was 14.225 ms clean and 23.139 dirty on D3, 81.660
and 8.834 on I1. Deliberate edits do not establish a normal edit rate.

### Decision before implementation

Close the quest hypothesis. Test **only** ordered ID reconstruction in
Forge's disk snapshot on D3. The whole snapshot averaged 48.518 ms,
3.41× clean control drift. That is an upper bound, not a forecast. At
91.067 ms per save the 20% rule needs 18.213 ms. This leaves about 30 ms
for all remaining snapshot work, including live key lookups, validation,
copying, aliases, blocked IDs and overrides. Encoding must still build
fresh mutable tags. I1 confirms recurrence but its clean drift exceeds the
entire snapshot. Do not use it to estimate a win.

Compare the inclusive wall time of unchanged recurring natural saves
against native, never first vs warm. Require a median reduction of at
least 10 ms **and** 20%, larger than matched control drift, favorable
direction in three independent JVMs, attributable work removed, exact
persistence and no displaced stalls or other material regressions. A loss
or ambiguous trial ends the search. The separate play targets remain
p95 ≤25 ms and zero non-generation ticks over 100 ms.

## Confirmation

The only intervention was inside `ForgeHooks.writeAdditionalLevelSaveData`
on the server thread. Forge rebuilds a sorted ID tree in each
`ForgeRegistry.makeSnapshot`. Instead, `RegistrySaves` cloned a private
`SavedIdTree` and checked **every** native lookup, immutable key identity,
numeric ID and iteration position. On a mismatch it rebuilt the prefix and
continued natively. Only a successful snapshot published new templates.
No shared writable tree or tag, worker, deferred save or change to aliases,
blocked IDs, overrides, packet generation, encoding or disk writes.

**Proof.** The Java 17 build passed 101 tests. We checked transformed
Forge code and ran one full-pack differential replay (`chronos-a7q8uzj2`)
and restart (`chronos-qoxc6y6t`). Native and enabled Forge metadata matched
as tags and compressed bytes, including after changing returned data and
reloading resources. A private Forge registry exercised successive changes,
aliases, a blocked ID, removals and a throwing lookup. A failed compressed
write to an invalid path succeeded on retry to a valid path. Forced saves,
shutdown, restart and both on-disk copies matched the 117 native registries.
All 118 sync payloads matched byte-for-byte. This tested packet generation,
not a successful multiplayer login or a crash during file replacement.

**Timing.** Three fresh D3 copies, one series, no attribution agent, title
edits, forced saves or debug exports. Only the smoke clocks around the save
and snapshot remained alongside the standard trial clock. B seeded on tick
6000 in each JVM (not scored). At 12000, 18000, 24000 and 30000, A called
native code with the switch off and B reused 76,598 IDs across 117 registries.
The switch changed at the save, not throughout the preceding interval.
All 15 natural `level.dat` samples and six final/backup copies matched D3's
entire `fml` compound and expected world age. All servers exited normally.

| Launch / order | Mean save A / B ms | A − B ms | Saving | Native spread ms | Snapshot CPU saved ms | Save CPU saved ms |
|---|---:|---:|---:|---:|---:|---:|
| C1 `ABBA` | 103.04 / 39.54 | 63.50 | 61.63% | 78.52 | 48.06 | 63.78 |
| C2 `BAAB` | 113.36 / 92.09 | 21.27 | 18.76% | 95.69 | 11.14 | 10.25 |
| C3 `ABBA` | 174.98 / 96.66 | 78.32 | 44.76% | 229.33 | 18.62 | 15.70 |
| **Median of differences** | | **63.50** | **44.76%** | **95.69** | **18.62** | **15.70** |

From the [15 events](chronos-save-events.csv), subtract the two B saves'
mean from the two A saves' mean **within each JVM**, divide by that JVM's
A mean for percent, then take the three medians separately. Drift is the
larger of D3's 14.225375 ms and the median absolute A/A difference. All
three differences were positive and the medians cleared 10 ms and 20%,
but **none beat its own native spread**. The last C3 pair actually lost
30.81 ms. A 63.50 ms elapsed difference is not 63.50 ms of removed work:
the median saving in owner CPU for the whole save was only 15.70 ms.
Both arms still allocated about 72 MB per recurring save.

**Decision: inconclusive, do not ship.** Five attribution launches including
failures, two leads, one design, one proof with restart, no repairs, three
confirmation JVMs, no replacement or production-only pair. No load outliers
discarded. About 90 min attribution, 15 min implementation/proof and 86 min
confirmation on December 19. No further trial. The unmerged source and smoke
hooks were removed. A clean build passed 98 tests and both jars matched the
pre-experiment builds entry for entry. No release or setting change.

## Tick and workload checks

[All windows and spike IDs](chronos-save-windows.csv) include CPU, allocation,
GC, peak heap, local read p95 and threshold rates. `all` includes the first
900 recorded ticks (`cold`); `warm` excludes just those. P, A and B group
six-window blocks by the save they contain, not by treatment of every tick.
They describe host load, not a per-tick effect. Process CPU and TPS use
consecutive starts inside windows; owner CPU spans Forge callbacks. The
local read is not network latency. `!` marks >100 ms. Outer-only IDs use
the broader attribution clock, including setup and gaps, never added to
native counts. Other Java CPU excludes the lab JVMs, including D2's failed
client. No generation or travel in the recorded lab windows.

| Run | Ticks | Mean / p50 / p95 / p99 / p99.9 / max MSPT | >50 / >100 | TPS | Other Java CPU, median |
|---|---:|---|---:|---:|---:|
| D1 rejected | 5,400 | 3.48 / 2.84 / 5.55 / 9.13 / 33.03 / 459.10 | 2 / 2 | 20.023 | 807% |
| D2 rejected | 5,400 | 3.56 / 2.91 / 6.16 / 9.54 / 41.76 / 295.42 | 4 / 3 | 20.016 | 758% |
| D3 | 27,000 | 1.74 / 1.43 / 2.92 / 4.51 / 31.97 / 456.18 | 14 / 5 | 20.000 | 559% |
| I1 | 27,000 | 4.62 / 3.90 / 8.38 / 13.91 / 41.00 / 243.08 | 17 / 6 | 20.011 | 482% |
| C1 | 27,000 | 1.76 / 1.07 / 3.67 / 9.69 / 49.03 / 1086.90 | 25 / 7 | 20.008 | 109% |
| C2 | 27,000 | 1.83 / 1.32 / 3.88 / 7.54 / 24.80 / 210.33 | 11 / 4 | 20.000 | 205% |
| C3 | 27,000 | 2.23 / 1.70 / 4.48 / 9.23 / 42.15 / 380.29 | 17 / 5 | 20.000 | 736% |

D1 and D2 lost station activity after five minutes without a player ticket:
144 smoked items fell to 128, then the blocked station check failed. Reject
all six recorded windows each. The separate D2 client never joined (114
missing DimDoors blocks and 114 items at handshake). Only I1 maintained
all 144 stations: per window OPEN 32, LOCKED 64, BLOCKED 32, FEEDING 1024,
BOTTLES 0, BREW 16, SMOKE 144, CAMPFIRE 0, RACK 128. D3 and C1–3 verified
two empty bases, no players or scripted production. No claim about busy
dedicated bases. All five valid lab runs met p95 ≤25 ms. **Each still had
non-generation ticks over 100 ms.**

- D3 and I1 had four severe save ticks each. D3 tick 6012 and I1 tick 7200
  took 132 and 110 ms on the outer clock but only 14 and 17 ms owner CPU.
  Cause unknown. I1 also had a 154 ms first measured reset. Separate startup
  and gap counts >50 / >100 were D3 5 / 1 and I1 23 / 11.
- C1–3 had **16** severe ticks in 81,000 measured ticks: three first saves,
  three recurring A, two recurring B and eight outside saves. No collection
  time increment on those ticks. C1's 1,073 ms first save used 423 ms CPU,
  only 102 ms in the snapshot. Five other severe C1 ticks clustered from
  5494 to 6192, including one before seeding. Owner CPU was 5–43 ms each;
  host load rose above 23. C2 tick 20165 and C3 ticks 10165 and 13165 each
  used 25–36 ms owner CPU in 109–131 ms. The wait source remains unknown.
- Around each recurring save the worst **other** tick within ±40 ticks was
  20.60 ms. Stop to all dimensions saved took 243 / 279 / 150 ms. Neither
  observation rules out later stalls. C2's B blocks used **more** process
  CPU than A (7.31 vs 6.19 ms/t); C3's B blocks had 91 vs 16 ms GC. C3's
  first and last A saves coincided with 1,343% vs 204% other Java CPU.
  These differences preclude a clean regression or disabled-cost claim.

## Independent controls

- Re-scored [populated POI searches](CHRONOS_BURSTS.md#populated-searches)
  with `chronos_trials.pooled`, `known-standA` through `F`, windows 8–19,
  9,600 ticks per mode. All six favored indexed: median 1.280 ms/t owner
  CPU vs off and 0.855 vs ground. Still 13 indexed ticks >100 ms.
- `standalone01/take-1`, `factory.megabase`, Java 17.0.21, 96 lines, eight
  shafts, 576 products (18/s), zero generated chunks. Perfkit #24
  `summary.json`: 640 server ticks at 20 TPS, mean / p50 / p95 / p99 / p99.9
  / max 8.682 / 8.038 / 13.108 / 18.410 / 25.330 / 25.330 ms, none >50.
  Game/process CPU 6.856 / 54.130 s over 31.001 s sampled, peak heap
  10.659 GB, GC 7 ms. No allocation or interaction estimate. #19
  `server-cpu.sparkprofile`, async 4 ms CPU samples normalized by #25
  `ticks.csv`: inclusive `tickServer` 7.08 ms/t and `tickBlockEntities`
  493.8 µs/t on the Server thread. No matching save frame. This short
  capture cannot estimate autosave cost. Do not pool either reference.

With `AURAM_BENCHMARKS` pointing to `standalone01`, use a fresh `$db` and
the source numbers from the resulting report:

```sh
performance/perf inventory --db "$db"
performance/perf ingest --only take-1 --db "$db"
performance/perf report take-1 --db "$db"
for id in 19 24 25; do performance/perf info "$id" --db "$db"; done
performance/perf top 19 --thread '^Server thread$' --per tick --by total \
  --grep 'Level.tickBlockEntities|MinecraftServer.tickServer|saveEverything|ServerQuestFile|ForgeHooks.writeAdditionalLevelSaveData' --db "$db"
```

## Replay identity

Pack `038835f4ddd53dbd9e9f1acfc94d918e04b9e0c1`, Chronos
`a72e9adc699030a5d16fcfb29e8972f76e420a32`, [observer and scorer](../scripts/chronos_tails/README.md)
at `df3479c4`. Attribution order D1, I1, D2 plus client, D3. Dedicated
directories `chronos-ocqmho9p`, `chronos-g5adfjkt`, `chronos-2g1nz8fd`;
C1–3 `chronos-7xqx3qir`, `chronos-pkaiqpv1`, `chronos-45zw2xg4`.
Of 576 dedicated files staged, 34 became `.jar.client`. I1 had all 576
matching hashes among 619 files. The trial replaced only the Chronos pair.

For audit, the isolated patch was built with `./gradlew clean build --no-daemon`.
It is not in either repo. Its smoke flags were `-Dlab.registryProof=first`
with `-Dlab.reload=true`, then `-Dlab.registryProof=restart` on a saved copy.
Timing used the sparse command without the agent, with `-Dlab.registryOrder=`
set to each order above. `RegistryClock` toggled `auramchronos.saveIds` for
each save. The event CSV records inclusive ns, owner allocation in bytes,
adjacent native maximum in ns and the nearest 15 s other-Java CPU sample.
The [standard scorer](../scripts/chronos_trials.py) supplied pooled clocks.
The CSVs allow rescoring without restoring rejected code.

<details>
<summary>SHA-256 identities (jar sets use JSON of filename → SHA-256, sorted keys)</summary>

```text
seed level.dat      114e3d29bb439a1e7db259cbf4dd8b2f78f86017c9954afeebf2f21aadc2ded7
dedicated stage     ae6c865cba7f8c98795e013e0198f40a542de5995978f4c77dbbaa9e5f980838
integrated stage    f3c20a4f10637d3b006eef7c88f3d2a41811d07fa1aa10616fa27b8a95d819a3
trial stage         35f9698dcf8ad34a1f13284d5ebcf583c9f0cb891a644ba59628ba0e908335a1
Core 1.0.435        4fd41d54c7493bc25c7d535d016f6641f9bd31bed611b97e65c40b646f115a3a
FTB Quests 2001.4.17 0c9e8a8a0cbeb2f77f9f50a412758e66fb01d638c8b43feef7262d8c2cedd60d
FastAsyncWorldSave 2.6 31283f2d8ad9462cb9619cc1bd2e61afa24939b91dcf46c87d5495e3c61207f7
Chronos             c3f5abf02e469bec6b61cf4a0577aeb994af31aef7a94e55d2a88bb283dd4f44
smoke               d1c115128215b944c74888b2b3f3c9f5ad827f0be99a9953fd37ec9b57c82156
observer            b136d7226780fa0b7fc5752a1079b3ddeed44fc03199d0f6c3d4ef9e3c752195
clock               c09d2b620b31ce0355dea8fbd247cfed56d9a13aad44485aeb82ead3d0c45a3c
trial patch         b10e9b32525e48f7abc05aa1242bb9a33f7a2ff6eea3c163f84bd31c80353f09
trial Chronos       635be0cb57227ac15def9e236c225db93ddcbe3f0af2662d63906cf29c38b598
trial smoke         7db41a8701291aa8c9ec71c065f754164ef651c4647e8608a1fe3894c28995a8
D3 observer CSV     70bb408846678e26dff0e0c133e77161087c3a218a05b8e8929c3a26a9df8849
I1 observer CSV     d7c5978a1650624cc2ff4e37157c87ffbb40fb56b74ba30b2b0fd67d7d528fc0
```

</details>
