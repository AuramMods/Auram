"""perf: command-line access to the benchmark index. Run `perf --help`."""

import argparse
import io
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from . import VERSION, ingest as ingest_mod, modmap, query, readers, store
from .query import Src, factor, vfmt
from .util import BYTES, MS, emit, fmt, human_bytes, local_time, pct, rx, short_frame


# ---------------------------------------------------------------------------
# helpers

def open_index(args):
    root = store.resolve_root(args.root)
    db = Path(args.db) if args.db else store.default_db(root)
    con = store.connect(db)
    return con, root


def out(args, rows, cols, title=None, note=None):
    emit(rows, cols, args.format, title=title, note=note)


def headline(src):
    m = src.meta
    r = src.reader
    if r == "spark":
        dur = float(m.get("duration_ms") or 0) / 60000
        return (f"{m.get('mode')} {dur:.1f} min, {m.get('ticks')} ticks, process={m.get('process')}, "
                f"platform={m.get('platform')}")
    if r == "jprofiler":
        bits = [m.get("view")]
        for k in ("setting:aggregation level", "setting:thread status", "setting:liveness mode"):
            if m.get(k):
                bits.append(m[k])
        if m.get("jvm_time_s"):
            bits.append(f"JVM time {float(m['jvm_time_s']) / 60:.1f} min")
        return "; ".join(b for b in bits if b)
    if r == "forge-log":
        dur = float(m.get("duration_ms") or 0) / 60000
        return f"{m.get('records')} records over {dur:.1f} min"
    if r == "gc-log":
        return f"{m.get('events')} GC events"
    if r == "jfr":
        return f"{m.get('mode')} ({m.get('unit')})"
    if r in ("csv", "json"):
        return f"{m.get('rows', '')} rows"
    if r == "text":
        return f"{m.get('lines')} lines"
    if r == "spark-heap":
        return "heap summary"
    return ""


def per_args(p):
    p.add_argument("--per", default="auto", choices=["auto", "frame", "tick", "sec", "min", "total"],
                   help="normalize totals (auto = per tick when the source has a tick count)")


def mod_of(con):
    res = modmap.Resolver(con)
    return lambda frame: res.mod(modmap.split_frame(frame)[0])


# ---------------------------------------------------------------------------
# inventory / ingest / info

def cmd_inventory(args):
    con, root = open_index(args)
    rows = []
    ignored = Counter()
    dup = query.duplicates(con)
    for path in ingest_mod.walk(root):
        rel = str(path.relative_to(root))
        st = path.stat()
        row = con.execute("SELECT * FROM sources WHERE path=?", (str(path),)).fetchone()
        picked = None if row else readers.pick(path)[0]
        if (row and row["status"] == "ignored") or (picked is not None and picked.name == "ignore"):
            ignored[path.suffix.lower() or path.name] += 1
            continue
        if row:
            stale = row["size"] != st.st_size or abs((row["mtime"] or 0) - st.st_mtime) > 1e-6
            state = "stale" if stale else row["status"]
            src = Src(con, row) if row["status"] == "ok" else None
            rows.append({"id": row["id"], "capture": row["capture"], "file": rel, "size": human_bytes(st.st_size),
                         "reader": row["reader"], "kind": row["kind"], "state": state,
                         "about": (f"identical to #{dup[row['id']]}; " if row["id"] in dup else "")
                         + (headline(src) if src else (row["error"] or ""))})
        else:
            rows.append({"id": "", "capture": ingest_mod.capture_of(root, path), "file": rel,
                         "size": human_bytes(st.st_size), "reader": picked.name if picked else "?", "kind": "",
                         "state": "new" if picked else "unsupported", "about": ""})
    note = f"root: {root}"
    if ignored:
        note += "\nignored: " + ", ".join(f"{k} x{v}" for k, v in ignored.most_common())
    pending = sum(1 for r in rows if r["state"] in ("new", "stale"))
    if pending:
        note += f"\n{pending} file(s) not indexed yet: run `perf ingest`"
    out(args, rows, [("id", "id"), ("capture", "capture"), ("file", "file"), ("size", "size"),
                     ("reader", "reader"), ("kind", "kind"), ("state", "state"), ("about", "about")],
        title="Benchmark files", note=note)


def cmd_ingest(args):
    con, root = open_index(args)
    print(f"indexing {root}", file=sys.stderr)
    results, gone = ingest_mod.ingest(con, root, force=args.force, only=args.only)
    done = [r for r in results if r[2] != "ignored"]
    errs = [r for r in results if r[2] == "error"]
    print(f"{len(done)} file(s) (re)indexed, {len(errs)} error(s), {len(gone)} removed. "
          f"index: {store.default_db(root) if not args.db else args.db}", file=sys.stderr)
    if errs:
        sys.exit(1)


def cmd_info(args):
    con, _ = open_index(args)
    src = query.source(con, args.source)
    rows = []
    for k, v in sorted(src.meta.items()):
        if not args.full and (k.startswith("extra:") or k in ("mods_json", "windows", "summary")
                              or k.startswith("server_config:")):
            v = f"<{len(v)} chars; --full to show>"
        elif not args.full and len(v) > 220:
            v = v[:220] + "…"
        if k.endswith("_ms") and k not in ("duration_ms",) and v.isdigit() and len(v) >= 12:
            v = f"{v} ({local_time(int(v))})"
        rows.append({"key": k, "value": v})
    print(f"{src.label()}  reader={src.reader} kind={src.kind} unit={src.unit} capture={src.capture}")
    out(args, rows, [("key", "key"), ("value", "value")], title="Metadata")
    w = con.execute("SELECT * FROM windows WHERE source_id=? ORDER BY start_ms", (src.id,)).fetchall()
    if w:
        out(args, [dict(r) | {"start": local_time(r["start_ms"])} for r in w],
            [("start", "window start"), ("ticks", "ticks"), ("tps", "tps"), ("mspt_median", "mspt med"),
             ("mspt_max", "mspt max"), ("cpu_process", "cpu proc"), ("cpu_system", "cpu sys"),
             ("entities", "entities"), ("tile_entities", "tile ents"), ("chunks", "chunks"), ("players", "players")],
            title="Per-minute windows (spark)")
    cols = con.execute("SELECT * FROM table_columns WHERE source_id=?", (src.id,)).fetchall()
    if cols:
        out(args, [dict(r) for r in cols], [("col", "column"), ("n", "n"), ("numeric", "numeric"), ("min", "min"),
                                            ("p50", "p50"), ("p95", "p95"), ("p99", "p99"), ("max", "max"),
                                            ("mean", "mean"), ("sample", "sample")], title="Columns")


# ---------------------------------------------------------------------------
# threads / top / tree / callers

def rows_threads(con, src, thread_rx=None, per="auto", limit=40):
    sql, a = query.thread_filter_sql(thread_rx)
    rs = con.execute(f"SELECT * FROM threads WHERE source_id=?{sql} ORDER BY total DESC", [src.id] + a).fetchall()
    if rs and rs[0]["runnable"] is not None:
        rows = [{"thread": r["thread"], "total": r["total"], "runnable": r["runnable"], "waiting": r["waiting"],
                 "blocked": r["blocked"], "net_io": r["net_io"],
                 "runnable_pct": pct(r["runnable"], r["total"]), "blocked_pct": pct(r["blocked"], r["total"])}
                for r in rs]
        rows.sort(key=lambda r: -(r["runnable"] or 0))
        u = rs[0]["unit"]
        f = lambda v, r=None: "" if v is None else f"{v:,.1f} {u}"
        cols = [("thread", "thread"), ("runnable", "runnable", f), ("runnable_pct", "run%"),
                ("waiting", "waiting", f), ("blocked", "blocked", f), ("blocked_pct", "blocked%"),
                ("net_io", "net I/O", f)]
        return rows[:limit], cols, "Thread states (JProfiler thread history; sorted by runnable time)"
    mult, suffix = factor(src, per)
    grand = sum(r["total"] or 0 for r in rs)
    rows = [{"thread": r["thread"], "value": (r["total"] or 0) * mult, "share": pct(r["total"], grand)} for r in rs]
    cols = [("thread", "thread"), ("value", src.unit + suffix, vfmt(src.unit, suffix)), ("share", "share of all")]
    return rows[:limit], cols, f"Threads by {query.UNIT_NAMES.get(src.unit, src.unit)}"


