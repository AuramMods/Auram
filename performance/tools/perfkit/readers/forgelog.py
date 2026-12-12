"""Forge (latest.log, debug.log) and vanilla server logs, optionally gzipped."""

import gzip
import re
from datetime import datetime, timedelta

from .. import modmap, store
from ..util import COUNT

_FORGE = re.compile(r"^\[(\d{2}[A-Za-z]{3}\d{4} \d{2}:\d{2}:\d{2}\.\d{3})\] \[(.+)/(TRACE|DEBUG|INFO|WARN|ERROR|FATAL)\] "
                    r"\[([^\]]*)\]: ?(.*)$")
_VANILLA = re.compile(r"^\[(\d{2}:\d{2}:\d{2})\] \[(.+)/(TRACE|DEBUG|INFO|WARN|ERROR|FATAL)\]: ?(.*)$")
_TAGS = [
    ("cant-keep-up", re.compile(r"Can't keep up!")),
    ("oom", re.compile(r"OutOfMemoryError")),
    ("exception", re.compile(r"(\b\w+(Exception|Error)\b(:|$))|(^\s*at [\w$.]+\()")),
    ("slow", re.compile(r"\b(took|in)\s+[\d,.]+\s*(ms|s|seconds|milliseconds)\b", re.I)),
    ("deadlock", re.compile(r"deadlock", re.I)),
    ("watchdog", re.compile(r"(watchdog|single server tick took)", re.I)),
]
_NORM = [
    (re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.I), "<uuid>"),
    (re.compile(r"0x[0-9a-f]+", re.I), "<hex>"),
    (re.compile(r"@[0-9a-f]{5,}", re.I), "@<id>"),
    (re.compile(r"-?\d+(\.\d+)?"), "#"),
]


def normalize(msg):
    s = msg[:300]
    for pat, rep in _NORM:
        s = pat.sub(rep, s)
    return s


def tag_for(msg, detail):
    for name, pat in _TAGS:
        if pat.search(msg):
            return name
    if detail and ("\tat " in detail or "\n\tat " in detail or "Exception" in detail):
        return "exception"
    return None


def _open(path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", encoding="utf-8", errors="replace")
    return open(path, "r", encoding="utf-8", errors="replace")


class ForgeLog:
    name = "forge-log"
    version = 4

    def sniff(self, path, head):
        name = path.name.lower()
        if not (name.endswith(".log") or name.endswith(".log.gz") or name.endswith(".txt")):
            return False
        if name.endswith(".gz"):
            try:
                head = gzip.decompress(head) if head[:2] == b"\x1f\x8b" else head
            except (OSError, EOFError):
                with gzip.open(path, "rb") as fh:
                    head = fh.read(8192)
        lines = head.decode("utf-8", "replace").splitlines()[:50]
        hits = sum(1 for ln in lines if _FORGE.match(ln) or _VANILLA.match(ln))
        return hits >= 3 or (lines and hits >= max(1, len(lines) // 3))

    def ingest(self, ctx, sid, path):
        con = ctx.con
        res = ctx.resolver()
        known = ctx.known_mods()
        base_date = datetime.fromtimestamp(path.stat().st_mtime).date()
        rows = []
        cur = None
        detail = []
        last_vanilla_s = None
        day_offset = 0

        def flush():
            if cur is None:
                return
            d = ctx.deobf("\n".join(detail[:60])) if detail else None
            cur[10] = len(detail)
            cur[11] = d
            cur[7] = tag_for(cur[8], d)
            rows.append(tuple(cur))

        with _open(path) as fh:
            for lineno, line in enumerate(fh, 1):
                line = line.rstrip("\n")
                fm = _FORGE.match(line)
                vm = None if fm else _VANILLA.match(line)
                if fm or vm:
                    flush()
                    detail = []
                    if fm:
                        ts = datetime.strptime(fm.group(1), "%d%b%Y %H:%M:%S.%f")
                        thread, level, logger_full, msg = fm.group(2), fm.group(3), fm.group(4), fm.group(5)
                    else:
                        t = datetime.strptime(vm.group(1), "%H:%M:%S").time()
                        secs = t.hour * 3600 + t.minute * 60 + t.second
                        if last_vanilla_s is not None and secs < last_vanilla_s - 3600:
                            day_offset += 1
                        last_vanilla_s = secs
                        ts = datetime.combine(base_date, t) + timedelta(days=day_offset)
                        thread, level, logger_full, msg = vm.group(2), vm.group(3), "", vm.group(4)
                    logger = logger_full.rsplit("/", 1)[0] if "/" in logger_full else logger_full
                    mod = modmap.logger_mod(res, logger, known)
                    cur = [sid, lineno, int(ts.timestamp() * 1000), thread, level, logger, mod, None, msg,
                           normalize(msg), 0, None]
                elif cur is not None:
                    detail.append(line)
            flush()
        con.executemany("INSERT INTO log VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", rows)
        if rows:
            store.put_meta(con, sid, {"profiler": "log", "start_ms": rows[0][2], "end_ms": rows[-1][2],
                                      "duration_ms": rows[-1][2] - rows[0][2], "records": len(rows),
                                      "timestamps": "local time of the capturing machine"})
        return {"kind": "log", "unit": COUNT}
