# perfkit

perfkit reads every capture in `performance/benchmarks/` into one SQLite index
and answers questions about it from the command line. It exists so agents get
the same numbers from the same files every time, without opening a profiler UI
or writing a one-off parser.

**Agents must use perfkit for every number they take from
`performance/benchmarks/`.** See [the agent rules](../AGENTS.md).

It needs Python 3.10 or newer and nothing else. JFR files additionally need the
JDK's `jfr` tool.

## AuramBench runs

Point `--root` at one run (for a matrix, one `condition-N-rM` directory). Each `take-N` is a capture. Use the actual source numbers from the report in place of `CLIENT` and `SERVER`:

```sh
performance/perf inventory --root "$RUN"
performance/perf ingest --root "$RUN"
performance/perf report take-1 --root "$RUN"
performance/perf info "$CLIENT" --root "$RUN"
performance/perf info "$SERVER" --root "$RUN"
performance/perf top "$CLIENT" --thread 'Render thread' --per frame --root "$RUN"
performance/perf top "$SERVER" --thread 'Server thread' --per tick --root "$RUN"
performance/perf timeline --capture take-1 --bucket 1 --root "$RUN"
```

The `aurambench` reader indexes one-second buckets for `frames.csv`, `ticks.csv` and `flow.csv` next to `window.json`. Frame costs use renderer starts, never generated swaps. A Spark profile gets the trace denominator only when its creator, side and exact window comment match. Check `normalizer_source` in `info`. CPU and allocation captures have different units. See the [runner guide](../../tools/aurambench/README.md) for timing, profiles and comparison rules.

## Quick start

```sh
performance/perf inventory              # what is there, what reads it, what is indexed
performance/perf ingest                 # parse new or changed files (incremental)
performance/perf report idle_capture_1  # markdown overview of one capture folder
performance/perf top 3 --thread '^Server thread$'
```

`performance/perf` is a shell launcher for `python3 performance/tools/perf.py`.
Every command takes `--help`.

## Where data lives

- **Captures:** `performance/benchmarks/<capture>/...`. The folder is
  gitignored. One subfolder per capture session (for example
  `idle_capture_1/`); its name becomes the `capture` column.
- **Linked worktrees:** a worktree has no copy of the gitignored folder, so
  perfkit falls back to the main worktree's `performance/benchmarks`. Override
  with `--root DIR` or `AURAM_BENCHMARKS=DIR`.
- **Index:** `<root>/.perfkit/index.sqlite`, inside the gitignored folder.
  Override with `--db FILE`. It is a cache: delete it or run
  `perf ingest --force` to rebuild.
- **Notes:** folders named `analysis` and hidden folders are skipped, so
  agents can keep reports and candidate lists next to the captures.
- perfkit never modifies capture files.

## What it reads

| Reader | Files | What lands in the index |
|---|---|---|
| `spark` | `*.sparkprofile` (CPU or allocation mode) | metadata (platform, JVM args, GC, TPS/MSPT, heap), per-thread totals, the full call tree with per-minute values, per-frame totals, per-minute window stats (TPS, MSPT, CPU, entities, chunks), spark's class → mod attribution |
| `spark-heap` | `*.sparkheap` | heap summary rows |
| `jprofiler` | HTML exports of any JProfiler view | Hot Spots and Allocation Hot Spots → frames; Call Tree, Allocation Call Tree and Heap Walker Allocations → call trees; All Objects, Recorded Objects and Heap Walker Classes → heap rows; Biggest Objects → heap rows (retained); Monitor History → monitor waits; Thread Dumps → stacks per thread; Thread History → seconds runnable, waiting, blocked and in network I/O per thread. Any other view → raw rows. |
| `jfr` | `*.jfr` | execution or allocation samples → call trees, GC events, monitor-enter events; allocation samples also → `alloc-sites` heap rows (allocated class per allocating frame and thread) |
| `gc-log` | unified JVM GC logs (`-Xlog:gc*:file=...`) | one row per collection: kind, cause, heap before and after, pause |
| `forge-log` | `latest.log`, `debug.log`, vanilla server logs, `.log.gz` | one row per record: time, thread, level, logger, owning mod, tag, normalized message, attached stack trace |
| `csv` | `*.csv`, `*.tsv` | rows, plus per-column min, p50, p95, p99, max and mean. Frame-time CSVs therefore give percentiles directly. A first line containing a number is treated as data or a version stamp, not as headers. |
| `json` | `*.json`, `*.jsonl` | arrays of objects → rows with column stats; scalar fields → metadata |
| `text` | any other UTF-8 text | lines, searchable with `find` |

