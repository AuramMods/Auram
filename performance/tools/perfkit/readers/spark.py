"""spark profiler files (.sparkprofile sampler data, .sparkheap heap summaries).

Field numbers follow spark's published protobuf schema (spark_sampler.proto,
spark.proto, spark_heap.proto). Units were confirmed against spark 1.10.53's
SamplerMode: execution-mode times are microseconds / 1000 = milliseconds,
allocation-mode times are bytes.
"""

import json
from array import array

from .. import modmap, store
from ..util import BYTES, MS
from ..wire import iter_fields, message, packed_doubles, packed_varints, signed, text

MODES = {0: ("cpu", MS), 1: ("alloc", BYTES)}
PLATFORM_TYPES = {0: "server", 1: "client", 2: "proxy", 3: "application"}
AGG_TYPES = {0: "simple", 1: "ticked"}
GROUPERS = {0: "by-name", 1: "by-pool", 2: "as-one"}


def _usage(b):
    return message(b, {1: ("used", "int"), 2: ("committed", "int"), 3: ("init", "int"), 4: ("max", "int")})


def _rav(b):
    return message(b, {1: ("mean", "double"), 2: ("max", "double"), 3: ("min", "double"),
                       4: ("median", "double"), 5: ("p95", "double")})


def _gc(b):
    return message(b, {1: ("total", "int"), 2: ("avg_time_ms", "double"), 3: ("avg_frequency_ms", "double")})


def _platform_stats(b):
    return message(b, {
        1: ("memory", lambda v: message(v, {1: ("heap", _usage), 2: ("non_heap", _usage)})),
        2: ("gc", ("map", _gc)),
        3: ("uptime_ms", "int"),
        4: ("tps", lambda v: message(v, {1: ("last1m", "double"), 2: ("last5m", "double"), 3: ("last15m", "double")})),
        5: ("mspt", lambda v: message(v, {1: ("last1m", _rav), 2: ("last5m", _rav)})),
        6: ("ping", lambda v: message(v, {1: ("last15m", _rav)})),
        7: ("player_count", "int"),
        8: ("world", lambda v: message(v, {1: ("total_entities", "sint"),
                                           2: ("entity_counts", ("map", lambda x: x))})),
    })


def _cpu_usage(b):
    return message(b, {1: ("last1m", "double"), 2: ("last15m", "double")})


def _system_stats(b):
    return message(b, {
        1: ("cpu", lambda v: message(v, {1: ("threads", "int"), 2: ("process", _cpu_usage),
                                         3: ("system", _cpu_usage), 4: ("model", "str")})),
        2: ("memory", lambda v: message(v, {
            1: ("physical", lambda x: message(x, {1: ("used", "int"), 2: ("total", "int")})),
            2: ("swap", lambda x: message(x, {1: ("used", "int"), 2: ("total", "int")}))})),
        3: ("gc", ("map", _gc)),
        4: ("disk", lambda v: message(v, {1: ("used", "int"), 2: ("total", "int")})),
        5: ("os", lambda v: message(v, {1: ("arch", "str"), 2: ("name", "str"), 3: ("version", "str")})),
        6: ("java", lambda v: message(v, {1: ("vendor", "str"), 2: ("version", "str"),
                                          3: ("vendor_version", "str"), 4: ("vm_args", "str")})),
        7: ("uptime_ms", "int"),
        9: ("jvm", lambda v: message(v, {1: ("name", "str"), 2: ("vendor", "str"), 3: ("version", "str")})),
    })


def _metadata(b):
    return message(b, {
        1: ("creator", lambda v: message(v, {1: ("type", "int"), 2: ("name", "str"), 3: ("uuid", "str")})),
        2: ("start_ms", "int"),
        3: ("interval", "int"),
        4: ("thread_dumper", lambda v: message(v, {1: ("type", "int"), 2: ("ids", "packed_int"),
                                                   3: ("patterns", "repeated_str")})),
        5: ("aggregator", lambda v: message(v, {1: ("type", "int"), 2: ("grouper", "int"),
                                                3: ("tick_threshold", "int"), 4: ("included_ticks", "int")})),
        6: ("comment", "str"),
        7: ("platform", lambda v: message(v, {1: ("type", "int"), 2: ("name", "str"), 3: ("version", "str"),
                                              4: ("minecraft_version", "str"), 7: ("spark_version", "int")})),
        8: ("platform_stats", _platform_stats),
        9: ("system_stats", _system_stats),
        10: ("server_configs", "map_str"),
        11: ("end_ms", "int"),
        12: ("ticks", "int"),
        13: ("sources", ("map", lambda v: message(v, {1: ("name", "str"), 2: ("version", "str")}))),
        14: ("extra", "map_str"),
        15: ("mode", "int"),
        16: ("engine", "int"),
    })