def cmd_threads(args):
    con, _ = open_index(args)
    src = query.source(con, args.source)
    rows, cols, title = rows_threads(con, src, args.thread, args.per, args.limit)
    out(args, rows, cols, title=f"{title} - {src.label()}")


GROUP_EXPR = {"frame": "frame", "class": "class", "mod": "mod", "thread": "thread",
              "package": "CASE WHEN instr(class,'.')>0 THEN rtrim(rtrim(class, replace(class,'.','')),'.') ELSE class END"}


def rows_top(con, src, thread=None, by="self", group="frame", grep=None, exclude=None, mod=None, per="auto",
             limit=30):
    expr = GROUP_EXPR[group]
    where = ["source_id=?"]
    a = [src.id]
    if thread:
        where.append("thread REGEXP ?")
        a.append(thread)
    if grep:
        where.append("(frame REGEXP ? OR mod REGEXP ?)")
        a += [grep, grep]
    if exclude:
        where.append("NOT (frame REGEXP ? OR mod REGEXP ?)")
        a += [exclude, exclude]
    if mod:
        where.append("mod REGEXP ?")
        a.append(mod)
    if group != "frame" and by == "total":
        by = "self"
    order = "s" if by == "self" else "t"
    q = (f"SELECT {expr} AS k, MIN(mod) AS mod, SUM(self) AS s, SUM(total) AS t, SUM(count) AS c, "
         f"COUNT(DISTINCT thread) AS th, MAX(mixin) AS mx FROM frames WHERE {' AND '.join(where)} "
         f"GROUP BY k ORDER BY {order} DESC NULLS LAST LIMIT ?")
    rs = con.execute(q, a + [limit]).fetchall()
    unit = src.unit
    mult, suffix = factor(src, per)
    denom = query.thread_total(con, src.id, thread)
    rows = []
    for i, r in enumerate(rs, 1):
        rows.append({"rank": i, "self": None if r["s"] is None else r["s"] * mult, "self_pct": pct(r["s"], denom),
                     "total": None if (r["t"] is None or group != "frame") else r["t"] * mult,
                     "total_pct": pct(r["t"], denom) if group == "frame" else "",
                     "count": r["c"], "mod": r["mod"] if group != "mod" else "",
                     "key": short_frame(r["k"], 120) + (" [mixin]" if r["mx"] and group == "frame" else ""),
                     "threads": r["th"]})
    cols = [("rank", "#"), ("self", f"self {suffix}".strip(), vfmt(unit, suffix)), ("self_pct", "self%")]
    if group == "frame":
        cols += [("total", f"total {suffix}".strip(), vfmt(unit, suffix)), ("total_pct", "total%")]
    if any(r["count"] for r in rows):
        cols.append(("count", "count"))
    if group not in ("mod", "thread"):
        cols.append(("mod", "mod"))
    cols.append(("key", group))
    sel = f"threads ~ /{thread}/" if thread else "all threads"
    title = f"Top {group}s by {by} {query.UNIT_NAMES.get(unit, unit)} ({sel}) - {src.label()}"
    note = f"% of selected thread total ({fmt(denom, unit)})" if denom else None
    return rows, cols, title, note


def cmd_top(args):
    con, _ = open_index(args)
    src = query.source(con, args.source)
    rows, cols, title, note = rows_top(con, src, args.thread, args.by, args.group, args.grep, args.exclude,
                                       args.mod, args.per, args.limit)
    out(args, rows, cols, title=title, note=note)


def _print_tree(tree_dict, base, mult, suffix, unit, min_pct, max_depth, max_lines, mod, collapse, w):
    lines = [0]

    def rec(d, depth, prefix):
        items = sorted(d.items(), key=lambda kv: -kv[1][0])
        for frame, slot in items:
            total, self_v, kids = slot[0], slot[1], slot[2]
            if base and total < base * min_pct / 100.0:
                continue
            if lines[0] >= max_lines:
                return
            chain = 0
            if collapse:
                while len(kids) == 1:
                    (cf, cs), = kids.items()
                    if cs[0] < total * 0.995 or self_v > total * 0.005:
                        break
                    frame, total, self_v, kids = cf, cs[0], cs[1], cs[2]
                    chain += 1
            lines[0] += 1
            skip = f"…{chain} frames… " if chain else ""
            w.write(f"{prefix}{fmt(total * mult, unit)}{suffix}  {pct(total, base):>7}  "
                    f"self {fmt(self_v * mult, unit)}  {skip}{frame}  [{mod(frame)}]\n")
            if depth + 1 < max_depth:
                rec(kids, depth + 1, prefix + "  ")

    rec(tree_dict, 0, "")
    if lines[0] >= max_lines:
        w.write(f"… stopped at {max_lines} lines (--max-lines)\n")


def cmd_tree(args):
    con, _ = open_index(args)
    src = query.source(con, args.source)
    tree = query.Tree(con, src.id, args.thread)
    if not tree.nodes:
        raise SystemExit("no call-tree nodes for that source/thread filter")
    mult, suffix = factor(src, args.per)
    mod = mod_of(con)
    w = sys.stdout
    if args.focus:
        pat = rx(args.focus)
        keys = [k for k, n in tree.nodes.items() if pat.search(n["frame"]) and not tree.ancestors_match(k, pat)]
        if not keys:
            raise SystemExit(f"no frame matches /{args.focus}/")
        merged = query.merged_subtree(tree, keys)
        base = sum(tree.nodes[k]["total"] for k in keys)
        w.write(f"== Subtree of /{args.focus}/ ({len(keys)} occurrence(s), {fmt(base * mult, src.unit)}{suffix}) "
                f"- {src.label()}\n")
        _print_tree(merged, base, mult, suffix, src.unit, args.min_pct, args.depth, args.max_lines, mod,
                    not args.no_collapse, w)
        return
    by_thread = defaultdict(list)
    for k in tree.roots:
        by_thread[k[0]].append(k)
    totals = {t: sum(tree.nodes[k]["total"] for k in ks) for t, ks in by_thread.items()}
    for t in sorted(totals, key=lambda t: -totals[t])[:args.threads]:
        w.write(f"\n== {t}: {fmt(totals[t] * mult, src.unit)}{suffix} - {src.label()}\n")
        _print_tree(query.merged_subtree(tree, by_thread[t]), totals[t], mult, suffix, src.unit, args.min_pct,
                    args.depth, args.max_lines, mod, not args.no_collapse, w)


def cmd_callers(args):
    con, _ = open_index(args)
    src = query.source(con, args.source)
    tree = query.Tree(con, src.id, args.thread)
    pat = rx(args.frame)
    keys = [k for k, n in tree.nodes.items() if pat.search(n["frame"]) and not tree.ancestors_match(k, pat)]
    if not keys:
        raise SystemExit(f"no frame matches /{args.frame}/")
    mult, suffix = factor(src, args.per)
    inv = query.inverted(tree, keys, args.depth)
    base = sum(tree.nodes[k]["total"] for k in keys)
    mod = mod_of(con)
    print(f"== Callers of /{args.frame}/ ({len(keys)} call site(s), {fmt(base * mult, src.unit)}{suffix}) "
          f"- {src.label()}")
    lines = [0]

    def rec(d, prefix):
        for frame, (total, kids) in sorted(d.items(), key=lambda kv: -kv[1][0]):
            if total < base * args.min_pct / 100.0 or lines[0] >= args.max_lines:
                continue
            lines[0] += 1
            print(f"{prefix}{fmt(total * mult, src.unit)}{suffix}  {pct(total, base):>7}  {frame}  [{mod(frame)}]")
            rec(kids, prefix + "  ")

    rec(inv, "")