Images, `.DS_Store` files and archives are skipped. Unrecognized binary files
show as `unsupported` in `inventory`.

Two exports with identical data are detected by fingerprint (for JProfiler, the
data section only, since re-exports differ only in their export time).
`inventory` marks them `identical to #N`, and cross-source commands count them
once.

### Names and mods

- **Mojang names:** Forge runs with SRG member names (`MinecraftServer.m_5703_`).
  During ingest perfkit joins Prism's MCP config with Mojang's client mappings
  and rewrites frames to Mojang names (`MinecraftServer.tickChildren`), which
  match the source of AuramCore and the forks. `perf names m_5703_` or
  `perf names tickChildren` translates either way.
- **Mod attribution** uses spark's class → mod map, then a scan of
  `minecraft/mods/*.jar` (package → mod id from `mods.toml`), then built-in
  prefixes (`jdk`, `minecraft`, `forge`, `lwjgl`, `mixin`, `fastutil`, and so on).
  Frames injected by Mixin keep the target class's mod and are marked
  `[mixin]` in `top`. Their handler name usually names the owning mod
  (`redirect$abc000$somemod$onTick`). `perf modmap --lookup <class>`
  shows how a class resolves.

## Units

Every source has one canonical unit, shown by `inventory` and `info`:

| Unit | Meaning |
|---|---|
| `ms` | sampled time in milliseconds (spark CPU mode, JProfiler CPU views) |
| `bytes` | allocated bytes (spark allocation mode, JProfiler allocation views), or retained/shallow bytes in heap views |
| `samples` | JFR execution samples |
| `count` | instances, events, records |

**Normalization.** `--per auto` (the default) divides by the source's tick
count when it has one (spark sources), giving ms/tick or bytes/tick.
`--per sec` and `--per min` divide by the capture duration, and `--per total`
shows raw totals. JProfiler exports have no tick count or recording length, so
their values are totals since the recording started.

### Things that change the meaning of a number

- **spark CPU vs allocation mode.** A spark profile is one or the other.
  `kind` is `cpu` or `alloc`. Never compare across them.
- **Sampled time is not wall time.** Spark's async engine samples CPU time.
  Idle and parked threads mostly do not appear.
- **Integrated server.** A singleplayer profile contains both the
  `Render thread` and the `Server thread` in one JVM (`process =
  client+integrated-server`). Server allocations trigger the client's GC.
- **JProfiler filters.** `info` shows the view's settings, such as thread status
  (for example "Runnable" only), liveness mode (live objects vs all) and
  aggregation level. Exports contain only the rows that were visible or
  expanded. A call tree with collapsed nodes has `tree_complete = 0`, and its
  self times are partial.
- **Heap views.** Classes and packages views are a snapshot of what is on the
  heap. Biggest Objects shows retained sizes, which overlap, so never sum them.
- **JFR `alloc-sites` rows.** `perf heap SOURCE --view alloc-sites` lists the
  allocated class for each allocating frame and thread, named
  `class <- frame (thread)`. `instances` is the number of allocation samples and
  `bytes` is their summed weight, JFR's estimate of the bytes allocated. They are
  totals for the recording, not object counts, and not a heap snapshot.
- **Monitor History.** `Waiting` is usually an idle worker waiting for work.
  `Blocked` is lock contention.
- **Log timestamps** are the capturing machine's local time. spark times are
  epoch milliseconds. `timeline` shows both in local time.

## Commands

All commands accept `-n/--limit N`, `-f/--format text|csv|json|md`,
`--root DIR` and `--db FILE`. A source can be given by id (`3` or `#3`), by
path, or by a unique part of its relative path (`client_sp`).

### Orientation

