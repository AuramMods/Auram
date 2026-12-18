"""AuramBench half-open windows, indexed in wall seconds alongside Spark and GC."""

import csv
import json
from collections import defaultdict

from .. import store
from ..util import COUNT, MS
from .generic import column_stats


class Trace:
    name = "aurambench"
    version = 2
    headers = {"frames.csv": b"start_ns,end_ns", "ticks.csv": b"start_ns,end_ns",
               "flow.csv": b"time_ns,type,id,submitted_ns,render_ns,phase_ppm,target_hz,refresh_hz,gpu_ns"}

    def sniff(self, path, head):
        return (path.name in self.headers and head.split(b"\n", 1)[0].rstrip() == self.headers[path.name]
                and (path.parent / "window.json").is_file())

    def ingest(self, ctx, sid, path):
        window = json.loads((path.parent / "window.json").read_text(encoding="utf-8"))
        start, end = window["startNs"], window["endNs"]
        if start >= end:
            raise ValueError("invalid AuramBench window")
        buckets = defaultdict(dict)
        previous = None
        count = 0
        metric = path.stem
        with path.open(newline="", encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                stamp = int(row.get("time_ns") or row["start_ns"])
                if not start <= stamp < end:
                    raise ValueError("event outside AuramBench window")
                bucket = buckets[stamp // 1_000_000_000 * 1000]
                count += 1
                if metric == "flow":
                    events = ("R", "G", "H", "produced", "dropped", "failed", "late", "warp_samples")
                    code = int(row["type"])
                    if not 0 <= code < len(events):
                        raise ValueError("unknown AuramFlow event")
                    event = events[code]
                    bucket[event] = bucket.get(event, 0) + 1
                    continue
                duration = int(row["end_ns"]) - stamp
                if duration < 0 or (previous is not None and previous >= stamp):
                    raise ValueError("invalid AuramBench interval")
                if metric == "frames":
                    duration = stamp - previous if previous is not None else None
                previous = stamp
                bucket[metric] = bucket.get(metric, 0) + 1
                if duration is not None:
                    key = "max_frame_ms" if metric == "frames" else "max_tick_ms"
                    bucket[key] = max(bucket.get(key, 0), duration / 1e6)
        rows = [dict(ts_ms=stamp, **values) for stamp, values in sorted(buckets.items())]
        ctx.con.executemany("INSERT INTO table_rows VALUES(?,?,?)",
                            ((sid, index, json.dumps(row)) for index, row in enumerate(rows)))
        column_stats(ctx.con, sid, rows)
        store.put_meta(ctx.con, sid, {"start_ns": start, "end_ns": end, "events": count,
                                      "side": "server" if metric == "ticks" else "client", "buckets": len(rows)})
        return {"kind": metric, "unit": COUNT if metric == "flow" else MS}