# ---------------------------------------------------------------------------
# cross-source: mods, lineup, compare, find, timeline

PROFILE_KINDS = ["cpu", "alloc", "cpu-hotspots", "alloc-hotspots", "cpu-tree", "alloc-tree"]


def _sources_from(con, args, kinds=PROFILE_KINDS):
    if getattr(args, "sources", None):
        return [query.source(con, s) for s in args.sources]
    return [s for s in query.all_sources(con, capture=args.capture, unique=True) if s.kind in kinds]


def rows_mods(con, srcs, thread=None, per="auto", limit=40):
    data = {}
    meta = []
    for s in srcs:
        sql, a = query.thread_filter_sql(thread)
        rs = con.execute(f"SELECT mod, SUM(self) v FROM frames WHERE source_id=?{sql} GROUP BY mod",
                         [s.id] + a).fetchall()
        denom = query.thread_total(con, s.id, thread) or sum(r["v"] or 0 for r in rs) or 1
        try:
            mult, suffix = factor(s, per)
        except SystemExit:
            mult, suffix = 1.0, ""
        meta.append((s, mult, suffix))
        for r in rs:
            data.setdefault(r["mod"], {})[s.id] = (r["v"] or 0, (r["v"] or 0) / denom)
    rows = []
    for mod, per_src in data.items():
        row = {"mod": mod, "max_share": max(v[1] for v in per_src.values())}
        for s, mult, suffix in meta:
            v = per_src.get(s.id)
            row[f"v{s.id}"] = v[0] * mult if v else None
            row[f"p{s.id}"] = f"{100 * v[1]:.2f}%" if v else ""
        rows.append(row)
    rows.sort(key=lambda r: -r["max_share"])
    cols = [("mod", "mod")]
    for s, mult, suffix in meta:
        cols.append((f"v{s.id}", f"#{s.id} {s.kind}{suffix}", vfmt(s.unit, suffix)))
        cols.append((f"p{s.id}", f"#{s.id} %"))
    return rows[:limit], cols


def cmd_mods(args):
    con, _ = open_index(args)
    srcs = _sources_from(con, args)
    if not srcs:
        raise SystemExit("no profile sources selected")
    rows, cols = rows_mods(con, srcs, args.thread, args.per, args.limit)
    legend = "\n".join(f"#{s.id} = {s.rel} ({s.kind}, {s.unit})" for s in srcs)
    out(args, rows, cols, title="Self cost by mod", note=legend)


def _key(group, name, mod):
    if group == "mod":
        return mod or "unknown"
    cls = modmap.clean_class(name or "")
    if group == "package":
        return cls.rsplit(".", 1)[0] if "." in cls else cls
    return cls


def rows_lineup(con, capture=None, group="mod", thread=None, limit=40):
    srcs = query.all_sources(con, capture=capture, unique=True)
    dims = {"cpu": defaultdict(list), "alloc": defaultdict(list), "heap": defaultdict(list),
            "monitor": defaultdict(list), "log": defaultdict(list)}
    used = defaultdict(list)
    for s in srcs:
        dim = None
        if s.kind in ("cpu", "cpu-hotspots"):
            dim = "cpu"
        elif s.kind in ("alloc", "alloc-hotspots"):
            dim = "alloc"
        if dim:
            sql, a = query.thread_filter_sql(thread)
            rs = con.execute(f"SELECT class, mod, SUM(self) v FROM frames WHERE source_id=?{sql} GROUP BY class, mod",
                             [s.id] + a).fetchall()
            tot = sum(r["v"] or 0 for r in rs) or 1
            acc = defaultdict(float)
            for r in rs:
                acc[_key(group, r["class"], r["mod"])] += (r["v"] or 0) / tot
            for k, v in acc.items():
                dims[dim][k].append(v)
            used[dim].append(s.id)
        if s.kind and (s.kind.endswith(":classes") or s.kind == "heap-classes" and s.reader == "spark-heap"):
            rs = con.execute("SELECT name, mod, bytes FROM heap WHERE source_id=?", (s.id,)).fetchall()
            tot = sum(r["bytes"] or 0 for r in rs) or 1
            acc = defaultdict(float)
            for r in rs:
                acc[_key(group, r["name"], r["mod"])] += (r["bytes"] or 0) / tot
            for k, v in acc.items():
                dims["heap"][k].append(v)
            used["heap"].append(s.id)
        rs = con.execute("SELECT monitor_class, mod, SUM(duration_ms) v FROM monitors WHERE source_id=? "
                         "GROUP BY monitor_class, mod", (s.id,)).fetchall()
        if rs:
            tot = sum(r["v"] or 0 for r in rs) or 1
            acc = defaultdict(float)
            for r in rs:
                acc[_key(group, r["monitor_class"], r["mod"])] += (r["v"] or 0) / tot
            for k, v in acc.items():
                dims["monitor"][k].append(v)
            used["monitor"].append(s.id)
        rs = con.execute("SELECT logger, mod, COUNT(*) v FROM log WHERE source_id=? AND level IN ('WARN','ERROR','FATAL') "
                         "GROUP BY logger, mod", (s.id,)).fetchall()
        if rs:
            tot = sum(r["v"] for r in rs) or 1
            acc = defaultdict(float)
            for r in rs:
                acc[_key(group, r["logger"], r["mod"])] += r["v"] / tot
            for k, v in acc.items():
                dims["log"][k].append(v)
            used["log"].append(s.id)
    keys = set()
    for d in dims.values():
        keys |= set(d)
    rows = []
    for k in keys:
        row = {"key": k}
        score = 0.0
        for dim, d in dims.items():
            n = len(used[dim])
            share = sum(d.get(k, [])) / n if n else 0.0
            row[dim] = share
            score += share
        row["score"] = score
        rows.append(row)
    rows.sort(key=lambda r: -r["score"])
    sh = lambda v, r=None: f"{100 * v:.2f}%" if v else ""
    cols = [("key", group), ("score", "score", lambda v, r=None: f"{100 * v:.1f}")]
    for dim in dims:
        if used[dim]:
            cols.append((dim, f"{dim}% ({len(used[dim])} src)", sh))
    note = ("Each column is the mean share of that dimension across the sources that have it "
            "(cpu/alloc self time, heap bytes in class-level views, monitor wait time, WARN+ log lines). "
            "score = sum of shares; a triage ordering, not a cost.")
    return rows[:limit], cols, note


def cmd_lineup(args):
    con, _ = open_index(args)
    rows, cols, note = rows_lineup(con, args.capture, args.group, args.thread, args.limit)
    out(args, rows, cols, title=f"Line-up by {args.group}" + (f" (capture {args.capture})" if args.capture else ""),
        note=note)