| Command | Purpose |
|---|---|
| `inventory` | Every file under the root: id, capture, reader, kind, index state (`new`, `stale`, `ok`, `error`), a one-line summary, duplicates |
| `ingest [--force] [--only TEXT]` | Parse new or changed files. Incremental by size, mtime and reader version. Errors are recorded per file and do not stop the run. |
| `report [CAPTURE] [--out FILE]` | Markdown overview: sources, then for each source its threads, top frames (all threads, `Server thread`, `Render thread`), mods, heap, monitors, dumps, log spam, and finally the cross-source line-up. Start here. |
| `info SOURCE [--full]` | All metadata (JVM args, GC counts, TPS/MSPT, platform, view settings), spark per-minute windows, and column stats for tables |

### Drilling into one source

| Command | Purpose |
|---|---|
| `threads SOURCE [--thread RX]` | Per-thread totals (spark, JFR), or runnable/waiting/blocked seconds (JProfiler thread history) |
| `top SOURCE [--thread RX] [--by self\|total] [--group frame\|class\|package\|mod\|thread] [--grep RX] [--exclude RX] [--mod RX]` | Hottest frames or groups. Self is exclusive cost. Total is inclusive, with recursion deduplicated. |
| `tree SOURCE [--thread RX] [--focus RX] [--depth N] [--min-pct P]` | Call tree. `--focus` merges every occurrence of a frame into one subtree, answering "what does this method spend its cost on, wherever it is called from". Single-child chains collapse to `…N frames…` unless `--no-collapse` is given. |
| `callers SOURCE --frame RX [--thread RX] [--depth N]` | Inverted tree: every path that leads to the frame, with cost. Use it to find which mod or tick handler drives a hot JDK or Minecraft method. |
| `heap SOURCE [--view RX] [--grep RX] [--by bytes\|instances] [--group name\|package\|mod]` | Heap rows with mod attribution |
| `monitors SOURCE [--group class\|waiting\|owning\|pair\|mod]` | Lock waits: events, total, average and max duration |
| `dumps SOURCE [--thread RX] [--state RX] [--group stack\|top\|thread]` | Identical thread-dump stacks grouped and counted |
| `log SOURCE` | Records per level, most repeated messages (numbers normalized), loggers by WARN/ERROR, tagged events (`cant-keep-up`, `exception`, `oom`, `slow`, `watchdog`) |
| `log SOURCE --grep RX [--level RX] [--tag RX]` | Matching records with time, thread and logger |
| `table SOURCE [--grep RX]` | Column stats and rows of a CSV, JSON or unrecognized table |

### Across sources

| Command | Purpose |
|---|---|
| `find PATTERN [--capture C]` | Searches threads, frames from every profiler, heap rows, monitor waits, thread dumps, logs, the mod map, raw rows and text lines. This is the "everything we know about X" query: run it with a class, method, mod id or thread name. |
| `mods [SOURCE...] [--capture C] [--thread RX]` | Self cost per mod, sources side by side, normalized |
| `lineup [--capture C] [--group mod\|class\|package] [--thread RX]` | Each mod (or class or package) ranked by its share of CPU, allocation, heap bytes, monitor wait time and WARN/ERROR log lines, averaged over the sources that have that dimension. Shows where several kinds of evidence point at the same owner. A triage ordering, not a cost. |
| `compare A B [--group ...] [--thread RX] [--per auto\|tick\|sec\|share] [--min D]` | Per-key difference between two sources of the same unit: before/after a fix, scenario vs scenario, SP vs dedicated server |
| `timeline [SOURCE...] [--capture C] [--bucket SECONDS] [--thread RX] [--events]` | Puts spark per-minute TPS, MSPT, CPU, entities and chunks, per-thread cost per window, log WARN/ERROR and tag counts, GC pauses and monitor waits into wall-clock buckets. `--events` lists the notable log lines. Use it to tie a spike to what happened at that moment. |

### Raw access

| Command | Purpose |
|---|---|
| `export SOURCE --what folded [--thread RX] [--out FILE]` | Folded stacks (`thread;frame;frame value`, with µs for ms sources and bytes for allocation sources) for flame-graph tools, `grep`, or diffing |
| `export SOURCE --what frames\|nodes\|heap\|log\|monitors\|dumps\|threads\|windows` | Any table for one source as CSV (or `-f json`) |
| `sql "SELECT ..."` | Read-only SQL against the index. `REGEXP` is available. |
| `schema` | The index schema |
| `names [TERM...] [--rebuild]` | SRG ↔ Mojang name lookup |
| `modmap [--rebuild] [--lookup CLASS...]` | Mod map status, rebuild it after the mods folder changes, or resolve classes |

