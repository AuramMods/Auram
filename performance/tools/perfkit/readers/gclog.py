"""JVM unified GC logs (-Xlog:gc*:file=...), G1 and ZGC summary lines."""

import re
from datetime import datetime

from .. import store
from ..util import MS

_LINE = re.compile(r"^(?P<decor>(?:\[[^\]]*\])+)\s*(?:GC\((?P<id>\d+)\)\s*)?(?P<rest>.*)$")
_DECOR = re.compile(r"\[([^\]]*)\]")
_ISO = re.compile(r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?([+-]\d{4}|Z)?$")
_UPTIME = re.compile(r"^([\d.]+)s$")
_LEVELS = {"trace", "debug", "info", "warning", "error"}
_TRANSITION = re.compile(r"(\d+(?:\.\d+)?)([KMG])(?:\(\d+%\))?->(\d+(?:\.\d+)?)([KMG])(?:\(\d+%\))?"
                         r"(?:\((\d+(?:\.\d+)?)([KMG])\))?")
_PAUSE_MS = re.compile(r"([\d.]+)ms\s*$")
_CAUSE = re.compile(r"\(([^()]*)\)")
_SCALE = {"K": 1 / 1024.0, "M": 1.0, "G": 1024.0}


def _mb(v, u):
    return float(v) * _SCALE.get(u, 1.0)


class GcLog:
    name = "gc-log"
    version = 1

    def sniff(self, path, head):
        h = head.decode("utf-8", "replace")
        return ("][gc" in h or "[gc]" in h or "[gc," in h) and "GC(" in h

    def ingest(self, ctx, sid, path):
        con = ctx.con
        rows = []
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                m = _LINE.match(line.strip())
                if not m or m.group("id") is None:
                    continue
                decor = _DECOR.findall(m.group("decor"))
                ts = uptime = None
                tags = None
                for d in decor:
                    d = d.strip()
                    if _ISO.match(d):
                        try:
                            ts = int(datetime.strptime(d[:23], "%Y-%m-%dT%H:%M:%S.%f").timestamp() * 1000)
                        except ValueError:
                            pass
                    elif _UPTIME.match(d):
                        uptime = float(_UPTIME.match(d).group(1))
                    elif d.lower() in _LEVELS:
                        continue
                    elif re.match(r"^[a-z,]+$", d):
                        tags = d
                if tags != "gc":
                    continue
                rest = m.group("rest")
                pm = _PAUSE_MS.search(rest)
                tm = _TRANSITION.search(rest)
                if not pm and not tm:
                    continue
                kind = re.split(r"[(\d]", rest, maxsplit=1)[0].strip()
                causes = [c for c in _CAUSE.findall(rest) if c and not re.match(r"^[\d.]+[KMG]?$", c) and "%" not in c]
                cause = causes[-1] if causes else None
                before = after = heap = None
                if tm:
                    before = _mb(tm.group(1), tm.group(2))
                    after = _mb(tm.group(3), tm.group(4))
                    heap = _mb(tm.group(5), tm.group(6)) if tm.group(5) else None
                pause = float(pm.group(1)) if pm and kind.lower().startswith("pause") else None
                rows.append((sid, ts, uptime, int(m.group("id")), kind, cause, before, after, heap, pause))
        con.executemany("INSERT INTO gc VALUES(?,?,?,?,?,?,?,?,?,?)", rows)
        ts_rows = [r[1] for r in rows if r[1]]
        store.put_meta(con, sid, {"profiler": "gc-log", "events": len(rows),
                                  "start_ms": min(ts_rows) if ts_rows else None,
                                  "end_ms": max(ts_rows) if ts_rows else None})
        return {"kind": "gc", "unit": MS}
