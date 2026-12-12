"""Fallback readers: CSV/TSV tables, JSON, plain text, and files to skip.

Generic tables get per-column statistics (min, p50, p95, p99, max, mean), so a
frame-time CSV yields percentiles without a dedicated reader.
"""

import csv
import json
import math

from .. import store
from ..util import COUNT, num

MAX_ROWS = 250000
MAX_LINES = 250000
IGNORE_EXT = {".png", ".gif", ".jpg", ".jpeg", ".webp", ".bmp", ".ico", ".svg", ".css", ".js", ".ds_store",
              ".zip", ".7z", ".tar", ".tgz", ".jar", ".class", ".sqlite", ".db", ".wal", ".shm", ".hprof",
              ".jps", ".snapshot", ".mp4", ".mov"}


def _percentile(sorted_vals, p):
    if not sorted_vals:
        return None
    k = (len(sorted_vals) - 1) * p
    lo = math.floor(k)
    hi = math.ceil(k)
    if lo == hi:
        return sorted_vals[int(k)]
    return sorted_vals[lo] + (sorted_vals[hi] - sorted_vals[lo]) * (k - lo)


def column_stats(con, sid, rows):
    if not rows:
        return
    cols = []
    for r in rows:
        for k in r.keys():
            if k not in cols:
                cols.append(k)
    out = []
    for c in cols:
        vals = [r.get(c) for r in rows if r.get(c) not in (None, "")]
        nums = sorted(v for v in (num(x) if not isinstance(x, (int, float)) else float(x) for x in vals)
                      if v is not None)
        numeric = len(nums) >= max(1, int(0.9 * len(vals)))
        sample = json.dumps(vals[:3], default=str)[:200]
        if numeric and nums:
            out.append((sid, c, len(vals), 1, nums[0], _percentile(nums, 0.5), _percentile(nums, 0.95),
                        _percentile(nums, 0.99), nums[-1], sum(nums) / len(nums), sample))
        else:
            out.append((sid, c, len(vals), 0, None, None, None, None, None, None, sample))
    con.executemany("INSERT INTO table_columns VALUES(?,?,?,?,?,?,?,?,?,?,?)", out)


class Csv:
    name = "csv"
    version = 2

    def sniff(self, path, head):
        return path.suffix.lower() in (".csv", ".tsv")

    def ingest(self, ctx, sid, path):
        delim = "\t" if path.suffix.lower() == ".tsv" else ","
        with open(path, newline="", encoding="utf-8", errors="replace") as fh:
            raw = []
            for i, r in enumerate(csv.reader(fh, delimiter=delim)):
                if i > MAX_ROWS:
                    break
                raw.append(r)
        header_line = None
        if raw and any(num(c) is not None for c in raw[0]):
            # A numeric cell means the first line is data or a version stamp, not column names.
            header_line = delim.join(raw[0])
            width = max(len(r) for r in raw)
            names = [f"col{i + 1}" for i in range(width)]
            body = raw[1:] if not all(num(c) is not None for c in raw[0]) else raw
        else:
            names = raw[0] if raw else []
            body = raw[1:]
        rows = [{names[i] if i < len(names) else f"col{i + 1}": v for i, v in enumerate(r)} for r in body]
        ctx.con.executemany("INSERT INTO table_rows VALUES(?,?,?)",
                            [(sid, i, json.dumps(r)) for i, r in enumerate(rows)])
        column_stats(ctx.con, sid, rows)
        store.put_meta(ctx.con, sid, {"rows": len(rows), "truncated": 1 if len(rows) >= MAX_ROWS else 0,
                                      "first_line": header_line})
        return {"kind": "table", "unit": COUNT}


def _flatten(prefix, obj, out, depth=0):
    if depth > 6 or len(out) > 2000:
        return
    if isinstance(obj, dict):
        for k, v in obj.items():
            _flatten(f"{prefix}.{k}" if prefix else str(k), v, out, depth + 1)
    elif isinstance(obj, list):
        if obj and all(isinstance(x, (int, float)) for x in obj[:50]):
            out[prefix] = f"[{len(obj)} numbers]"
        else:
            out[prefix] = f"[{len(obj)} items]"
    else:
        out[prefix] = obj


class Json:
    name = "json"
    version = 1

    def sniff(self, path, head):
        return path.suffix.lower() in (".json", ".jsonl", ".ndjson")

    def ingest(self, ctx, sid, path):
        con = ctx.con
        txt = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix.lower() in (".jsonl", ".ndjson"):
            data = [json.loads(line) for line in txt.splitlines() if line.strip()]
        else:
            data = json.loads(txt)
        tables = []
        if isinstance(data, list) and data and isinstance(data[0], dict):
            tables.append(("", data))
        elif isinstance(data, dict):
            for k, v in data.items():
                if isinstance(v, list) and v and isinstance(v[0], dict):
                    tables.append((k, v))
        rows = []
        for name, tbl in tables:
            for r in tbl[:MAX_ROWS]:
                flat = {}
                _flatten("", r, flat)
                if name:
                    flat = {"_table": name, **flat}
                rows.append(flat)
        con.executemany("INSERT INTO table_rows VALUES(?,?,?)",
                        [(sid, i, json.dumps(r, default=str)) for i, r in enumerate(rows)])
        column_stats(con, sid, rows)
        flat = {}
        if isinstance(data, dict):
            _flatten("", {k: v for k, v in data.items() if not (isinstance(v, list) and v and isinstance(v[0], dict))},
                     flat)
        store.put_meta(con, sid, {f"json:{k}": (json.dumps(v) if not isinstance(v, str) else v)[:2000]
                                  for k, v in list(flat.items())[:500]})
        return {"kind": "json", "unit": COUNT}


class Ignore:
    name = "ignore"
    version = 1

    def sniff(self, path, head):
        return path.name.lower() == ".ds_store" or path.suffix.lower() in IGNORE_EXT


class Text:
    name = "text"
    version = 1

    def sniff(self, path, head):
        if not head:
            return False
        sample = head[:8192]
        if b"\x00" in sample:
            return False
        try:
            sample.decode("utf-8")
        except UnicodeDecodeError:
            return False
        return True

    def ingest(self, ctx, sid, path):
        rows = []
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            for i, line in enumerate(fh, 1):
                if i > MAX_LINES:
                    break
                rows.append((sid, i, line.rstrip("\n")[:2000]))
        ctx.con.executemany("INSERT INTO text_lines VALUES(?,?,?)", rows)
        store.put_meta(ctx.con, sid, {"lines": len(rows)})
        return {"kind": "text", "unit": COUNT}