def cmd_compare(args):
    con, _ = open_index(args)
    a, b = query.source(con, args.a), query.source(con, args.b)
    if a.unit != b.unit:
        raise SystemExit(f"units differ: {a.label()} is {a.unit}, {b.label()} is {b.unit}")
    per = args.per
    if per == "auto":
        per = "frame" if a.meta.get("frames") and b.meta.get("frames") else "tick" if (a.ticks and b.ticks) else "sec" if (a.duration_ms and b.duration_ms) else "share"

    def values(src):
        expr = GROUP_EXPR[args.group]
        sql, ar = query.thread_filter_sql(args.thread)
        col = "total" if args.by == "total" and args.group == "frame" else "self"
        rs = con.execute(f"SELECT {expr} k, SUM({col}) v FROM frames WHERE source_id=?{sql} GROUP BY k",
                         [src.id] + ar).fetchall()
        d = {r["k"]: r["v"] or 0.0 for r in rs}
        if per == "share":
            tot = query.thread_total(con, src.id, args.thread) or sum(d.values()) or 1
            return {k: 100.0 * v / tot for k, v in d.items()}, "%"
        mult, suffix = factor(src, per)
        return {k: v * mult for k, v in d.items()}, suffix

    va, suffix = values(a)
    vb, _ = values(b)
    rows = []
    for k in set(va) | set(vb):
        x, y = va.get(k, 0.0), vb.get(k, 0.0)
        rows.append({"key": short_frame(k, 110), "a": x, "b": y, "delta": y - x,
                     "ratio": f"{y / x:.2f}x" if x else ("new" if y else "")})
    rows = [r for r in rows if abs(r["delta"]) >= (args.min or 0)]
    rows.sort(key=lambda r: -abs(r["delta"]))
    f = (lambda v, r=None: f"{v:.3f}%") if per == "share" else vfmt(a.unit, suffix)
    out(args, rows[:args.limit], [("key", args.group), ("a", f"A #{a.id}", f), ("b", f"B #{b.id}", f),
                                  ("delta", "B-A", f), ("ratio", "B/A")],
        title=f"Compare {args.by} by {args.group}: A={a.rel}  B={b.rel}", note=f"normalized: {per}")


def cmd_find(args):
    con, _ = open_index(args)
    p = args.pattern
    lim = args.limit
    cap_sql = ""
    cap_a = []
    if args.capture:
        cap_sql = " AND source_id IN (SELECT id FROM sources WHERE capture LIKE ?)"
        cap_a = [args.capture]
    rel = {r["id"]: r["rel"] for r in con.execute("SELECT id, rel FROM sources")}
    units = {r["id"]: r["unit"] for r in con.execute("SELECT id, unit FROM sources")}
    sections = []

    def q(sql, a):
        return [dict(r) for r in con.execute(sql, a).fetchall()]

    rs = q(f"SELECT source_id, thread, total, unit FROM threads WHERE thread REGEXP ?{cap_sql} ORDER BY total DESC LIMIT ?",
           [p] + cap_a + [lim])
    for r in rs:
        r["value"] = fmt(r["total"], r["unit"])
    sections.append(("Threads", rs, [("source_id", "src"), ("thread", "thread"), ("value", "total")]))
    rs = q(f"SELECT source_id, thread, frame, mod, self, total, unit, origin FROM frames WHERE (frame REGEXP ? OR mod REGEXP ?)"
           f"{cap_sql} ORDER BY COALESCE(self,0) DESC LIMIT ?", [p, p] + cap_a + [lim])
    for r in rs:
        r["self_v"] = fmt(r["self"], r["unit"])
        r["total_v"] = fmt(r["total"], r["unit"])
        r["frame"] = short_frame(r["frame"], 100)
    sections.append(("Frames (any profiler)", rs, [("source_id", "src"), ("thread", "thread"), ("self_v", "self"),
                                                    ("total_v", "total"), ("mod", "mod"), ("frame", "frame")]))
    rs = q(f"SELECT source_id, view, name, mod, instances, bytes FROM heap WHERE (name REGEXP ? OR mod REGEXP ?)"
           f"{cap_sql} ORDER BY COALESCE(bytes,0) DESC LIMIT ?", [p, p] + cap_a + [lim])
    for r in rs:
        r["size"] = human_bytes(r["bytes"]) if r["bytes"] is not None else ""
    sections.append(("Heap", rs, [("source_id", "src"), ("view", "view"), ("instances", "instances"),
                                  ("size", "bytes"), ("mod", "mod"), ("name", "name")]))
    rs = q(f"SELECT source_id, type, monitor_class, waiting_thread, owning_thread, COUNT(*) n, SUM(duration_ms) d "
           f"FROM monitors WHERE (monitor_class REGEXP ? OR waiting_thread REGEXP ? OR owning_thread REGEXP ? OR mod REGEXP ?)"
           f"{cap_sql} GROUP BY source_id, type, monitor_class, waiting_thread, owning_thread ORDER BY d DESC LIMIT ?",
           [p, p, p, p] + cap_a + [lim])
    for r in rs:
        r["dur"] = fmt(r["d"], MS)
    sections.append(("Monitor waits", rs, [("source_id", "src"), ("type", "type"), ("n", "events"), ("dur", "total"),
                                           ("monitor_class", "monitor"), ("waiting_thread", "waiting"),
                                           ("owning_thread", "owner")]))
    rs = q(f"SELECT source_id, state, thread, top_frame, COUNT(*) n FROM dumps WHERE (thread REGEXP ? OR stack REGEXP ?)"
           f"{cap_sql} GROUP BY source_id, state, thread, top_frame ORDER BY n DESC LIMIT ?", [p, p] + cap_a + [lim])
    sections.append(("Thread dumps", rs, [("source_id", "src"), ("state", "state"), ("thread", "thread"),
                                          ("top_frame", "top frame")]))
    rs = q(f"SELECT source_id, level, logger, norm, COUNT(*) n, MIN(ts_ms) first, MAX(message) example FROM log "
           f"WHERE (message REGEXP ? OR logger REGEXP ? OR mod REGEXP ?){cap_sql} "
           f"GROUP BY source_id, level, logger, norm ORDER BY n DESC LIMIT ?", [p, p, p] + cap_a + [lim])
    for r in rs:
        r["first_t"] = local_time(r["first"], False)
        r["example"] = (r["example"] or "")[:140]
    sections.append(("Log", rs, [("source_id", "src"), ("level", "level"), ("n", "count"), ("first_t", "first"),
                                 ("logger", "logger"), ("example", "message")]))
    rs = q("SELECT prefix, mod, origin FROM modmap WHERE prefix REGEXP ? OR mod REGEXP ? LIMIT ?", [p, p, lim])
    sections.append(("Mod map", rs, [("prefix", "class/package"), ("mod", "mod"), ("origin", "origin")]))
    rs = q(f"SELECT source_id, row, data FROM table_rows WHERE data REGEXP ?{cap_sql} LIMIT ?", [p] + cap_a + [lim])
    for r in rs:
        r["data"] = r["data"][:200]
    sections.append(("Raw table rows", rs, [("source_id", "src"), ("row", "row"), ("data", "data")]))
    rs = q(f"SELECT source_id, line, text FROM text_lines WHERE text REGEXP ?{cap_sql} LIMIT ?", [p] + cap_a + [lim])
    sections.append(("Text lines", rs, [("source_id", "src"), ("line", "line"), ("text", "text")]))
    if args.format == "json":
        print(json.dumps({t: r for t, r, _ in sections}, indent=1, default=str))
        return
    for title, rs, cols in sections:
        if rs:
            out(args, rs, cols, title=f"{title} matching /{p}/")
    used = sorted({r["source_id"] for _, rs, _ in sections for r in rs if "source_id" in r})
    if used:
        print("\nsources: " + "; ".join(f"#{i} {rel.get(i)} ({units.get(i)})" for i in used))
    else:
        print(f"nothing matches /{p}/")


