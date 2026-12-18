"""Shared lookups: resolving sources, normalization and call-tree loading."""

from array import array
from pathlib import Path

from . import store
from .util import BYTES, MS, fmt


class Src:
    def __init__(self, con, row):
        self.row = row
        self.id = row["id"]
        self.rel = row["rel"]
        self.capture = row["capture"]
        self.reader = row["reader"]
        self.kind = row["kind"]
        self.unit = row["unit"]
        self.meta = store.get_meta(con, self.id)
        if self.meta.get("creator") == "AuramBench":
            self.meta.pop("ticks", None)
            self.meta.pop("frames", None)
            side = self.meta.get("platform")
            if side not in ("client", "server"):
                return
            trace = "frames" if side == "client" else "ticks"
            other = con.execute("SELECT id FROM sources WHERE path=? AND reader='aurambench' AND status='ok'",
                                (str(Path(row["path"]).with_name(trace + ".csv")),)).fetchone()
            if other:
                meta = store.get_meta(con, other[0])
                suffix = f" {side} {meta['start_ns']}..{meta['end_ns']}"
                if meta["side"] == side and int(meta["events"]) > 0 and self.meta.get("comment", "").endswith(suffix):
                    self.meta[trace] = meta["events"]
                    self.meta["normalizer_source"] = f"#{other[0]} {trace}.csv"

    @property
    def ticks(self):
        v = self.meta.get("ticks")
        return int(v) if v not in (None, "", "0") else None

    @property
    def duration_ms(self):
        v = self.meta.get("duration_ms")
        return float(v) if v not in (None, "") else None

    def label(self):
        return f"#{self.id} {self.rel}"


def duplicates(con):
    """{source_id: id of the first source with identical content}."""
    first = {}
    dup = {}
    for r in con.execute("SELECT m.source_id sid, m.value h FROM meta m JOIN sources s ON s.id=m.source_id "
                         "WHERE m.key='sha1' AND s.status='ok' ORDER BY m.source_id"):
        if r["h"] in first:
            dup[r["sid"]] = first[r["h"]]
        else:
            first[r["h"]] = r["sid"]
    return dup


def all_sources(con, capture=None, kinds=None, readers=None, unique=False):
    q = "SELECT * FROM sources WHERE status='ok'"
    args = []
    if capture:
        q += " AND capture LIKE ?"
        args.append(capture)
    if kinds:
        q += " AND (" + " OR ".join("kind LIKE ?" for _ in kinds) + ")"
        args += [k.replace("*", "%") for k in kinds]
    if readers:
        q += " AND reader IN (" + ",".join("?" for _ in readers) + ")"
        args += list(readers)
    q += " ORDER BY capture, rel"
    out = [Src(con, r) for r in con.execute(q, args)]
    if unique:
        dup = duplicates(con)
        out = [s for s in out if s.id not in dup]
    return out


def source(con, spec):
    """Resolve '#3', '3', a path, or a unique case-insensitive substring of the relative path."""
    s = str(spec).strip().lstrip("#")
    if s.isdigit():
        row = con.execute("SELECT * FROM sources WHERE id=?", (int(s),)).fetchone()
        if row:
            return Src(con, row)
    rows = con.execute("SELECT * FROM sources WHERE status='ok' AND (path=? OR rel=?)", (spec, spec)).fetchall()
    if len(rows) == 1:
        return Src(con, rows[0])
    rows = con.execute("SELECT * FROM sources WHERE status='ok' AND rel LIKE ? ORDER BY rel", (f"%{s}%",)).fetchall()
    if len(rows) == 1:
        return Src(con, rows[0])
    if not rows:
        raise SystemExit(f"no ingested source matches {spec!r}; run `perf inventory` (and `perf ingest`)")
    exact = [r for r in rows if r["rel"].rsplit("/", 1)[-1].lower() == s.lower()]
    if len(exact) == 1:
        return Src(con, exact[0])
    listing = "\n  ".join(f"#{r['id']} {r['rel']}" for r in rows[:30])
    raise SystemExit(f"{spec!r} matches {len(rows)} sources; use an id:\n  {listing}")


