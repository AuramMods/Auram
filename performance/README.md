# Auram performance campaign

This is the plan for a pack-wide performance and efficiency campaign covering
the dedicated server, the singleplayer integrated server, the client tick,
rendering, and memory. It describes how benchmarks are captured, how findings
are harvested from them, how findings become GitHub issues in this repository,
and how agents pick up, fix, deploy and close those issues without a human
assigning each one.

The aim is to extract every worthwhile opportunity from each benchmark set,
not only the three largest costs. A benchmark set should feed many fixes, and a
new full benchmark should be needed once per checkpoint, not after every one or
two fixes.

## Principles

1. **Absolute units, never percentages.** Every cost is recorded as time or
   bytes per unit of work: ms per server tick, ms per client tick, ms per
   frame, bytes per tick or frame. Percentages renormalize after every fix and
   make old captures look stale. Absolute per-unit costs stay valid after
   unrelated fixes land, so one capture can feed many issues.
2. **Harvest to the noise floor.** Everything above run-to-run noise is
   recorded, then grouped. A top-10 list hides the long tail, costs spread
   thin across a mod, and the same mistake repeated in many mods.
3. **Group by root cause.** Findings are clustered into families by the kind
   of mistake (blocking chunk access, idle ticking, per-tick serialization).
   When one mechanism can fix a whole family, that is the issue, and the
   individual call sites become its sub-issues.
