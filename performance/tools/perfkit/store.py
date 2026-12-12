"""The SQLite index: one homogenized schema for every capture format."""

import os
import re
import sqlite3
import subprocess
from pathlib import Path

SCHEMA_VERSION = 1

SCHEMA = """
CREATE TABLE IF NOT EXISTS info(key TEXT PRIMARY KEY, value TEXT);

-- One row per file found under the benchmarks root.
CREATE TABLE IF NOT EXISTS sources(
  id INTEGER PRIMARY KEY,
  path TEXT UNIQUE,          -- absolute path
  rel TEXT,                  -- path relative to the benchmarks root
  capture TEXT,              -- first folder under the root ('' for loose files)
  reader TEXT,               -- reader that parsed it (spark, jprofiler, forge-log, ...)
  kind TEXT,                 -- what it contains (cpu, alloc, hotspots, heap-classes, log, ...)
  unit TEXT,                 -- canonical unit of its main values (ms, bytes, count, samples)
  size INTEGER, mtime REAL, ingested_at REAL,
  status TEXT,               -- ok | error | ignored | unsupported
  error TEXT
);

-- Free-form metadata per source (platform, JVM args, duration, ticks, ...).
CREATE TABLE IF NOT EXISTS meta(source_id INTEGER, key TEXT, value TEXT);

-- Per-thread totals (spark) or thread state shares (JProfiler thread history).
CREATE TABLE IF NOT EXISTS threads(
  source_id INTEGER, thread TEXT, total REAL, unit TEXT,
  runnable REAL, waiting REAL, blocked REAL, net_io REAL, extra TEXT);

-- Call trees from any profiler. total is inclusive, self is exclusive.
-- windows: float32 array of inclusive totals per time window (spark only).
CREATE TABLE IF NOT EXISTS nodes(
  source_id INTEGER, thread TEXT, id INTEGER, parent INTEGER, depth INTEGER,
  frame TEXT, line INTEGER, self REAL, total REAL, count REAL, windows BLOB);

-- Flat per-method aggregates (hot spots). total is deduplicated for recursion.
CREATE TABLE IF NOT EXISTS frames(
  source_id INTEGER, thread TEXT, frame TEXT, class TEXT, method TEXT, mod TEXT,
  mixin INTEGER, self REAL, total REAL, count REAL, unit TEXT, origin TEXT);

-- spark per-minute window statistics.
CREATE TABLE IF NOT EXISTS windows(
  source_id INTEGER, start_ms INTEGER, end_ms INTEGER, ticks INTEGER, tps REAL,
  mspt_median REAL, mspt_max REAL, cpu_process REAL, cpu_system REAL,
  players INTEGER, entities INTEGER, tile_entities INTEGER, chunks INTEGER);
CREATE TABLE IF NOT EXISTS thread_windows(source_id INTEGER, thread TEXT, start_ms INTEGER, value REAL);

-- Heap views: classes, packages, recorded objects, biggest objects, spark heap summaries.
CREATE TABLE IF NOT EXISTS heap(
  source_id INTEGER, view TEXT, name TEXT, mod TEXT, instances REAL, bytes REAL, pct REAL, classes INTEGER);

-- Lock contention / waits (JProfiler monitor history, JFR monitor events).
CREATE TABLE IF NOT EXISTS monitors(
  source_id INTEGER, jvm_ms REAL, wall_ms INTEGER, duration_ms REAL, type TEXT,
  monitor_id TEXT, monitor_class TEXT, mod TEXT, waiting_thread TEXT, owning_thread TEXT);

-- Thread dumps: one row per thread per dump.
CREATE TABLE IF NOT EXISTS dumps(
  source_id INTEGER, dump TEXT, thread_group TEXT, thread TEXT, state TEXT, top_frame TEXT, stack TEXT);

-- Log records (Forge/vanilla logs). norm groups repeated messages.
CREATE TABLE IF NOT EXISTS log(
  source_id INTEGER, line INTEGER, ts_ms INTEGER, thread TEXT, level TEXT, logger TEXT,
  mod TEXT, tag TEXT, message TEXT, norm TEXT, detail_lines INTEGER, detail TEXT);

-- GC events (unified JVM GC logs, JFR).
CREATE TABLE IF NOT EXISTS gc(
  source_id INTEGER, ts_ms INTEGER, uptime_s REAL, gc_id INTEGER, kind TEXT, cause TEXT,
  before_mb REAL, after_mb REAL, heap_mb REAL, pause_ms REAL);

-- Class/package prefix -> mod id. origin: spark (exact class), jar, builtin.
CREATE TABLE IF NOT EXISTS modmap(prefix TEXT PRIMARY KEY, mod TEXT, origin TEXT);

-- Forge SRG member name -> Mojang name (from Prism's MCP config + client mappings).
CREATE TABLE IF NOT EXISTS names(srg TEXT PRIMARY KEY, name TEXT);

-- Generic tables (CSV, JSON arrays) and raw rows from unrecognized table exports.
CREATE TABLE IF NOT EXISTS table_rows(source_id INTEGER, row INTEGER, data TEXT);
CREATE TABLE IF NOT EXISTS table_columns(
  source_id INTEGER, col TEXT, n INTEGER, numeric INTEGER, min REAL, p50 REAL, p95 REAL,
  p99 REAL, max REAL, mean REAL, sample TEXT);

-- Generic text lines for files no reader understands in detail (searchable by find).
CREATE TABLE IF NOT EXISTS text_lines(source_id INTEGER, line INTEGER, text TEXT);

CREATE INDEX IF NOT EXISTS ix_meta ON meta(source_id, key);
CREATE INDEX IF NOT EXISTS ix_nodes ON nodes(source_id, thread, id);
CREATE INDEX IF NOT EXISTS ix_nodes_frame ON nodes(source_id, frame);
CREATE INDEX IF NOT EXISTS ix_frames ON frames(source_id, thread);
CREATE INDEX IF NOT EXISTS ix_frames_frame ON frames(frame);
CREATE INDEX IF NOT EXISTS ix_frames_mod ON frames(mod);
CREATE INDEX IF NOT EXISTS ix_heap ON heap(source_id, view);
CREATE INDEX IF NOT EXISTS ix_log ON log(source_id, ts_ms);
CREATE INDEX IF NOT EXISTS ix_log_norm ON log(source_id, norm);
"""