def _window_stats(b):
    return message(b, {1: ("ticks", "sint"), 2: ("cpu_process", "double"), 3: ("cpu_system", "double"),
                       4: ("tps", "double"), 5: ("mspt_median", "double"), 6: ("mspt_max", "double"),
                       7: ("players", "sint"), 8: ("entities", "sint"), 9: ("tile_entities", "sint"),
                       10: ("chunks", "sint"), 11: ("start_ms", "int"), 12: ("end_ms", "int"),
                       13: ("duration_ms", "int")})


class _Node:
    __slots__ = ("cls", "method", "line", "times", "refs", "nested")

    def __init__(self, buf):
        self.cls = ""
        self.method = ""
        self.line = 0
        self.times = None
        self.refs = None
        self.nested = None
        for f, wt, v in iter_fields(buf):
            if f == 3:
                self.cls = text(v)
            elif f == 4:
                self.method = text(v)
            elif f == 6:
                self.line = v
            elif f == 8:
                self.times = packed_doubles(v) if wt == 2 else array("d", [v])
            elif f == 9:
                self.refs = packed_varints(v) if wt == 2 else [v]
            elif f == 2:
                (self.nested if self.nested is not None else self._nest()).append(v)

    def _nest(self):
        self.nested = []
        return self.nested


def _parse_thread(buf):
    name = ""
    flat = []
    times = None
    roots = None
    for f, wt, v in iter_fields(buf):
        if f == 1:
            name = text(v)
        elif f == 3:
            flat.append(v)
        elif f == 4:
            times = packed_doubles(v) if wt == 2 else array("d", [v])
        elif f == 5:
            roots = (roots or []) + (packed_varints(v) if wt == 2 else [v])
    nodes = [_Node(b) for b in flat]
    if roots is None:
        # Legacy layout: thread children are roots with nested children.
        out = []
        stack_roots = []
        for n in nodes:
            stack_roots.append(_flatten_nested(n, out))
        nodes = out
        roots = stack_roots
    return name, times, nodes, roots


def _flatten_nested(node, out):
    idx = len(out)
    out.append(node)
    refs = []
    for child_buf in node.nested or []:
        refs.append(_flatten_nested(_Node(child_buf), out))
    node.refs = refs
    return idx