4. **Remove work before speeding it up.** Work that has no visible effect is
   removed first. Allocations are removed at the source rather than pooled
   (see [allocation policy](#allocation-policy)).
5. **Prove fixes one at a time, confirm them together.** Each fix is proven by
   a focused fixture that checks output is unchanged (parity) and measures the
   one change, as in [#4](https://github.com/AuramMods/Auram/issues/4). Full-pack
   benchmarks run at checkpoints after a batch of fixes and confirm each
   fix's claimed frames actually dropped.
6. **One tracker.** All campaign issues live in `AuramMods/Auram`, including
   those fixed in AuramCore or another AuramMods repository.
7. **Real operations decide.** Workers run the real build, test, push and
   release. A failure of the real operation is the signal to stop or retry.
   Nothing is skipped because of a guess made from secondary evidence.

## Targets

### Client

The reference machine is the M4 Max laptop at the player settings recorded in
[the M4 frame pacing report](../docs/AURAMBLISS_M4_FRAME_PACING.md): a
1920 × 982 framebuffer, three-chunk render distance, 64-section Voxy distance,
AuramBliss with 256³ compute lighting, and VSync with a 120 FPS cap. The laptop
is slower than a desktop with the same core counts, so meeting the targets
here should exceed them on most desktops.

| Measure | Floor (must hold) | Goal |
|---|---|---|
| 1% low FPS, every scenario | ≥ 30 | ≥ 45 |
| Average FPS, every scenario | ≥ 45 | ≥ 60 |
| p99 frame time | ≤ 33 ms | ≤ 22 ms |

CPU-side fixes carry over to every platform. A GPU-side finding on macOS,
where OpenGL runs on a translation layer, needs a Windows check before it is
treated as a general finding.

### Dedicated server

The server has 4 logical CPUs. The first priority is efficiency: less total
work, not more hardware.

| Measure | Goal |
|---|---|
| p95 MSPT, steady-state scenarios at the target player count | ≤ 25 ms |
| Ticks over 100 ms outside new-chunk generation | 0 |
| Total CPU time per tick, all threads | reduced at every checkpoint |
| Idle floor (no players, then 1 idle player) | recorded at checkpoint 0, then driven down |

Total CPU per tick matters because worldgen, lighting, LOD and IO workers
compete with the server thread for the same 4 cores. A change that moves work
off the main thread but increases total work can make a 4-core server worse.

### Memory

Allocation rate per tick (server) and per frame (client), GC pause time per
minute, and retained heap after a 60-minute soak. Values are recorded at
checkpoint 0. Allocation rate and GC pause time should fall at every
checkpoint, and retained heap must stay flat over the soak.

## Units and normalization

| Domain | Thread and root | Unit |
|---|---|---|
| Server tick | `Server thread`, under `MinecraftServer.tickServer` | ms per tick |
| Server workers | worldgen, lighting, IO, LOD workers | CPU ms per server tick, all threads |
| Client tick | `Render thread`, under `Minecraft.tick` | ms per client tick (20 per second) |
| Frame | `Render thread`, under `GameRenderer.render`, plus chunk builder threads | ms per frame |
| GPU | GL timer queries, Metal system trace | ms per frame per pass |
| Allocation | per thread | bytes per tick or frame, and MB/s |

Sampled time is samples × interval for the thread. The server tick rate is
fixed at 20 TPS while it keeps up, so server costs divide by the tick count in
the window. Client FPS is not fixed: a render fix raises FPS and makes every
other per-frame cost look larger per second. Client costs therefore divide by
the frame count recorded during the capture. CPU-cost comparisons between two
builds also run at a fixed FPS cap that both builds can hold. Throughput and
FPS captures run at the player settings.

## Scenario matrix

Each scenario is defined by a copied save, a start position, a fixed route,
fixed time of day and weather, a duration, and a discarded warm-up (at least
60 s after joining, to exclude JIT warm-up and deferred startup work).
Scenario definitions will live in `performance/scenarios/<id>.md`.

| ID | Scenario | SP client | Dedicated server |
|---|---|---|---|
| `idle` | Standing still, small loaded area | ✓ | ✓ empty, and 1 idle player |
| `explore` | Fixed flight route through ungenerated chunks | ✓ | ✓ |
| `travel` | The same route through already generated chunks | ✓ | ✓ |
| `base` | Dense base with machines, storage and farms | ✓ | ✓ |
| `combat` | Mob-dense fight | ✓ | ✓ |
| `dims` | Nether and modded dimensions | ✓ | spot check |
| `mp` | N players spread across the world | | ✓ |
| `soak` | 60 minutes or more of mixed play | ✓ | ✓ |

### Capture kinds

Each cell gets these captures, with three runs per steady-state cell (two at
minimum) so run-to-run noise is known:

| Kind | How |
|---|---|
| `cpu` | spark profiler, all threads (`--thread *`), fixed interval (4 ms, matching earlier captures). `/sparkc` on the client, `/spark` on the server. |
| `alloc` | spark allocation profiler (`--alloc`) in a separate run. It cannot share a run with `cpu`. |
| `spike` | Server: `--only-ticks-over 50`. Client: per-frame CSV with JFR over the same window. |
| `gc` | GC log for the whole run (`-Xlog:gc*:file=<path>:time,uptime,level,tags`), plus `/spark gc` and `/spark health` at the end. |
| `heap` | `/spark heapsummary` at the start and end of `soak`. |
| `frames` | Frame count and per-frame time for the capture window, and GPU pass timings where available. This is required for per-frame normalization. |

For each client scenario, record whether it is limited by the CPU or the GPU:
the share of render-thread time spent waiting on buffer swap or fences versus
doing work. CPU render fixes do not raise FPS in a scenario limited by the GPU.

### Capture gotchas

- Dynamic FPS caps a hidden or unfocused window at 5 FPS. Disable it or omit
  it for background captures.
- Server view and simulation distance must match the pack default. The
  checked-in `server_files/server.properties` uses view distance 5. The
  November 24 capture used 10.
- In singleplayer, the integrated server shares the JVM and GC with the
  client. Server allocations cause client GC pauses. SP captures record both
  the server thread and the render thread.
- On the laptop, keep the same power source and power mode, and let it cool
  between runs.
- Every capture in a checkpoint uses the same pack build. The build is part of
  the capture ID.

## Capture storage and manifest

Raw captures stay out of Git, in the existing benchmark archive:
`~/Documents/Auram Benchmarks/<YYYY-MM-DD>-checkpoint-<n>/`. Checkpoint reports
and summary tables are committed under `performance/checkpoints/`.

Capture IDs follow `b<build>-<side>-<scenario>-<kind>-r<run>`, where side is
`sp` (singleplayer), `cl` (client joined to a dedicated server) or `ds`
(dedicated server). Example: `b1491-ds-base-cpu-r2`.

Each capture has a `<id>.json` manifest next to it:

```json
{
  "id": "b1491-sp-base-cpu-r2",
  "build": 1491,
  "commit": "<pack commit>",
  "side": "sp",
  "scenario": "base",
  "kind": "cpu",
  "run": 2,
  "hardware": "<machine, CPU and GPU, memory, power source>",
  "os": "<OS and version>",
  "java": "<runtime and version>",
  "jvm_args": "<exact arguments>",
  "settings": {
    "framebuffer": "1920x982",
    "render_distance": 3,
    "simulation_distance": 5,
    "voxy_distance": 64,
    "shader": "AuramBliss, 256 compute lighting",
    "fps_cap": 120,
    "vsync": true
  },
  "save": "<save name and copy hash>",
  "route": "performance/scenarios/base.md",
  "players": 1,
  "warmup_discarded_s": 60,
  "duration_s": 300,
  "frame_count": 0,
  "tick_count": 0,
  "spark_args": "--thread * --interval 4",
  "notes": ""
}
```

## Ledger tool

`tools/perf-ledger/` (to be built) turns captures into flat tables that agents
analyze with scripts instead of reading the spark viewer.

- **Inputs:** `.sparkprofile` files (protobuf, using spark's published schema),
  JFR recordings (extending the approach in
  [`CpuSamples.java`](../tools/aurambliss-qa/CpuSamples.java)), frame CSVs,
  GC logs and manifests.
- **Mod attribution:** a map from Java package to jar, built from
  `minecraft/mods`. Frames injected by Mixin are attributed using the
  `-Dmixin.debug.export=true` output.
- **`ledger.csv`:** one row per capture, thread group, root (tick, frame or
  worker) and frame, with self and total time, per-unit cost, allocated bytes
  per unit, owning mod, and how many runs contained it.
- **Rollups:** `by-mod.csv` (cost per mod), `by-family.csv` (cost per
  root-cause family, using frame patterns in `families.yaml`) and `hooks.csv`
  (a census of listeners on hot Forge events and mixins on hot vanilla
  methods, from a small AuramCore debug command and the mixin export).
- **`diff <a> <b>`:** per-frame and per-mod deltas between two ledgers, with
  noise bands from run-to-run variance. Only changes outside the noise band
  are flagged.
- **`verify <issue>`:** reads the frames in an issue's evidence block and
  reports their before and after cost per unit. Checkpoints use it to confirm
  or reopen issues.

The tool is checked against at least one capture by comparing its totals with
the spark viewer before any agent relies on it.

## Harvest lanes

Harvest agents are read-only. They read ledgers and, when forming a
hypothesis, the source of owned mods or decompiled classes of third-party
mods. They write candidates in the [candidate format](#candidate-format) and
never file issues. One lead does the synthesis and filing, so several lanes
reporting the same root cause produce one issue.

| Lane | Scope | Unit |
|---|---|---|
| `server` | Dedicated server captures first, SP integrated server second | ms per tick, total CPU per tick, p99 tick |
| `ctick` | Client tick on the render thread | ms per client tick |
| `frame` | Frame rendering on the render thread, chunk builders, GPU | ms per frame, 1% lows |
| `alloc` | Allocation and memory on all threads | bytes per tick or frame, GC pause, retained heap |
| `config` | Mod configs, redundant mods, worker thread pools | depends on finding |
| lead | Synthesis across all lanes | n/a |

### `server`

Under `tickServer`: entities by type, block entities by type (including those
that tick while idle), random and scheduled ticks, chunk loading and waits
(`managedBlock`, `join`), worldgen on the main thread, saves, datapack
functions, mod handlers on server, level and player tick events, AI and
pathfinding, and packet encoding and sync. Workers are measured as total CPU
per tick. Spike captures are analyzed separately from steady state.

### `ctick`

Under `Minecraft.tick`: client level and entity tick, particles, sound
(including Dynamic Surroundings), mod client tick handlers, HUD state updates,
and packet handling on the main thread.

### `frame`

First classify each scenario as limited by the CPU or the GPU. Then, under
`GameRenderer.render` excluding the client tick: terrain (Embeddium render and
rebuild scheduling), Voxy, the Oculus shadow pass and AuramBliss passes, block
entity renderers, entity renderers, particle rendering, GUI and HUD overlays,
and swap and fence waits. Chunk builder threads and GPU pass timings are
included. Scenarios limited by the GPU are analyzed by pass. Scenarios limited
by the CPU are analyzed by submission, state changes, renderers and rebuild
scheduling.

### `alloc`

Allocation sites by thread and mod, in bytes per tick or frame. GC pause
frequency and duration from GC logs. What survives into the old generation
(heap summary class histograms). Growth across the soak, which indicates a
leak. Heap sizing and JVM flags, which belong to the
[JVM track](#jvm-and-gc-track).

### `config`

Performance settings in mod configs (tick rates, ranges, update intervals,
particle counts, worker thread counts), mods that duplicate each other's work,
and worker pool sizes relative to the core count: 4 cores on the server,
performance and efficiency cores on Apple Silicon. Starts from
[`docs/config-review-candidates.txt`](../docs/config-review-candidates.txt).

### Lenses

Every lane applies every lens:

1. **Threshold sweep.** Record every frame above the noise floor.
2. **Per-mod totals.** A mod costing 3 ms spread across 40 methods never
   appears in a top list, but it becomes one issue.
3. **Shared-hook fan-out.** Count the listeners on hot Forge events and the
   mixins injected into hot vanilla methods. Each is cheap, but together they
   cost a lot.
4. **Root-cause families.** Classify findings by the kind of mistake rather
   than the method. Starting families: blocking chunk access, full NBT
   serialization each tick, capability lookups that allocate, streams and
   lambdas in hot loops, `BlockPos` churn, entity area scans, syncing
   unchanged data, unneeded relighting or remeshing, per-frame copies, and
   idle ticking. Issues #1, #8, #9 and #11 were all blocking chunk access, so
   one general fix could have covered them and any others.
5. **Fixed overhead.** Cost that is the same in every scenario, starting with
   `idle`, is paid all the time.
6. **Wasted work.** Work with no visible effect: idle block entities ticking,
   recomputing unchanged values, rendering hidden things, redundant syncs.
7. **Spikes versus steady state.** p99 stalls usually have different causes
   (GC, saves, chunk joins) than averages.
8. **Redundancy, settings and contention.** Two mods doing one job, cheap
   config wins, and worker pools competing with the main threads.

### Candidate format

```yaml
id: server-017
lane: server
title: Idle Example machines tick their full recipe check every tick
frames:
  - com.example.machine.MachineBlockEntity.serverTick
  - com.example.recipe.RecipeCache.find
owner: examplemod 1.2.3 (ExampleMod-1.2.3.jar)
cost:
  base: 1.80 ms/tick
  travel: 0.40 ms/tick
alloc:
  base: 2.1 MB/tick
runs_seen: 3/3
lenses: [mod-total, waste]
family: idle-ticking
hypothesis: Every machine looks up its recipe each tick even with empty input.
fix_shape: auramcore-mixin   # auramcore-mixin | owned-mod | config | shader | jvm | remove
confidence: high             # high | medium | low
notes: ""
```

## Synthesis

The lead turns all candidates into issues:

1. **Merge and deduplicate.** Candidates naming the same frames or the same
   root call are one finding, even across lanes.
2. **Group into families.** Decide whether each family is fixed by one general
   mechanism or by separate patches.
3. **Find overlaps.** If one candidate's frames are contained in another's
   call tree, their gains do not add up and one may hide the other. Overlaps
   become `Depends on` links. Candidates without overlaps can be fixed in
   parallel from the same baseline.
4. **Choose the fix shape:** general mechanism, single patch, config change,
   shader change, JVM change, or removal.
5. **Score.** Priority = (absolute gain × time players spend in that scenario ×
   confidence) ÷ (effort × risk). The targets decide which scenarios count
   most: the question per checkpoint is which set of fixes brings the worst
   scenario under its target.
6. **File.** A candidate is filed when its gain is outside the noise band and
   it reaches 0.25 ms per tick or frame, or 1 MB/s, or belongs to a family or
   mod whose total does. Smaller items are listed inside their family or mod
   issue rather than filed separately. Rejected candidates are filed as
   closed, not-planned issues labeled `perf:rejected` with the reason, so
   later checkpoints do not re-investigate them.

The first issue list from checkpoint 0 is reviewed by a human before filing,
because it sets the whole queue.

## Tracker

All issues are in `AuramMods/Auram`. There is no project board. Labels carry
state and priority, and the issue body carries numbers and dependencies.

### Labels

| Group | Labels |
|---|---|
| Campaign | `perf` (all campaign issues); `bug` for non-performance bugs found along the way |
| Area | `area:server-tick`, `area:client-tick`, `area:render`, `area:alloc`, `area:worldgen`, `area:memory`, `area:jvm` |
| Fix location | `fix:auramcore`, `fix:owned-mod`, `fix:config`, `fix:shader`, `fix:jvm` |
| Family | `family:<name>`, for example `family:blocking-chunk` |
| Priority | `priority:high`, `priority:medium`, `priority:low` |
| Status | `status:triage`, `status:ready`, `status:claimed`, `status:merged`, `status:blocked` |
| Verification | `verify:pending`, `verify:confirmed`, `verify:no-gain`, `verify:regressed` |
| Rejected | `perf:rejected` |

### Lifecycle

```text
status:triage  ──refinement──▶  status:ready  ──worker claims──▶  status:claimed
                                                                      │
                                     fix merged in its repository     ▼
                         (parallel mode only)  status:merged  ◀───────┤
                                                    │                 │
                                     pack release   ▼                 ▼
                              closed + verify:pending  ◀──────────────┘
                                                    │
                                     checkpoint     ▼
                    verify:confirmed   or   reopened + verify:no-gain / verify:regressed

Any state can move to status:blocked with a comment saying what would unblock it.
```

### Families and sub-issues

A family that one mechanism fixes is a parent issue with GitHub sub-issues for
each call site. Only the parent receives `status:ready`, and the worker that
fixes it closes the sub-issues it covers. A family fixed by separate patches
has its sub-issues marked ready instead.

### Issue body

This extends the Evidence, Fix approach and Acceptance format of issues #1
through #11. It will become `.github/ISSUE_TEMPLATE/perf.yml`.

```markdown
## Evidence
Captures: b1491-ds-base-cpu-r1..r3, b1491-sp-base-cpu-r1..r3
Frames:
- com.example.machine.MachineBlockEntity.serverTick
Cost: base 1.80 ms/tick (3/3 runs), travel 0.40 ms/tick (3/3 runs)
Allocation: base 2.1 MB/tick
Mod: examplemod 1.2.3 (ExampleMod-1.2.3.jar)

## Fix location
AuramCore mixin | <owned AuramMods repository> | config | shader | JVM

## Fix approach
The suspected cause and the proposed change. This is a hypothesis and the
worker may choose a better fix that meets the acceptance criteria.

## Parity
The cases that must produce identical results before and after the fix.

## Fixture
How to measure the change on its own: the setup, the measurement and the
number of runs per arm.

## Expected gain and risk
Gain in absolute units per scenario. Risk and what could break.

## Depends on
#12, #15 (or "none")
```

### Definition of ready

An issue gets `status:ready` only when an agent could take it from claim to
deploy without asking a question:

- Evidence names captures, frames, absolute cost per scenario and runs seen.
- The mod, its exact version and jar, and the fix repository are named.
- The fix approach states a plausible cause confirmed against the code.
- Parity cases and a fixture recipe are written down.
- Dependencies are listed, or the body says none.

Refinement agents bring `status:triage` issues to this state, or leave a
comment with what is missing.

## Worker automation

A scheduled automation runs a worker that takes one issue from the tracker to
a deployed pack release.

### Pick

List open issues labeled `perf` and `status:ready`. Order by priority, then by
age. Skip any issue whose `Depends on` list contains an open issue. Take the
first remaining issue.

### Claim

1. Add `status:claimed`, remove `status:ready`, and post a comment
   `Claimed by <worker run ID> at <UTC time>`.
2. Re-read the issue's comments. If an earlier claim comment from another
   worker exists and is still active, delete your comment, leave the labels to
   the other worker and pick again. All agents act as the same GitHub user, so
   the claim comment is the identifier, not the assignee.
3. A claim with no comment, commit or PR activity for 12 hours is stale. A new
   worker may take it over, saying so in its claim comment.

### Fix

Run `$FullSend` on the issue. The fix goes in the repository its fix location
names:

| Problem in | Fix in | Ships through |
|---|---|---|
| Third-party mod | AuramCore mixin | `$deploy-to-modpack` from AuramCore |
| Adapt | AuramAdapt | `$deploy-to-modpack` from AuramAdapt |
| AuramMods-owned mod (Neo-Voxy, Optics Portals, Witchery, EnderIO, Thaumaturge, Imperium and others) | that repository directly | `$deploy-to-modpack` from it |
| Config | `minecraft/config`, and `server_config.conf` for the server pack | pack commit |
| AuramBliss | `minecraft/shaderpacks/AuramBliss` | pack commit |
| JVM | `instance.cfg`, `server_files/*`, launcher | pack commit or launcher release |

Each fix includes:

- Parity evidence for every case in the issue.
- A fixture benchmark with two arms (before and after) and at least two runs
  each, reported as the median of run medians.
- Allocation measured alongside CPU.
- Results in absolute units. FPS claims are not made from a fixture.

The fix PR references the issue as `Refs AuramMods/Auram#N`, not `Fixes`. A
closing keyword would close the issue when the fix merges, before it reaches
the pack.

### Deploy and close

1. Release the changed mod with `$deploy-to-modpack`, or commit the config or
   shader change to the pack.
2. Release the pack with `$release-pack`.
3. Close the issue with a comment naming the pack build, fix commit, mod
   release, parity result, fixture result, and the frames the next checkpoint
   should see drop. Add `verify:pending`.

If the worker cannot finish, it labels the issue `status:blocked`, removes
`status:claimed`, and comments with the concrete error and what would unblock
it. Completed commits and releases are kept, and the next worker resumes from
them rather than repeating them.

### Concurrency

`$deploy-to-modpack` installs jars into the live Prism instance at a fixed
path and pushes the pack. Two deploys at once would collide in that working
tree, so deploys are never concurrent.

- **Serial mode (start here).** One worker at a time runs pick, claim, fix,
  deploy and close.
- **Parallel mode.** Several workers claim and fix in parallel, each in its
  own worktree of the fix repository. They stop after the fix PR merges and
  label the issue `status:merged`. A single release train runs on its own
  schedule: it releases every repository with merged, unreleased fixes once,
  releases the pack once, and closes every included issue with the build
  number. This also avoids parallel AuramCore version bumps.

Pushes are never forced. A rejected push means another worker landed first:
fetch, rebase, rebuild and retry.

## Checkpoints

Checkpoint 0 is the baseline currently being captured. Later checkpoints run
after about 10 issues close with `verify:pending`, when the ready queue runs
low, or after any JVM change.

1. Capture the scenario matrix on the current build. At minimum, capture the
   `idle` floor and every cell that a pending issue targets.
2. Build the ledgers and diff them against the previous checkpoint.
3. Run `verify` for each `verify:pending` issue. Label it `verify:confirmed`,
   or reopen it with `verify:no-gain` or `verify:regressed` and the numbers.
4. Harvest costs that the fixes exposed and file them as `status:triage`.
5. Write `performance/checkpoints/<n>.md` with the targets table, the diff
   summary and the issues confirmed or reopened.

Later, the scenarios should be scripted with the
[`aurambliss-qa` runner](../tools/aurambliss-qa/README.md) (hidden window,
copied saves, probes) and copied-save server replays, so checkpoints can run
without a person at the keyboard.

## Allocation policy

Allocation causes GC work, and in singleplayer the integrated server's
allocations pause the client. The campaign reduces allocations at the source.
Broad object pooling is not the default:

- G1 collects short-lived objects in the young generation cheaply. The cost
  comes from the allocation rate (how often young collections run) and from
  objects that survive into the old generation.
- Pools keep objects alive. Pooled objects end up in the old generation and
  make mixed collections more expensive.
- Pools shared between the server thread, render thread and workers need
  synchronization or produce stale-state and thread-safety bugs.
- Pooling prevents escape analysis from removing short-lived allocations
  entirely.

Preferred techniques, in order:

1. Remove the work that allocates (idle ticking, unchanged recomputation,
   defensive copies such as the one fixed in #2).
2. Use packed or primitive representations: `long` block positions and
   fastutil primitive collections.
3. Reuse objects confined to one thread in hot loops, such as
   `BlockPos.MutableBlockPos` or a scratch array per thread.
4. Cache immutable results and invalidate them on change.
5. Avoid streams, lambdas capturing state, boxing, varargs and iterators in
   hot paths.
6. Use dirty flags and lazy serialization instead of rebuilding NBT or packets
   each tick.

Pooling is used only for large or expensive objects with one clear owner:
direct and native buffers, large arrays, and mesh buffers. A shared AuramCore
utility for thread-confined scratch objects can be a family fix, but each use
still needs its own parity and fixture proof.

## JVM and GC track

This track has low priority. Real code problems outweigh runtime changes, and
each experiment is one `fix:jvm` issue measured at a checkpoint rather than in
a fixture.

- **macOS clients stay on Java 17**, on the runtime currently in
  `instance.cfg`. Other Java versions have crashed in the C2 compiler on
  macOS.
- **Windows and Linux clients and the dedicated server may test Java 21 with
  generational ZGC** (`-XX:+UseZGC -XX:+ZGenerational`). Applying different
  JVM settings per platform depends on the launcher supporting it, which
  would be a launcher issue.
- **On the 4-core server, compare total CPU, not just pause times.** ZGC's
  concurrent threads use the same cores as the server thread.
- **Right-size the heap from the measured live set.** The client currently
  uses G1 with a 20 GB minimum, 32 GB maximum and `AlwaysPreTouch`. A heap much
  larger than the live set lengthens startup and can lengthen mixed
  collections.
- **Tune G1 flags** only after allocation work has lowered the rate, since the
  right settings depend on it.

## Running the analysis with multiple agents

The analysis of a checkpoint runs in stages. Stages 2 and 5 run in parallel.

| Stage | Agents | Output |
|---|---|---|
| 0. Ledger tool | 1 | `tools/perf-ledger`, checked against the spark viewer on one capture |
| 1. Intake | 1 | Manifests for every capture (missing fields listed for the user), ledgers for every capture, and a coverage matrix of scenario cells versus captures |
| 2. Harvest | 5 in parallel: `server`, `ctick`, `frame`, `alloc`, `config` | `candidates/<lane>.md` in the checkpoint's archive folder |
| 3. Verify | 1 per lane, in parallel | Every candidate's numbers re-derived from the ledger, with unsupported or misattributed candidates removed |
| 4. Synthesis | 1 (lead) | Families, overlaps, scores and draft issues for human review, then filed as `status:triage` |
| 5. Refinement | 1 per issue or small batch, in parallel | Code located, cause confirmed, fix approach, parity and fixture written, label moved to `status:ready` |

Intermediate files (ledgers, candidates, verifier notes) stay in the
checkpoint's archive folder. The tracker and the committed checkpoint report
are the durable record.

A harvest agent's brief contains:

- the lane section of this document and the [lenses](#lenses);
- the ledger and rollup paths, and the coverage matrix;
- the [candidate format](#candidate-format) and the output path;
- the rule that it is read-only: no code, config or tracker changes;
- the rule that every number must come from the ledger with its capture IDs,
  and every hypothesis must say whether it was confirmed against source.

The verifier exists because a lane agent can misread call trees,
double-count nested frames, or attribute a mixin frame to the wrong mod. It
recomputes every candidate's cost from the ledger and checks the frame
attribution.