def cmd_timeline(args):
    con, _ = open_index(args)
    srcs = [query.source(con, s) for s in args.sources] if args.sources else \
        query.all_sources(con, capture=args.capture, unique=True)
    bucket = args.bucket * 1000
    grid = defaultdict(dict)
    columns = []

    def col(name, f=None):
        if name not in [c[0] for c in columns]:
            columns.append((name, name, f))

    thread_pat = args.thread
    for s in srcs:
        if s.reader == "aurambench":
            for record in con.execute("SELECT data FROM table_rows WHERE source_id=?", (s.id,)):
                values = json.loads(record[0])
                stamp = values.pop("ts_ms") // bucket * bucket
                for key, value in values.items():
                    name = f"#{s.id}.{key}"
                    col(name)
                    old = grid[stamp].get(name, 0)
                    grid[stamp][name] = max(old, value) if key.startswith("max_") else old + value
        for r in con.execute("SELECT * FROM windows WHERE source_id=?", (s.id,)):
            b = r["start_ms"] // bucket * bucket
            for k, label in (("tps", "tps"), ("mspt_median", "mspt_med"), ("mspt_max", "mspt_max"),
                             ("cpu_process", "cpu_proc"), ("entities", "ents"), ("chunks", "chunks")):
                if r[k] is not None and r[k] != -1:
                    name = f"#{s.id}.{label}"
                    col(name)
                    grid[b][name] = round(r[k], 3) if isinstance(r[k], float) else r[k]
        for r in con.execute("SELECT thread, start_ms, value FROM thread_windows WHERE source_id=? AND thread REGEXP ?",
                             (s.id, thread_pat)):
            b = r["start_ms"] // bucket * bucket
            name = f"#{s.id}.{r['thread'][:18]}"
            col(name, vfmt(s.unit))
            grid[b][name] = grid[b].get(name, 0) + r["value"]
        lg = con.execute("SELECT ts_ms, level, tag FROM log WHERE source_id=?", (s.id,)).fetchall()
        for r in lg:
            b = r["ts_ms"] // bucket * bucket
            if r["level"] in ("WARN", "ERROR", "FATAL"):
                name = f"#{s.id}.{r['level'].lower()}"
                col(name)
                grid[b][name] = grid[b].get(name, 0) + 1
            if r["tag"]:
                name = f"#{s.id}.{r['tag']}"
                col(name)
                grid[b][name] = grid[b].get(name, 0) + 1
        for r in con.execute("SELECT ts_ms, pause_ms FROM gc WHERE source_id=? AND ts_ms IS NOT NULL", (s.id,)):
            b = r["ts_ms"] // bucket * bucket
            col(f"#{s.id}.gc_n")
            col(f"#{s.id}.gc_pause_ms")
            grid[b][f"#{s.id}.gc_n"] = grid[b].get(f"#{s.id}.gc_n", 0) + 1
            grid[b][f"#{s.id}.gc_pause_ms"] = round(grid[b].get(f"#{s.id}.gc_pause_ms", 0) + (r["pause_ms"] or 0), 2)
        for r in con.execute("SELECT wall_ms, duration_ms FROM monitors WHERE source_id=? AND wall_ms IS NOT NULL",
                             (s.id,)):
            b = r["wall_ms"] // bucket * bucket
            col(f"#{s.id}.mon_n")
            col(f"#{s.id}.mon_ms")
            grid[b][f"#{s.id}.mon_n"] = grid[b].get(f"#{s.id}.mon_n", 0) + 1
            grid[b][f"#{s.id}.mon_ms"] = round(grid[b].get(f"#{s.id}.mon_ms", 0) + (r["duration_ms"] or 0), 1)
    if not grid:
        raise SystemExit("no time-stamped data for that selection")
    rows = [{"time": local_time(b), **grid[b]} for b in sorted(grid)]
    legend = "\n".join(f"#{s.id} = {s.rel} ({s.kind})" for s in srcs if any(c[0].startswith(f"#{s.id}.") for c in columns))
    out(args, rows, [("time", "bucket start")] + columns, title=f"Timeline ({args.bucket}s buckets, local time)",
        note=legend)
    if args.events:
        ev = []
        for s in srcs:
            for r in con.execute("SELECT ts_ms, level, tag, logger, message FROM log WHERE source_id=? AND "
                                 "(level IN ('WARN','ERROR','FATAL') OR tag IS NOT NULL) ORDER BY ts_ms LIMIT ?",
                                 (s.id, args.limit)):
                ev.append({"time": local_time(r["ts_ms"]), "src": s.id, "level": r["level"], "tag": r["tag"] or "",
                           "logger": r["logger"], "message": (r["message"] or "")[:160]})
        ev.sort(key=lambda e: e["time"])
        out(args, ev[:args.limit], [("time", "time"), ("src", "src"), ("level", "level"), ("tag", "tag"),
                                    ("logger", "logger"), ("message", "message")], title="Notable log events")


# ---------------------------------------------------------------------------
# per-kind views: log, heap, monitors, dumps, table

def rows_log_summary(con, src, limit=25):
    sections = []
    lv = con.execute("SELECT level, COUNT(*) n FROM log WHERE source_id=? GROUP BY level ORDER BY n DESC",
                     (src.id,)).fetchall()
    sections.append(("Records by level", [dict(r) for r in lv], [("level", "level"), ("n", "records")]))
    rs = con.execute("SELECT norm, level, logger, mod, COUNT(*) n, MIN(ts_ms) a, MAX(ts_ms) b, MIN(message) ex "
                     "FROM log WHERE source_id=? GROUP BY norm, level, logger ORDER BY n DESC LIMIT ?",
                     (src.id, limit)).fetchall()
    rows = []
    for r in rs:
        span = (r["b"] - r["a"]) / 1000.0 if r["a"] and r["b"] else 0
        rows.append({"n": r["n"], "rate": f"{r['n'] / span * 60:.1f}/min" if span > 1 else "burst",
                     "span": f"{span:.0f}s", "level": r["level"],
                     "logger": r["logger"], "mod": r["mod"], "example": (r["ex"] or "")[:150]})
    sections.append(("Most repeated messages (numbers normalized)", rows,
                     [("n", "count"), ("span", "first-last"), ("rate", "rate over span"), ("level", "level"),
                      ("logger", "logger"), ("mod", "mod"), ("example", "example")]))
    rs = con.execute("SELECT logger, mod, SUM(level='WARN') w, SUM(level IN ('ERROR','FATAL')) e, COUNT(*) n FROM log "
                     "WHERE source_id=? GROUP BY logger ORDER BY (w+e) DESC, n DESC LIMIT ?", (src.id, limit)).fetchall()
    sections.append(("Loggers by WARN+ERROR", [dict(r) for r in rs],
                     [("logger", "logger"), ("mod", "mod"), ("w", "warn"), ("e", "error"), ("n", "all")]))
    rs = con.execute("SELECT tag, COUNT(*) n, MIN(message) ex FROM log WHERE source_id=? AND tag IS NOT NULL "
                     "GROUP BY tag ORDER BY n DESC", (src.id,)).fetchall()
    sections.append(("Tagged events", [dict(r) | {"ex": (r["ex"] or "")[:150]} for r in rs],
                     [("tag", "tag"), ("n", "count"), ("ex", "example")]))
    return sections