class SparkSampler:
    name = "spark"
    version = 3

    def sniff(self, path, head):
        return path.suffix.lower() == ".sparkprofile"

    def ingest(self, ctx, sid, path):
        con = ctx.con
        data = path.read_bytes()
        meta = {}
        threads = []
        class_sources = {}
        method_sources = {}
        window_keys = []
        window_stats = {}
        for f, wt, v in iter_fields(data):
            if f == 1:
                meta = _metadata(v)
            elif f == 2:
                threads.append(v)
            elif f == 3 or f == 4:
                k = val = ""
                for ff, _, vv in iter_fields(v):
                    if ff == 1:
                        k = text(vv)
                    elif ff == 2:
                        val = text(vv)
                (class_sources if f == 3 else method_sources)[k] = val
            elif f == 6:
                window_keys.extend(packed_varints(v) if wt == 2 else [v])
            elif f == 7:
                k = None
                st = None
                for ff, wwt, vv in iter_fields(v):
                    if ff == 1:
                        k = signed(vv)
                    elif ff == 2:
                        st = _window_stats(vv)
                window_stats[k] = st

        mode_id = meta.get("mode", 0)
        kind, unit = MODES.get(mode_id, (f"mode-{mode_id}", "unknown"))
        modmap.add_spark_classes(con, class_sources)
        res = ctx.resolver(refresh=True)

        parsed = [_parse_thread(t) for t in threads]
        thread_names = {p[0] for p in parsed}
        process = ("client+integrated-server" if any(n.startswith("Render thread") for n in thread_names)
                   and any(n.startswith("Server thread") for n in thread_names)
                   else "dedicated-server" if any(n.startswith("Server thread") for n in thread_names)
                   else "client" if any(n.startswith("Render thread") for n in thread_names) else "unknown")

        start = meta.get("start_ms")
        end = meta.get("end_ms")
        m = {
            "profiler": "spark", "mode": kind, "unit": unit,
            "interval": meta.get("interval"),
            "interval_unit": "bytes" if kind == "alloc" else "µs",
            "start_ms": start, "end_ms": end,
            "duration_ms": (end - start) if start and end else None,
            "ticks": meta.get("ticks"),
            "process": process,
            "comment": meta.get("comment") or None,
            "engine": {0: "java", 1: "async"}.get(meta.get("engine")) if "engine" in meta else None,
            "windows": ",".join(str(k) for k in window_keys),
            "window_count": len(window_keys),
            "class_sources": len(class_sources),
            "method_sources": len(method_sources),
        }
        plat = meta.get("platform") or {}
        m.update({"platform": PLATFORM_TYPES.get(plat.get("type", 0)), "platform_name": plat.get("name"),
                  "platform_version": plat.get("version"), "minecraft": plat.get("minecraft_version"),
                  "spark_version": plat.get("spark_version")})
        creator = meta.get("creator") or {}
        m["creator"] = creator.get("name")
        agg = meta.get("aggregator") or {}
        m.update({"aggregator": AGG_TYPES.get(agg.get("type", 0)), "thread_grouper": GROUPERS.get(agg.get("grouper", 0)),
                  "tick_threshold_ms": agg.get("tick_threshold"), "included_ticks": agg.get("included_ticks")})
        td = meta.get("thread_dumper") or {}
        m["thread_dumper"] = {0: "all", 1: "specific", 2: "regex"}.get(td.get("type", 0))
        if td.get("patterns"):
            m["thread_patterns"] = ";".join(td["patterns"])
        sysst = meta.get("system_stats") or {}
        cpu = sysst.get("cpu") or {}
        mem = (sysst.get("memory") or {}).get("physical") or {}
        java = sysst.get("java") or {}
        osd = sysst.get("os") or {}
        m.update({"cpu_threads": cpu.get("threads"), "cpu_model": cpu.get("model"),
                  "cpu_process_1m": (cpu.get("process") or {}).get("last1m"),
                  "cpu_process_15m": (cpu.get("process") or {}).get("last15m"),
                  "cpu_system_1m": (cpu.get("system") or {}).get("last1m"),
                  "cpu_system_15m": (cpu.get("system") or {}).get("last15m"),
                  "memory_physical_used": mem.get("used"), "memory_physical_total": mem.get("total"),
                  "os": " ".join(x for x in (osd.get("name"), osd.get("version"), osd.get("arch")) if x) or None,
                  "java": " ".join(x for x in (java.get("vendor"), java.get("version")) if x) or None,
                  "vm_args": java.get("vm_args"), "jvm_uptime_ms": sysst.get("uptime_ms")})
        for name, g in (sysst.get("gc") or {}).items():
            m[f"gc_system:{name}"] = json.dumps(g)
        ps = meta.get("platform_stats") or {}
        heap = (ps.get("memory") or {}).get("heap") or {}
        m.update({"heap_used": heap.get("used"), "heap_committed": heap.get("committed"), "heap_max": heap.get("max"),
                  "platform_uptime_ms": ps.get("uptime_ms"), "player_count": ps.get("player_count")})
        for name, g in (ps.get("gc") or {}).items():
            m[f"gc:{name}"] = json.dumps(g)
        if ps.get("tps"):
            m["tps"] = json.dumps(ps["tps"])
        if ps.get("mspt"):
            m["mspt"] = json.dumps(ps["mspt"])
        world = ps.get("world") or {}
        if world.get("total_entities") is not None:
            m["total_entities"] = world.get("total_entities")
        for k, v in (meta.get("server_configs") or {}).items():
            m[f"server_config:{k}"] = v
        for k, v in (meta.get("extra") or {}).items():
            m[f"extra:{k}"] = v
        srcs = meta.get("sources") or {}
        if srcs:
            m["mods_json"] = json.dumps({k: (v or {}).get("version") for k, v in srcs.items()})
            m["mod_count"] = len(srcs)
        store.put_meta(con, sid, m)

        # Windows
        rows = []
        for k in window_keys:
            st = window_stats.get(k) or {}
            rows.append((sid, st.get("start_ms") or k * 60000, st.get("end_ms") or (k + 1) * 60000,
                         st.get("ticks"), st.get("tps"), st.get("mspt_median"), st.get("mspt_max"),
                         st.get("cpu_process"), st.get("cpu_system"), st.get("players"), st.get("entities"),
                         st.get("tile_entities"), st.get("chunks")))
        con.executemany("INSERT INTO windows VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)", rows)

        thread_rows = []
        tw_rows = []
        node_rows = []
        frame_rows = []
        for name, ttimes, nodes, roots in parsed:
            ttotal = sum(ttimes) if ttimes is not None else None
            totals = [sum(n.times) if n.times is not None else 0.0 for n in nodes]
            if ttotal is None:
                ttotal = sum(totals[r] for r in roots)
            thread_rows.append((sid, name, ttotal, unit, None, None, None, None, None))
            if ttimes is not None:
                for i, k in enumerate(window_keys[:len(ttimes)]):
                    if ttimes[i]:
                        tw_rows.append((sid, name, k * 60000, ttimes[i]))
            agg_self = {}
            agg_total = {}
            # Iterative DFS assigning contiguous ids; dedupe recursion for frame totals.
            next_id = 0
            on_path = {}
            stack = [(r, -1, 0, False) for r in reversed(roots)]
            ids = {}
            deobf = ctx.deobf
            mcache = {}
            while stack:
                idx, parent, depth, leaving = stack.pop()
                n = nodes[idx]
                meth = mcache.get(n.method)
                if meth is None:
                    meth = mcache[n.method] = deobf(n.method)
                frame = f"{n.cls}.{meth}" if n.cls else meth
                if leaving:
                    c = on_path[frame] - 1
                    if c:
                        on_path[frame] = c
                    else:
                        del on_path[frame]
                    continue
                my_id = next_id
                next_id += 1
                ids[idx] = my_id
                total = totals[idx]
                child_sum = sum(totals[c] for c in (n.refs or []))
                self_v = total - child_sum
                if self_v < 1e-9:
                    self_v = 0.0
                win = array("f", n.times).tobytes() if n.times is not None and len(n.times) > 1 else None
                node_rows.append((sid, name, my_id, parent, depth, frame, n.line, self_v, total, None, win))
                agg_self[frame] = agg_self.get(frame, 0.0) + self_v
                if frame not in on_path:
                    agg_total[frame] = agg_total.get(frame, 0.0) + total
                on_path[frame] = on_path.get(frame, 0) + 1
                stack.append((idx, parent, depth, True))
                for c in reversed(n.refs or []):
                    stack.append((c, my_id, depth + 1, False))
            for frame, tot in agg_total.items():
                cls, method = modmap.split_frame(frame)
                mod = res.mod(cls)
                frame_rows.append((sid, name, frame, cls, method, mod, modmap.is_mixin_handler(method),
                                   agg_self.get(frame, 0.0), tot, None, unit, "spark"))
            if len(node_rows) > 200000:
                con.executemany("INSERT INTO nodes VALUES(?,?,?,?,?,?,?,?,?,?,?)", node_rows)
                node_rows = []
        con.executemany("INSERT INTO threads VALUES(?,?,?,?,?,?,?,?,?)", thread_rows)
        con.executemany("INSERT INTO thread_windows VALUES(?,?,?,?)", tw_rows)
        con.executemany("INSERT INTO nodes VALUES(?,?,?,?,?,?,?,?,?,?,?)", node_rows)
        con.executemany("INSERT INTO frames VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", frame_rows)
        return {"kind": kind, "unit": unit}


