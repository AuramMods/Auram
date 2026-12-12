# Agent rules for the performance folder

These rules apply to any agent analyzing benchmarks, filing performance issues
or working on the performance campaign described in [README.md](README.md).

## Reading benchmark data

1. **Use perfkit for every number taken from `performance/benchmarks/`.** Run it
   as `performance/perf <command>`. Its manual is
   [tools/README.md](tools/README.md). Do not read `.sparkprofile`,
   JProfiler HTML, JFR or log files by hand, and do not write one-off parsers
   for them.
2. **Start every analysis the same way:**
   ```sh
   performance/perf inventory
   performance/perf ingest
   performance/perf report <capture>
   ```
   Then drill down with `top`, `tree --focus`, `callers`, `find`, `lineup`,
   `compare` and `timeline`.
3. **If perfkit cannot answer a question**, try `perf sql` against the index
   first. If the data is not in the index (a new file format, a field a reader
   skips), extend perfkit with a reader or command in the same change, as
   described under "Adding a format" in the manual. If you must quote a value
   perfkit cannot produce, label it unverified and say where it came from.
4. **Check what a number means before using it.** Run `perf info <source>`
   for the mode (spark `cpu` or `alloc`), unit, tick count, JProfiler filters
   (thread status, liveness, aggregation) and whether a call tree is complete.
   Never compare sources with different units or modes.
5. **Never modify capture files.** The index under
   `performance/benchmarks/.perfkit/` is a cache, and `perf ingest --force`
   rebuilds it.
6. **Put working notes** (reports, candidates, verifier notes) in an
   `analysis/` folder inside the capture folder, for example
   `performance/benchmarks/idle_capture_1/analysis/`. perfkit skips folders
   named `analysis` and hidden folders, so notes never get indexed as data.

## Reporting findings

- **Cite every number** with its source id and file, thread, unit and
  normalization, for example `#12 b1491-ds-base-cpu-r1.sparkprofile,
  Server thread, 1.80 ms/tick self (cpu)`, plus the perfkit command that
  produced it.
- **Use absolute units:** ms per tick, ms per frame, bytes per tick or frame.
  Percentages are only for orientation and never appear alone in an issue.
- **Say how many runs or sources** contained the finding.
- **Use Mojang names.** perfkit already translates SRG names in frames. Use
  `perf names` to go between SRG and Mojang names when matching code or mixin
  targets.
- **Walk generic frames up to their owner.** A hot JDK or Minecraft method is
  rarely the cause. Use `perf callers` to find the mod or tick handler that
  drives it.
- Candidates, issues and fixes follow [README.md](README.md): the candidate
  format, the issue body, the definition of ready, and phase 1's focus on
  wasted work.
- Labels, claiming, READY and STALL follow [ISSUES.md](../ISSUES.md). Agents
  never add READY.

## Git

Everything in `performance/` is tracked except `performance/benchmarks/`,
which is gitignored. Commit changes to the plan, perfkit, scenario definitions
and checkpoint reports.