def factor(src, per):
    """Return (multiplier, suffix) to express a source's totals per tick/second/minute."""
    per = per or "auto"
    if per == "auto":
        per = "frame" if src.meta.get("frames") else "tick" if src.ticks else "total"
    if per == "frame":
        frames = int(src.meta.get("frames", 0))
        if not frames:
            raise SystemExit(f"{src.label()} needs its matching AuramBench frames.csv for --per frame")
        return 1.0 / frames, "/frame"
    if per == "tick":
        if not src.ticks:
            raise SystemExit(f"{src.label()} has no tick count; use --per total or --per sec")
        return 1.0 / src.ticks, "/tick"
    if per in ("sec", "s", "second"):
        if not src.duration_ms:
            raise SystemExit(f"{src.label()} has no duration; use --per total")
        return 1000.0 / src.duration_ms, "/s"
    if per in ("min", "minute"):
        if not src.duration_ms:
            raise SystemExit(f"{src.label()} has no duration; use --per total")
        return 60000.0 / src.duration_ms, "/min"
    return 1.0, ""


def vfmt(unit, suffix=""):
    return lambda v, r=None: (fmt(v, unit) + suffix) if v is not None else ""


def thread_filter_sql(thread_rx, col="thread"):
    if not thread_rx:
        return "", []
    return f" AND {col} REGEXP ?", [thread_rx]


def thread_total(con, sid, thread_rx=None):
    sql, args = thread_filter_sql(thread_rx)
    r = con.execute(f"SELECT SUM(total) FROM threads WHERE source_id=?{sql}", [sid] + args).fetchone()[0]
    if r is None:
        r = con.execute(f"SELECT SUM(self) FROM frames WHERE source_id=?{sql}", [sid] + args).fetchone()[0]
    return r


class Tree:
    """In-memory call tree for one source (optionally filtered to threads)."""

    def __init__(self, con, sid, thread_rx=None):
        sql, args = thread_filter_sql(thread_rx)
        self.nodes = {}
        self.children = {}
        self.roots = []
        for r in con.execute(f"SELECT thread, id, parent, frame, self, total, count, windows FROM nodes "
                             f"WHERE source_id=?{sql} ORDER BY thread, id", [sid] + args):
            key = (r["thread"], r["id"])
            parent = (r["thread"], r["parent"]) if r["parent"] is not None and r["parent"] >= 0 else None
            self.nodes[key] = {"thread": r["thread"], "frame": r["frame"], "self": r["self"] or 0.0,
                               "total": r["total"] or 0.0, "count": r["count"], "parent": parent,
                               "windows": r["windows"]}
            if parent is None:
                self.roots.append(key)
            else:
                self.children.setdefault(parent, []).append(key)

    def ancestors_match(self, key, pattern):
        p = self.nodes[key]["parent"]
        while p is not None:
            if pattern.search(self.nodes[p]["frame"]):
                return True
            p = self.nodes[p]["parent"]
        return False

    def path(self, key):
        out = []
        while key is not None:
            out.append(self.nodes[key]["frame"])
            key = self.nodes[key]["parent"]
        out.reverse()
        return out

    def windows(self, key):
        blob = self.nodes[key]["windows"]
        if not blob:
            return None
        a = array("f")
        a.frombytes(blob)
        return list(a)


def merged_subtree(tree, keys):
    """Merge several nodes' subtrees by frame path -> nested dict {frame: [total, self, children]}."""
    root = {}

    def add(node_key, into):
        n = tree.nodes[node_key]
        slot = into.get(n["frame"])
        if slot is None:
            slot = into[n["frame"]] = [0.0, 0.0, {}]
        slot[0] += n["total"]
        slot[1] += n["self"]
        for c in tree.children.get(node_key, []):
            add(c, slot[2])

    for k in keys:
        add(k, root)
    return root


def inverted(tree, keys, depth):
    """Callers view: {frame: [total, {caller: [total, {...}]}]} walking up from each key."""
    root = {}
    for k in keys:
        n = tree.nodes[k]
        slot = root.setdefault(n["frame"], [0.0, {}])
        slot[0] += n["total"]
        cur = slot
        p = n["parent"]
        d = 0
        while p is not None and d < depth:
            pf = tree.nodes[p]["frame"]
            nxt = cur[1].setdefault(pf, [0.0, {}])
            nxt[0] += n["total"]
            cur = nxt
            p = tree.nodes[p]["parent"]
            d += 1
    return root


UNIT_NAMES = {MS: "sampled time", BYTES: "allocated bytes", "samples": "samples", "count": "count"}