class SparkHeap:
    name = "spark-heap"
    version = 1

    def sniff(self, path, head):
        return path.suffix.lower() == ".sparkheap"

    def ingest(self, ctx, sid, path):
        con = ctx.con
        res = ctx.resolver()
        data = path.read_bytes()
        rows = []
        for f, wt, v in iter_fields(data):
            if f == 2 and wt == 2:
                e = {}
                strings = []
                ints = []
                for ff, wwt, vv in iter_fields(v):
                    if wwt == 2:
                        strings.append(text(vv))
                    elif wwt == 0:
                        ints.append((ff, vv))
                    e[ff] = vv
                name = text(e[4]) if 4 in e and isinstance(e[4], (bytes, memoryview)) else (strings[0] if strings else "")
                instances = e.get(2) if isinstance(e.get(2), int) else None
                size = e.get(3) if isinstance(e.get(3), int) else None
                cls = modmap.clean_class(name)
                rows.append((sid, "spark-heap", name, res.mod(cls), instances, size, None, None))
            elif f == 1 and wt == 2:
                md = message(v, {2: ("platform", lambda x: message(x, {2: ("name", "str"), 3: ("version", "str"),
                                                                         4: ("minecraft_version", "str")}))})
                store.put_meta(con, sid, {"profiler": "spark", "mode": "heap",
                                          "platform_name": (md.get("platform") or {}).get("name")})
        con.executemany("INSERT INTO heap VALUES(?,?,?,?,?,?,?,?)", rows)
        total = sum(r[5] or 0 for r in rows)
        con.executemany("UPDATE heap SET pct = 100.0 * bytes / ? WHERE source_id=? AND view='spark-heap'",
                        [(total or 1, sid)])
        return {"kind": "heap-classes", "unit": BYTES}