def cmd_log(args):
    con, _ = open_index(args)
    src = query.source(con, args.source)
    if args.grep or args.level or args.tag:
        where = ["source_id=?"]
        a = [src.id]
        if args.grep:
            where.append("(message REGEXP ? OR logger REGEXP ? OR detail REGEXP ?)")
            a += [args.grep] * 3
        if args.level:
            where.append("level REGEXP ?")
            a.append(args.level)
        if args.tag:
            where.append("tag REGEXP ?")
            a.append(args.tag)
        rs = con.execute(f"SELECT * FROM log WHERE {' AND '.join(where)} ORDER BY ts_ms LIMIT ?",
                         a + [args.limit]).fetchall()
        rows = [{"time": local_time(r["ts_ms"]), "line": r["line"], "level": r["level"], "thread": r["thread"],
                 "logger": r["logger"], "message": (r["message"] or "")[:200]
                 + (f"  (+{r['detail_lines']} lines)" if r["detail_lines"] else "")} for r in rs]
        out(args, rows, [("time", "time"), ("line", "line"), ("level", "level"), ("thread", "thread"),
                         ("logger", "logger"), ("message", "message")], title=f"Log records - {src.label()}")
        return
    m = src.meta
    print(f"{src.label()}: {m.get('records')} records, {local_time(int(m['start_ms'])) if m.get('start_ms') else ''}"
          f" -> {local_time(int(m['end_ms'])) if m.get('end_ms') else ''}")
    for title, rows, cols in rows_log_summary(con, src, args.limit):
        out(args, rows, cols, title=title)


def rows_heap(con, src, view=None, by="bytes", group="name", grep=None, limit=30):
    where = ["source_id=?"]
    a = [src.id]
    if view:
        where.append("view REGEXP ?")
        a.append(view)
    if grep:
        where.append("(name REGEXP ? OR mod REGEXP ?)")
        a += [grep, grep]
    rs = con.execute(f"SELECT * FROM heap WHERE {' AND '.join(where)}", a).fetchall()
    total_b = sum(r["bytes"] or 0 for r in rs) or None
    total_i = sum(r["instances"] or 0 for r in rs) or None
    acc = {}
    for r in rs:
        k = _key("mod", r["name"], r["mod"]) if group == "mod" else _key("package", r["name"], r["mod"]) \
            if group == "package" else r["name"]
        e = acc.setdefault(k, {"key": k, "instances": 0.0, "bytes": 0.0, "mod": r["mod"], "n": 0})
        e["instances"] += r["instances"] or 0
        e["bytes"] += r["bytes"] or 0
        e["n"] += 1
    rows = sorted(acc.values(), key=lambda e: -(e[by] or 0))[:limit]
    for e in rows:
        e["bytes_pct"] = pct(e["bytes"], total_b)
        e["inst_pct"] = pct(e["instances"], total_i)
    cols = [("instances", "instances"), ("inst_pct", "inst%"), ("bytes", "bytes", vfmt(BYTES)),
            ("bytes_pct", "bytes%")] + ([("mod", "mod")] if group != "mod" else []) + [("key", group)]
    note = None
    if src.kind == "biggest-objects":
        note = "retained sizes overlap (an object's retained set can include others listed); do not sum"
    return rows, cols, note


def cmd_heap(args):
    con, _ = open_index(args)
    src = query.source(con, args.source)
    rows, cols, note = rows_heap(con, src, args.view, args.by, args.group, args.grep, args.limit)
    out(args, rows, cols, title=f"Heap ({src.kind}) by {args.by} - {src.label()}", note=note)


def rows_monitors(con, src, group="class", limit=30):
    expr = {"class": "monitor_class", "waiting": "waiting_thread", "owning": "owning_thread",
            "pair": "waiting_thread || '  <-  ' || COALESCE(owning_thread,'')", "mod": "mod"}[group]
    rs = con.execute(f"SELECT {expr} k, type, COUNT(*) n, SUM(duration_ms) d, MAX(duration_ms) mx FROM monitors "
                     f"WHERE source_id=? GROUP BY k, type ORDER BY d DESC LIMIT ?", (src.id, limit)).fetchall()
    rows = [dict(r) | {"avg": (r["d"] or 0) / r["n"] if r["n"] else None} for r in rs]
    cols = [("type", "type"), ("n", "events"), ("d", "total", vfmt(MS)), ("avg", "avg", vfmt(MS)),
            ("mx", "max", vfmt(MS)), ("k", group)]
    return rows, cols


def cmd_monitors(args):
    con, _ = open_index(args)
    src = query.source(con, args.source)
    rows, cols = rows_monitors(con, src, args.group, args.limit)
    out(args, rows, cols, title=f"Monitor waits by {args.group} - {src.label()}",
        note="JProfiler 'Waiting' = Object.wait/park on a condition (often idle workers); 'Blocked' = lock contention")


def rows_dumps(con, src, thread=None, state=None, group="stack", limit=30, frames=8):
    where = ["source_id=?"]
    a = [src.id]
    if thread:
        where.append("thread REGEXP ?")
        a.append(thread)
    if state:
        where.append("state REGEXP ?")
        a.append(state)
    rs = con.execute(f"SELECT * FROM dumps WHERE {' AND '.join(where)}", a).fetchall()
    acc = {}
    for r in rs:
        if group == "stack":
            k = (r["state"], "\n".join((r["stack"] or "").split("\n")[:frames]))
        elif group == "top":
            k = (r["state"], r["top_frame"])
        else:
            k = (r["state"], r["thread"])
        e = acc.setdefault(k, {"state": k[0], "key": k[1], "n": 0, "threads": []})
        e["n"] += 1
        if len(e["threads"]) < 4:
            e["threads"].append(r["thread"])
    rows = sorted(acc.values(), key=lambda e: -e["n"])[:limit]
    for e in rows:
        e["threads"] = ", ".join(e["threads"]) + ("…" if e["n"] > 4 else "")
        e["key"] = e["key"].replace("\n", " <- ") if group == "stack" else e["key"]
    return rows, [("n", "threads"), ("state", "state"), ("threads", "examples"), ("key", group)]


def cmd_dumps(args):
    con, _ = open_index(args)
    src = query.source(con, args.source)
    rows, cols = rows_dumps(con, src, args.thread, args.state, args.group, args.limit, args.frames)
    out(args, rows, cols, title=f"Thread dump groups ({args.group}) - {src.label()}")


def cmd_table(args):
    con, _ = open_index(args)
    src = query.source(con, args.source)
    cols = con.execute("SELECT * FROM table_columns WHERE source_id=?", (src.id,)).fetchall()
    if cols:
        out(args, [dict(r) for r in cols], [("col", "column"), ("n", "n"), ("numeric", "numeric"), ("min", "min"),
                                            ("p50", "p50"), ("p95", "p95"), ("p99", "p99"), ("max", "max"),
                                            ("mean", "mean"), ("sample", "sample")], title=f"Columns - {src.label()}")
    where = "source_id=?"
    a = [src.id]
    if args.grep:
        where += " AND data REGEXP ?"
        a.append(args.grep)
    rs = con.execute(f"SELECT row, data FROM table_rows WHERE {where} ORDER BY row LIMIT ?", a + [args.limit]).fetchall()
    rows = [{"row": r["row"], **{k: (json.dumps(v) if isinstance(v, (dict, list)) else v)
                                 for k, v in json.loads(r["data"]).items()}} for r in rs]
    keys = []
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    if rows:
        out(args, rows, [(k, k) for k in keys][:14], title=f"Rows - {src.label()}")


# ---------------------------------------------------------------------------
# export / sql / schema / modmap

