"""Java Flight Recorder files, read through the JDK's `jfr` tool.

Imports execution samples and allocation samples as call trees, plus GC and
monitor-contention events. Allocation samples also become `alloc-sites` heap
rows that keep the allocated class, which call trees drop: one row per thread,
allocating frame and class, with the sample count as instances and the summed
sample weight as bytes. The JDK `jfr` binary is located from PATH,
$JAVA_HOME or /usr/libexec/java_home.
"""

import json
import os
import re
import shutil
import subprocess
from datetime import datetime
from pathlib import Path

from .. import modmap, store
from ..util import BYTES, SAMPLES

EVENTS = ["jdk.ExecutionSample", "jdk.ObjectAllocationSample", "jdk.GarbageCollection", "jdk.JavaMonitorEnter"]


def find_jfr():
    p = shutil.which("jfr")
    if p:
        return p
    jh = os.environ.get("JAVA_HOME")
    if jh and (Path(jh) / "bin" / "jfr").exists():
        return str(Path(jh) / "bin" / "jfr")
    try:
        home = subprocess.run(["/usr/libexec/java_home"], capture_output=True, text=True, timeout=10).stdout.strip()
        if home and (Path(home) / "bin" / "jfr").exists():
            return str(Path(home) / "bin" / "jfr")
    except (OSError, subprocess.SubprocessError):
        pass
    raise RuntimeError("the JDK 'jfr' tool was not found (PATH, JAVA_HOME, /usr/libexec/java_home)")


def _duration_ms(v):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v) / 1e6  # nanoseconds
    m = re.match(r"^PT(?:(\d+)H)?(?:(\d+)M)?(?:([\d.]+)S)?$", str(v))
    if m:
        h, mi, s = m.groups()
        return ((int(h or 0) * 60 + int(mi or 0)) * 60 + float(s or 0)) * 1000.0
    return None


def _time_ms(v):
    if not v:
        return None
    s = str(v)
    try:
        return int(datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp() * 1000)
    except ValueError:
        return None


def _frames(ev):
    st = (ev.get("values") or {}).get("stackTrace") or {}
    out = []
    for fr in st.get("frames") or []:
        meth = fr.get("method") or {}
        typ = (meth.get("type") or {}).get("name", "").replace("/", ".")
        out.append(f"{typ}.{meth.get('name', '')}" if typ else meth.get("name", ""))
    out.reverse()  # root first
    return out


_PRIMITIVES = {"Z": "boolean", "B": "byte", "C": "char", "S": "short", "I": "int", "J": "long", "F": "float",
               "D": "double"}


def _class_name(name):
    """JVM internal names ("[D", "[Ljava/lang/String;", "java/lang/Double") as Java source names."""
    dims = len(name) - len(name.lstrip("["))
    base = name[dims:]
    if dims:
        base = _PRIMITIVES.get(base) or (base[1:-1] if base.startswith("L") and base.endswith(";") else base)
    return base.replace("/", ".") + "[]" * dims


def _thread(ev, key):
    t = (ev.get("values") or {}).get(key) or {}
    return t.get("javaName") or t.get("osName") or "?"


class _Tree:
    def __init__(self):
        self.root = {}

    def add(self, frames, weight):
        node = self.root
        for f in frames:
            child = node.get(f)
            if child is None:
                child = node[f] = [0.0, {}]
            child[0] += weight
            node = child[1]


