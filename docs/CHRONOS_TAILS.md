# Chronos: natural autosaves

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