def cmd_export(args):
    con, _ = open_index(args)
    src = query.source(con, args.source)
    w = open(args.out, "w") if args.out else sys.stdout
    try:
        if args.what == "folded":
            tree = query.Tree(con, src.id, args.thread)
            scale = 1000.0 if src.unit == MS else 1.0
            for k, n in tree.nodes.items():
                if n["self"] and n["self"] > 0:
                    v = int(round(n["self"] * scale))
                    if v:
                        path = ";".join(f.replace(";", ":") for f in tree.path(k))
                        w.write(f"{n['thread'].replace(';', ':')};{path} {v}\n")
            if args.out:
                print(f"wrote folded stacks ({'µs' if src.unit == MS else src.unit}) to {args.out}", file=sys.stderr)
        else:
            table = {"frames": "frames", "nodes": "nodes", "heap": "heap", "log": "log", "monitors": "monitors",
                     "dumps": "dumps", "threads": "threads", "windows": "windows"}[args.what]
            sql, a = ("", [])
            if args.thread and table in ("frames", "nodes", "threads"):
                sql, a = query.thread_filter_sql(args.thread)
            rs = con.execute(f"SELECT * FROM {table} WHERE source_id=?{sql}", [src.id] + a).fetchall()
            cols = [c for c in (rs[0].keys() if rs else []) if c != "windows"]
            emit([dict(r) for r in rs], [(c, c) for c in cols], "csv" if args.format == "text" else args.format, out=w)
    finally:
        if args.out:
            w.close()


def cmd_sql(args):
    con, _ = open_index(args)
    con.execute("PRAGMA query_only=ON")
    cur = con.execute(args.query)
    rs = cur.fetchmany(args.limit)
    cols = [d[0] for d in cur.description or []]
    out(args, [dict(zip(cols, tuple(r))) for r in rs], [(c, c) for c in cols])


def cmd_names(args):
    con, root = open_index(args)
    if args.rebuild:
        con.execute("DELETE FROM names")
        con.commit()
    if not con.execute("SELECT 1 FROM names LIMIT 1").fetchone():
        ingest_mod.ensure_names(con, root)
    rows = []
    for term in args.terms:
        rs = con.execute("SELECT srg, name FROM names WHERE srg = ? OR name = ? OR (? LIKE '%_%' AND srg REGEXP ?) "
                         "LIMIT ?", (term, term, term, f"^{term}$", args.limit)).fetchall()
        rows += [dict(r) | {"query": term} for r in rs] or [{"query": term, "srg": "", "name": "(no match)"}]
    if not args.terms:
        n = con.execute("SELECT COUNT(*) FROM names").fetchone()[0]
        src = con.execute("SELECT value FROM info WHERE key='mappings'").fetchone()
        print(f"{n} SRG names loaded" + (f" from {src[0]}" if src else ""))
        return
    out(args, rows, [("query", "query"), ("srg", "srg"), ("name", "mojang name")])


def cmd_schema(args):
    print(store.SCHEMA)


def cmd_modmap(args):
    con, root = open_index(args)
    if args.rebuild:
        mods = Path(args.mods_dir) if args.mods_dir else store.mods_dir_for(root)
        if not mods:
            raise SystemExit("could not find minecraft/mods; pass --mods-dir")
        n = modmap.rebuild_jar_map(con, mods)
        modmap.remap(con)
        con.commit()
        print(f"mapped {n} packages from {mods}")
    if args.lookup:
        res = modmap.Resolver(con)
        for c in args.lookup:
            print(f"{c} -> {res.mod(modmap.clean_class(modmap.split_frame(c)[0] if '(' in c else c))}")
    if not args.rebuild and not args.lookup:
        rs = con.execute("SELECT origin, COUNT(*) n, COUNT(DISTINCT mod) mods FROM modmap GROUP BY origin").fetchall()
        out(args, [dict(r) for r in rs], [("origin", "origin"), ("n", "prefixes"), ("mods", "mods")],
            title="Mod map")


# ---------------------------------------------------------------------------
# report

def cmd_report(args):
    con, root = open_index(args)
    buf = io.StringIO()
    fmt_name = "md"
    lim = args.limit
    srcs = query.all_sources(con, capture=args.capture)
    if not srcs:
        raise SystemExit("no indexed sources for that capture; run `perf ingest` first")
    dup = query.duplicates(con)
    w = buf.write
    w(f"# Benchmark report{': ' + args.capture if args.capture else ''}\n\n")
    w("Generated by perfkit. Every number below comes from the index; units are stated per table. "
      "Percentages are shares of the stated total and only for orientation. Issues must cite absolute "
      "per-tick or per-frame values with source ids.\n\n")
    emit([{"id": s.id, "file": s.rel, "reader": s.reader, "kind": s.kind, "unit": s.unit,
           "about": (f"identical to #{dup[s.id]}; " if s.id in dup else "") + headline(s)}
          for s in srcs], [("id", "id"), ("file", "file"), ("reader", "reader"), ("kind", "kind"), ("unit", "unit"),
                           ("about", "about")], fmt_name, title="Sources", out=buf)
    for s in srcs:
        w(f"\n## #{s.id} {s.rel}\n\n{headline(s)}\n")
        if s.id in dup:
            w(f"\nIdentical content to #{dup[s.id]}; not repeated.\n")
            continue
        if s.kind in ("cpu", "alloc") and s.reader in ("spark", "jfr"):
            rows, cols, title = rows_threads(con, s, None, "auto", lim)
            emit(rows, cols, fmt_name, title=title, out=buf)
            for th in ("Server thread", "Render thread", None):
                if th and not con.execute("SELECT 1 FROM threads WHERE source_id=? AND thread=?", (s.id, th)).fetchone():
                    continue
                rows, cols, title, note = rows_top(con, s, f"^{th}$" if th else None, "self", "frame", limit=lim)
                emit(rows, cols, fmt_name, title=title, out=buf, note=note)
            rows, cols = rows_mods(con, [s], None, "auto", lim)
            emit(rows, cols, fmt_name, title="Self cost by mod (all threads)", out=buf)
        elif s.kind in ("cpu-hotspots", "alloc-hotspots", "cpu-tree", "alloc-tree", "heap-alloc-tree"):
            rows, cols, title, note = rows_top(con, s, None, "self" if "hotspots" in s.kind else "total", "frame",
                                               per="total", limit=lim)
            emit(rows, cols, fmt_name, title=title, out=buf, note=note)
            rows, cols = rows_mods(con, [s], None, "total", lim)
            emit(rows, cols, fmt_name, title="Self cost by mod", out=buf)
        elif s.reader in ("jprofiler", "spark-heap") and con.execute("SELECT 1 FROM heap WHERE source_id=? LIMIT 1",
                                                                     (s.id,)).fetchone():
            rows, cols, note = rows_heap(con, s, None, "bytes", "name", None, lim)
            emit(rows, cols, fmt_name, title="Largest entries by bytes", out=buf, note=note)
            if s.kind.endswith(":classes") or s.reader == "spark-heap":
                rows, cols, note = rows_heap(con, s, None, "bytes", "mod", None, lim)
                emit(rows, cols, fmt_name, title="Bytes by mod", out=buf)
        elif s.kind == "monitor-history":
            for g in ("class", "pair"):
                rows, cols = rows_monitors(con, s, g, lim)
                emit(rows, cols, fmt_name, title=f"Monitor waits by {g}", out=buf)
        elif s.kind == "thread-history":
            rows, cols, title = rows_threads(con, s, None, "auto", lim)
            emit(rows, cols, fmt_name, title=title, out=buf)
        elif s.kind == "thread-dumps":
            rows, cols = rows_dumps(con, s, None, "runnable|blocked", "stack", lim, 6)
            emit(rows, cols, fmt_name, title="Runnable and blocked stacks", out=buf)
        elif s.kind == "log":
            for title, rows, cols in rows_log_summary(con, s, lim):
                emit(rows, cols, fmt_name, title=title, out=buf)
        elif s.reader in ("csv", "json", "aurambench"):
            cols = con.execute("SELECT * FROM table_columns WHERE source_id=? AND numeric=1", (s.id,)).fetchall()
            emit([dict(r) for r in cols], [("col", "column"), ("n", "n"), ("p50", "p50"), ("p95", "p95"),
                                           ("p99", "p99"), ("max", "max"), ("mean", "mean")], fmt_name,
                 title="Numeric columns", out=buf)
    rows, cols, note = rows_lineup(con, args.capture, "mod", None, lim * 2)
    w("\n## Line-up across sources\n")
    emit(rows, cols, fmt_name, title="Mods ranked across every dimension", out=buf, note=note)
    text = buf.getvalue()
    if args.out:
        Path(args.out).write_text(text)
        print(f"wrote {args.out}", file=sys.stderr)
    else:
        sys.stdout.write(text)


