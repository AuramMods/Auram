# Chronos decisions

## Current priority

The [next phase](CHRONOS.md#keep-gameplay-responsive-under-load)
prioritizes moving heavy decisions off the server thread and keeping player
interactions and mob decisions responsive under load. Higher total CPU use is
acceptable. A port can proceed without showing an average TPS improvement.
Verify that gameplay uses the worker result and that saturation does not
force the same heavy calculation back onto the server thread. Keep timing
and correctness limits explicit for each family.

Chronos remains opt-in. The decisions below concern earlier builds and their
specific trials. Their profitability and reopening criteria apply to those
trials only.

On December 19, 2026, Auram `23a9a0c8` bundled `AuramChronos-1.0.0.jar`
with SHA-256 `821db595089d4cfd5dfedf87e3d845882d4fe2daf132aa6f8d06ada4ed4cc781`.
Its class list lacks `TickOrder`, `MachineDispatch` and `DeadlineQueue`.
[Source at a72e9adc](https://github.com/AuramMods/AuramChronos/tree/a72e9adc699030a5d16fcfb29e8972f76e420a32)
was 38 commits past `v1.0.0` at `e819ba1`. Development builds can display
the same version. Use the loaded hash, not the version string.

## Earlier decisions

| Question | Evidence and decision | Reopen only with |
|---|---|---|
| [1. Can cooking advance?](CHRONOS_RESULTS.md#what-runs) | Bounded arithmetic and guards work. Live cooking can replace a single progress write. A 100-step shadow calculation eliminates no productive turns. | A complete observer, writer and callback contract. |
| [2. Can workers help navigation?](CHRONOS_GROUND.md#decision) | Searches consumed answers, but the entire four-worker kernel averaged about 2.5 µs/t in edited blocks. Keep native by default and compare against the lazy owner scan. | A much larger independent computation with cheaper input and validation. |
| [3. Can we remove a real search cost?](CHRONOS_BURSTS.md#populated-searches) | Yes, locally. Skipping empty POI columns inline saved median server CPU of 0.855 ms/t vs Phase 2 and 1.280 ms/t vs off in populated villages. Thirteen indexed ticks still exceeded 100 ms. Retain as a positive control, opt-in only. | Representative evidence of wider benefit without new spikes or lost work before rollout. |

## Phase 4: CLOSED_PARTIAL

The [idle guard](CHRONOS_WORKSHOP.md#idle-body-replay) omits a body. [Dispatch](CHRONOS_WORKSHOP.md#bound-dispatch-replay)
omits a bound call but keeps the wrapper visit. [Sleep](CHRONOS_WORKSHOP.md#mixed-scheduler-trial)
actually removes list visits. Empty lit regular campfires and settled
uncolored shulkers can wake in time for their original turn. [Detectors](CHRONOS_WORKSHOP.md#clocked-wakeups)
return on their clock boundary. No worker ticks a live machine.

Three dedicated JVMs at 3,456 stations saved median **0.236 ms/t** of
server CPU vs **0.102 ms/t** off/control drift with seven settings together
and zero workers. The [144-station control](CHRONOS_WORKSHOP.md#small-workshop-control)
saved 0.010 against 0.016 ms/t drift in one JVM. Neither [sleep alone](CHRONOS_WORKSHOP.md#what-does-sleep-alone-save)
nor general tail improvement was established. Revisit only if representative
slow ticks contain enough avoidable visits after wake accounting.

The [bounded lane](CHRONOS_PORTING.md#schedule-work-for-a-future-call) batches
detached inputs, cancels work and overlaps computation. [Priority](CHRONOS_WORKSHOP.md#sharing-slots-with-villager-routes)
can reclaim finished comparison slots for live work. It never delays a
remote turn. Keep zero workers as the inline comparator. One worker did
not establish general profitability. Neither two nor four justified scaling.

| Closed lead | Evidence and limit | What would have to change |
|---|---|---|
| [Sorts](CHRONOS_WORKSHOP.md#moving-sensor-decision), [routes](CHRONOS_WORKSHOP.md#whole-route-comparison), [ground](CHRONOS_WORKSHOP.md#one-table-and-one-slot) | Real sorts replaced without a repeatable win. 1,584 worker route matches replaced zero searches. Terrain tables could monopolize a slot. | Replace expensive work exactly, with lead time and cheap invalidation. |
| [Explorer previews](CHRONOS_WORKSHOP.md#preview-repeat) | At lower load one worker saved median 0.470 ms **per new map** over inline. Whole-tick savings of +0.049, −0.024 and +0.088 ms/t stayed inside drift at two maps/s. Owner plus kernel rose from 1.510 to 1.632 ms/map. Contention erased consistency. | Frequent real demand and lower total cost under load. |
| [Held maps](CHRONOS_WORKSHOP.md#held-map-survey) | Later updates benefited from inline reuse. One worker only helped prepare strips at equip and the full equip tick got slower in all three JVMs. | Repeated costly independent updates, not more equip jobs. |
| [Inactive grouping](CHRONOS_WORKSHOP.md#remembering-group-membership) | One dense inactive run saved 0.515 ms/t but the active control lost 0.214. Switching back did not eliminate the risk. | Avoid the active grouping cost even with scattered denials. |
| Hopper vacancy and selector shortcuts | Archived `chronos-qjobs0ab` on pack `baf7eeaa`: 7,019 of 7,053 empty pickups proven, all 3,520 open hopper calls still ran per window. No timing claim. Bytecode review found virtual liveness and scoreboard calls, and event-only score invalidation missed mutations. Both stay native. | An exact cheaper query that preserves live hooks and tracks every mutation. |
| [Compression](CHRONOS_WORKSHOP.md#who-writes-leveldat) | FastAsyncWorldSave already delegates the relevant disk write. One [306.55 ms autosave](CHRONOS_WORKSHOP.md#natural-autosave-profile) sampled quest and registry preparation, not proof of recurring compression cost. | Direct recurring owner measurements before the handoff. |
| Scheduled water | Reject even inline. Six observe windows at 0/1/2/4/1/0 workers disagreed on 782 of 51,456 directions. None applied. Last inline kernel took 0.0499 ms per 160 ticks vs 7.314 ms preparation including that kernel. | Exact changed-cell coverage and removal of substantial preparation, not faster dispatch. |

Water evidence: local replay `chronos-vnwv_vxz`, pack `baf7eeaa`, source
`a72e9adc` plus isolated smoke patch SHA-256
`cebe4908089455d9b9a972719f955ca0fba35fe936100f92527e86f7dc307c23`.
The archived `scores.txt` SHA-256
`b59088ff004fe7ae46553ef5b9eff46037148d46e8a0af9b47c2bff494aefcd1`
records 56, 90, 122, 150, 176 and 188 mismatches. This closeout checked
the scores and artifact identities, not a new world run. The vacancy,
selector and cooking notes summarize December 18–19 lab records.

## Phase 5: autosave trial closed, inconclusive

[Natural saves](CHRONOS_TAILS.md) did not rewrite unchanged quests on either
host. Forge rebuilt ordered ID trees every time. Reusing validated trees
passed save and restart parity, but the median reduction in the three
dedicated runs was **63.50 ms per recurring save vs 95.69 ms native
variation**. The snapshot used 18.62 ms less owner CPU at the median.
Sixteen of 81,000 measured ticks still exceeded 100 ms. No player-world
win established. Removed the patch, retained the lab and evidence.

Reopen only if a representative base shows recurring removable save work
above matched noise **and** a different mechanism reduces the mandatory
lookup or copy cost. Do not rerun this cache with different settings.

## Historical proposal for machine simulation

[Advance](CHRONOS.md#time-visibility-and-interruption) would settle only
eligible elapsed turns under the **old** inputs before any read or write,
then run each native boundary exactly once. Vanilla cooking is a hostile
contract test. Quark Foxhound and Malum rite code write progress directly.
Vapor retries depend on shared level capacity, even far away. Transformed
recipe cache hits can draw shared RNG and update use counts. Local inventory
events alone cannot protect any of these.

The [current engine](CHRONOS.md#current-engine) has since implemented
eligible intervals, shared machine families and links across dimensions.