## Recipes

**Fixed cost of the pack while idle (server thread).**

```sh
perf top client_sp --thread '^Server thread$' -n 50
perf tree client_sp --thread '^Server thread$' --depth 10 --min-pct 1
```

**Who drives a hot generic method.** JDK and Minecraft frames are rarely the
real cause. Walk up to the mod:

```sh
perf callers client_sp --frame 'HashMap.resize' --depth 6
```

**Everything about one mod or class across all files.**

```sh
perf find dynamicsurroundings
perf top client_sp --mod dynamicsurroundings --by total
```

**Rate audit: is this work done more often than it needs to be?** Get the
per-tick cost, then check how it is distributed over time and threads:

```sh
perf tree client_sp --focus 'SomeMod.*tick' --depth 6
perf timeline --capture idle_capture_1 --thread 'Render thread'
```

Then read the mod's source to see how often the result can change.

**Before and after a fix.** Capture the same scenario on both builds:

```sh
perf compare b1491-sp-base-cpu-r1 b1495-sp-base-cpu-r1 --group frame --min 0.01
perf compare b1491-sp-base-cpu-r1 b1495-sp-base-cpu-r1 --group mod
```

**Frame-time percentiles from a probe CSV.**

```sh
perf table frames.csv     # p50/p95/p99/max per numeric column
```

**Ad-hoc questions.**

```sh
perf sql "SELECT mod, SUM(self) FROM frames WHERE source_id=3 AND thread='Server thread' GROUP BY mod ORDER BY 2 DESC LIMIT 20"
perf sql "SELECT norm, COUNT(*) FROM log WHERE source_id=72 GROUP BY norm ORDER BY 2 DESC LIMIT 20"
```

## Index tables

`perf schema` prints the full schema. The main tables:

| Table | One row per |
|---|---|
| `sources` | file (path, capture, reader, kind, unit, status) |
| `meta` | metadata key per source |
| `threads` | thread per source (totals or thread-state seconds) |
| `nodes` | call-tree node (thread, parent, depth, frame, self, total, per-minute values) |
| `frames` | frame per thread per source (self, total, count, mod, mixin flag, origin) |
| `windows`, `thread_windows` | spark minute window; thread value per window |
| `heap` | class, package or object row in a heap view |
| `monitors` | monitor wait event |
| `dumps` | thread per thread dump |
| `log` | log record |
| `gc` | GC event |
| `modmap`, `names` | class/package → mod; SRG → Mojang name |
| `table_rows`, `table_columns`, `text_lines` | generic data |

## Adding a format

When a new capture type appears that perfkit does not read, or reads only as
text, add a reader instead of parsing it by hand in an analysis:

1. Create `perfkit/readers/<name>.py` with a class that has `name`, `version`,
   `sniff(path, head) -> bool` (head is the first 64 KiB) and
   `ingest(ctx, source_id, path) -> {"kind": ..., "unit": ...}`.
2. Write into the existing tables. Use `nodes` and `frames` for anything
   shaped like a profile, `heap` for object counts and sizes, `monitors`,
   `gc` and `log` for events, `table_rows` for the rest. Attribute classes
   with `ctx.resolver().mod(cls)` and translate SRG names with `ctx.deobf(text)`.
   Store facts that change interpretation (units, filters, duration, tick
   count) with `store.put_meta`.
3. Register it in `perfkit/readers/__init__.py` before the generic readers.
   Bump `version` whenever its output changes, so `ingest` re-reads files.
4. Run `perf ingest` and check the new source with `info`, `top` or `table`
   before relying on it.

## Limits

- `.sparkprofile` files are decoded from spark's protobuf schema (verified
  against spark 1.10.53). If a future spark version moves fields, `info` will
  show missing metadata.
- JFR import shells out to `jfr print --json` and holds the result in memory.
  Very long recordings should be exported for a window of interest first.
- JProfiler exports only contain what was visible in the view at export time.
  Expand the nodes you care about before exporting, or export Hot Spots and
  Call Tree views separately.
- Vanilla server logs carry only a time of day. The date is taken from the
  file's modification time.