# ---------------------------------------------------------------------------

def build_parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--root", help="benchmarks folder (default: performance/benchmarks, or the main worktree's)")
    common.add_argument("--db", help="index file (default: <root>/.perfkit/index.sqlite)")
    common.add_argument("-f", "--format", default="text", choices=["text", "csv", "json", "md"])
    common.add_argument("-n", "--limit", type=int, default=30)

    p = argparse.ArgumentParser(prog="perf", description=f"perfkit {VERSION}: query Auram benchmark captures. "
                                "See performance/tools/README.md.", parents=[common])
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, fn, help_):
        sp = sub.add_parser(name, help=help_, parents=[common], description=help_)
        sp.set_defaults(fn=fn)
        return sp

    add("inventory", cmd_inventory, "list benchmark files, their reader and index state")
    sp = add("ingest", cmd_ingest, "parse new or changed files into the index")
    sp.add_argument("--force", action="store_true", help="re-parse everything")
    sp.add_argument("--only", help="only files whose relative path contains this text")
    sp = add("info", cmd_info, "metadata, spark windows and column stats for one source")
    sp.add_argument("source")
    sp.add_argument("--full", action="store_true")
    sp = add("threads", cmd_threads, "thread totals (spark/JFR) or thread states (JProfiler thread history)")
    sp.add_argument("source")
    sp.add_argument("--thread", help="regex on thread name")
    per_args(sp)
    sp = add("top", cmd_top, "hot frames/classes/packages/mods in one source")
    sp.add_argument("source")
    sp.add_argument("--thread", help="regex on thread name, e.g. '^Server thread$'")
    sp.add_argument("--by", default="self", choices=["self", "total"])
    sp.add_argument("--group", default="frame", choices=list(GROUP_EXPR))
    sp.add_argument("--grep", help="regex on frame or mod")
    sp.add_argument("--exclude", help="regex on frame or mod to drop")
    sp.add_argument("--mod", help="regex on mod id")
    per_args(sp)
    sp = add("tree", cmd_tree, "print a call tree (whole threads or merged subtrees of --focus)")
    sp.add_argument("source")
    sp.add_argument("--thread", help="regex on thread name")
    sp.add_argument("--focus", help="regex on frame: merge every occurrence's subtree")
    sp.add_argument("--depth", type=int, default=18)
    sp.add_argument("--min-pct", type=float, default=0.5, help="hide children below this %% of the base")
    sp.add_argument("--threads", type=int, default=3, help="threads to print without --focus")
    sp.add_argument("--max-lines", type=int, default=300)
    sp.add_argument("--no-collapse", action="store_true", help="print single-child chains in full")
    per_args(sp)
    sp = add("callers", cmd_callers, "bottom-up: who calls frames matching a regex, and how much")
    sp.add_argument("source")
    sp.add_argument("--frame", required=True)
    sp.add_argument("--thread")
    sp.add_argument("--depth", type=int, default=10)
    sp.add_argument("--min-pct", type=float, default=1.0)
    sp.add_argument("--max-lines", type=int, default=200)
    per_args(sp)
    sp = add("mods", cmd_mods, "self cost per mod for one or more profile sources side by side")
    sp.add_argument("sources", nargs="*")
    sp.add_argument("--capture")
    sp.add_argument("--thread")
    per_args(sp)
    sp = add("lineup", cmd_lineup, "rank mods/classes/packages across cpu, alloc, heap, monitors and logs")
    sp.add_argument("--capture")
    sp.add_argument("--group", default="mod", choices=["mod", "class", "package"])
    sp.add_argument("--thread")
    sp = add("compare", cmd_compare, "diff two sources (normalized per tick, per second or as shares)")
    sp.add_argument("a")
    sp.add_argument("b")
    sp.add_argument("--thread")
    sp.add_argument("--group", default="frame", choices=list(GROUP_EXPR))
    sp.add_argument("--by", default="self", choices=["self", "total"])
    sp.add_argument("--per", default="auto", choices=["auto", "frame", "tick", "sec", "min", "share"])
    sp.add_argument("--min", type=float, help="hide rows whose |B-A| is below this")
    sp = add("find", cmd_find, "search every table for a class, method, mod, thread or message")
    sp.add_argument("pattern")
    sp.add_argument("--capture")
    sp = add("timeline", cmd_timeline, "line up spark windows, thread time, logs, GC and monitor waits on wall-clock time")
    sp.add_argument("sources", nargs="*")
    sp.add_argument("--capture")
    sp.add_argument("--bucket", type=int, default=60, help="seconds per row")
    sp.add_argument("--thread", default="^(Server thread|Render thread)$", help="threads to chart per window")
    sp.add_argument("--events", action="store_true", help="also list WARN/ERROR/tagged log events")
    sp = add("log", cmd_log, "summarize a log (levels, spam, tags) or list matching records")
    sp.add_argument("source")
    sp.add_argument("--grep")
    sp.add_argument("--level")
    sp.add_argument("--tag")
    sp = add("heap", cmd_heap, "heap views (classes, packages, biggest objects) with mod attribution")
    sp.add_argument("source")
    sp.add_argument("--view")
    sp.add_argument("--by", default="bytes", choices=["bytes", "instances"])
    sp.add_argument("--group", default="name", choices=["name", "package", "mod"])
    sp.add_argument("--grep")
    sp = add("monitors", cmd_monitors, "lock waits from monitor history / JFR")
    sp.add_argument("source")
    sp.add_argument("--group", default="class", choices=["class", "waiting", "owning", "pair", "mod"])
    sp = add("dumps", cmd_dumps, "group thread dump stacks")
    sp.add_argument("source")
    sp.add_argument("--thread")
    sp.add_argument("--state", help="regex: runnable|waiting|blocked|net-io")
    sp.add_argument("--group", default="stack", choices=["stack", "top", "thread"])
    sp.add_argument("--frames", type=int, default=8)
    sp = add("table", cmd_table, "column stats and rows of a CSV/JSON/unknown-table source")
    sp.add_argument("source")
    sp.add_argument("--grep")
    sp = add("export", cmd_export, "export folded stacks (flame graphs, grep) or any table as CSV/JSON")
    sp.add_argument("source")
    sp.add_argument("--what", default="folded",
                    choices=["folded", "frames", "nodes", "heap", "log", "monitors", "dumps", "threads", "windows"])
    sp.add_argument("--thread")
    sp.add_argument("--out")
    sp = add("sql", cmd_sql, "run a read-only SQL query against the index (REGEXP is available)")
    sp.add_argument("query")
    add("schema", cmd_schema, "print the index schema")
    sp = add("names", cmd_names, "translate Forge SRG names (m_5703_) to Mojang names and back")
    sp.add_argument("terms", nargs="*")
    sp.add_argument("--rebuild", action="store_true", help="reload the mapping files")
    sp = add("modmap", cmd_modmap, "show, rebuild or query the class/package -> mod map")
    sp.add_argument("--rebuild", action="store_true")
    sp.add_argument("--mods-dir")
    sp.add_argument("--lookup", nargs="*")
    sp = add("report", cmd_report, "markdown overview of a capture (or everything): the starting point for analysis")
    sp.add_argument("capture", nargs="?")
    sp.add_argument("--out")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        args.fn(args)
    except BrokenPipeError:
        pass