DATA_TABLES = ["meta", "threads", "nodes", "frames", "windows", "thread_windows", "heap", "monitors",
               "dumps", "log", "gc", "table_rows", "table_columns", "text_lines"]


def _regexp(pattern, value):
    if value is None:
        return False
    try:
        return re.search(pattern, value, re.I) is not None
    except re.error:
        return pattern.lower() in value.lower()


def connect(db_path):
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(str(db_path))
    con.row_factory = sqlite3.Row
    con.create_function("REGEXP", 2, _regexp, deterministic=True)
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA synchronous=NORMAL")
    con.executescript(SCHEMA)
    con.execute("INSERT OR IGNORE INTO info(key, value) VALUES('schema_version', ?)", (str(SCHEMA_VERSION),))
    return con


def clear_source(con, source_id):
    for t in DATA_TABLES:
        con.execute(f"DELETE FROM {t} WHERE source_id=?", (source_id,))


def put_meta(con, source_id, items):
    rows = []
    for k, v in items.items():
        if v is None:
            continue
        rows.append((source_id, k, v if isinstance(v, str) else str(v)))
    con.executemany("INSERT INTO meta(source_id, key, value) VALUES(?,?,?)", rows)


def get_meta(con, source_id):
    return {r["key"]: r["value"] for r in con.execute("SELECT key, value FROM meta WHERE source_id=?", (source_id,))}


# ---------------------------------------------------------------------------
# Locating the benchmarks folder. performance/benchmarks is gitignored, so a
# linked worktree usually has no copy; fall back to the main worktree's.

TOOLS_DIR = Path(__file__).resolve().parent.parent          # performance/tools
PERF_DIR = TOOLS_DIR.parent                                 # performance
CHECKOUT = PERF_DIR.parent                                  # repository checkout


def _main_worktree():
    try:
        out = subprocess.run(["git", "-C", str(CHECKOUT), "worktree", "list", "--porcelain"],
                             capture_output=True, text=True, timeout=10).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    for line in out.splitlines():
        if line.startswith("worktree "):
            return Path(line[len("worktree "):])
    return None


def candidate_roots():
    roots = []
    env = os.environ.get("AURAM_BENCHMARKS")
    if env:
        roots.append(Path(env).expanduser())
    roots.append(PERF_DIR / "benchmarks")
    main = _main_worktree()
    if main:
        roots.append(main / "performance" / "benchmarks")
    return roots


def resolve_root(explicit=None):
    if explicit:
        p = Path(explicit).expanduser().resolve()
        if not p.is_dir():
            raise SystemExit(f"benchmarks root {p} is not a directory")
        return p
    tried = []
    for p in candidate_roots():
        tried.append(str(p))
        if p.is_dir():
            return p.resolve()
    raise SystemExit("no benchmarks folder found; tried:\n  " + "\n  ".join(tried) +
                     "\nPass --root DIR or set AURAM_BENCHMARKS.")


def default_db(root):
    return Path(root) / ".perfkit" / "index.sqlite"


def minecraft_version(root):
    """Minecraft version from the owning checkout's mmc-pack.json (default 1.20.1)."""
    import json
    p = Path(root).resolve()
    for cand in (p.parent.parent / "mmc-pack.json", CHECKOUT / "mmc-pack.json"):
        try:
            for comp in json.loads(cand.read_text()).get("components", []):
                if comp.get("uid") == "net.minecraft":
                    return comp.get("version")
        except (OSError, ValueError):
            continue
    return "1.20.1"


def mods_dir_for(root):
    """minecraft/mods of the checkout that owns this benchmarks root."""
    p = Path(root).resolve()
    if p.name == "benchmarks" and p.parent.name == "performance":
        cand = p.parent.parent / "minecraft" / "mods"
        if cand.is_dir():
            return cand
    cand = CHECKOUT / "minecraft" / "mods"
    return cand if cand.is_dir() else None