class Jfr:
    name = "jfr"
    version = 4

    def sniff(self, path, head):
        return head[:4] == b"FLR\x00" or path.suffix.lower() == ".jfr"

    def ingest(self, ctx, sid, path):
        con = ctx.con
        res = ctx.resolver()
        tool = find_jfr()
        summary = subprocess.run([tool, "summary", str(path)], capture_output=True, text=True, timeout=600)
        if summary.returncode != 0:
            raise RuntimeError(f"jfr summary failed: {summary.stderr.strip()[:300]}")
        out = subprocess.run([tool, "print", "--json", "--stack-depth", "96", "--events", ",".join(EVENTS), str(path)],
                             capture_output=True, text=True, timeout=1800)
        if out.returncode != 0:
            raise RuntimeError(f"jfr print failed: {out.stderr.strip()[:300]}")
        events = (json.loads(out.stdout).get("recording") or {}).get("events") or []
        cpu = {}
        alloc = {}
        sites = {}
        gc_rows = []
        mon_rows = []
        times = []
        for ev in events:
            typ = ev.get("type")
            vals = ev.get("values") or {}
            t = _time_ms(vals.get("startTime"))
            if t:
                times.append(t)
            if typ == "jdk.ExecutionSample":
                cpu.setdefault(_thread(ev, "sampledThread"), _Tree()).add([ctx.deobf(f) for f in _frames(ev)], 1.0)
            elif typ == "jdk.ObjectAllocationSample":
                w = vals.get("weight") or 0
                thread = _thread(ev, "eventThread")
                frames = [ctx.deobf(f) for f in _frames(ev)]
                alloc.setdefault(thread, _Tree()).add(frames, float(w))
                cls = _class_name((vals.get("objectClass") or {}).get("name") or "?")
                site = sites.setdefault((thread, frames[-1] if frames else "?", cls), [0, 0.0])
                site[0] += 1
                site[1] += float(w)
            elif typ == "jdk.GarbageCollection":
                gc_rows.append((sid, t, None, vals.get("gcId"), vals.get("name"), vals.get("cause"), None, None, None,
                                _duration_ms(vals.get("sumOfPauses"))))
            elif typ == "jdk.JavaMonitorEnter":
                cls = (((vals.get("monitorClass") or {}).get("name")) or "").replace("/", ".")
                mon_rows.append((sid, None, t, _duration_ms(vals.get("duration")), "Blocked", None, cls,
                                 res.mod(modmap.clean_class(cls)), _thread(ev, "eventThread"),
                                 ((vals.get("previousOwner") or {}).get("javaName"))))
        kind, unit, trees = ("cpu", SAMPLES, cpu) if cpu else ("alloc", BYTES, alloc)
        self._write_trees(con, sid, trees, unit, res)
        if cpu and alloc:
            store.put_meta(con, sid, {"note": "allocation samples also present: their allocated classes are in heap view "
                                              "alloc-sites; record them separately for an allocation call tree"})
        con.executemany("INSERT INTO heap VALUES(?,?,?,?,?,?,?,?)",
                        [(sid, "alloc-sites", f"{cls} <- {top} ({thread})", res.mod(modmap.split_frame(top)[0]), n, w,
                          None, None) for (thread, top, cls), (n, w) in sites.items()])
        con.executemany("INSERT INTO gc VALUES(?,?,?,?,?,?,?,?,?,?)", gc_rows)
        con.executemany("INSERT INTO monitors VALUES(?,?,?,?,?,?,?,?,?,?)", mon_rows)
        store.put_meta(con, sid, {"profiler": "jfr", "mode": kind, "unit": unit,
                                  "start_ms": min(times) if times else None, "end_ms": max(times) if times else None,
                                  "duration_ms": (max(times) - min(times)) if times else None,
                                  "summary": summary.stdout[:20000]})
        return {"kind": kind, "unit": unit}

    def _write_trees(self, con, sid, trees, unit, res):
        node_rows = []
        frame_rows = []
        thread_rows = []
        for thread, tree in trees.items():
            next_id = [0]
            agg_self = {}
            agg_total = {}

            def walk(children, parent, depth, on_path):
                for frame, (total, kids) in children.items():
                    nid = next_id[0]
                    next_id[0] += 1
                    self_v = total - sum(k[0] for k in kids.values())
                    node_rows.append((sid, thread, nid, parent, depth, frame, None, max(self_v, 0.0), total, None, None))
                    agg_self[frame] = agg_self.get(frame, 0.0) + max(self_v, 0.0)
                    if frame not in on_path:
                        agg_total[frame] = agg_total.get(frame, 0.0) + total
                    walk(kids, nid, depth + 1, on_path | {frame})

            walk(tree.root, -1, 0, frozenset())
            thread_rows.append((sid, thread, sum(v[0] for v in tree.root.values()), unit, None, None, None, None, None))
            for frame, tot in agg_total.items():
                cls, method = modmap.split_frame(frame)
                frame_rows.append((sid, thread, frame, cls, method, res.mod(cls), modmap.is_mixin_handler(method),
                                   agg_self.get(frame, 0.0), tot, None, unit, "jfr"))
        con.executemany("INSERT INTO nodes VALUES(?,?,?,?,?,?,?,?,?,?,?)", node_rows)
        con.executemany("INSERT INTO frames VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", frame_rows)
        con.executemany("INSERT INTO threads VALUES(?,?,?,?,?,?,?,?,?)", thread_rows)
