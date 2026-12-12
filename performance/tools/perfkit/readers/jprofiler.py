"""JProfiler HTML view exports (File > Export > HTML in any view).

Every export has a title, a small settings table (session, export time, JVM
time, thread selection, aggregation level, ...) and a data table after <hr>.
Tree views encode depth as tree-connector images and put
"62.4% - 405 s com.x.Y.method" style text in one cell; table views have <th>
headers. Thread dumps are nested lists, thread history is an SVG timeline.
Unknown views still land in table_rows so nothing is lost.
"""

import hashlib
import html as htmllib
import json
import re
from datetime import datetime

from .. import modmap, store
from ..util import BYTES, COUNT, MS, num, to_canonical

_TITLE = re.compile(r"<title>(.*?)</title>", re.S | re.I)
_SETTING = re.compile(r"<b>(.*?)</b></td>\s*<td>(.*?)</td>", re.S)
_ROW = re.compile(r"<tr[^>]*>(.*?)</tr>", re.S)
_CELL = re.compile(r"<td[^>]*>(.*?)</td>", re.S)
_TH = re.compile(r"<th[^>]*>(.*?)</th>", re.S)
_TREE_IMG = re.compile(r'src="jprofiler_images/tree/([a-z_0-9]+)\.(?:gif|png)"')
_ICON = re.compile(r'src="jprofiler_images/([a-z_0-9]+)\.png"')
_TAGS = re.compile(r"<[^>]+>")
_TREE_TEXT = re.compile(
    r"^(?P<pct>[\d.,]+)\s*%\s*-\s*(?P<val>[\d.,]+)\s*(?P<unit>[A-Za-zµ]+)"
    r"(?:\s*-\s*(?P<cnt>[\d.,]+)\s*(?P<cntu>[A-Za-z.]+))?\s+(?P<name>.+)$")
_VALUE = re.compile(r"^(?P<val>-?[\d.,]+)\s*(?P<unit>[A-Za-zµ]+)?\s*(?:\((?P<pct>[\d.,]+)\s*%\))?")
_CLASSES_SUFFIX = re.compile(r"^(?P<name>.*?)\s*\[(?P<n>[\d,]+) classes?\]$")
_TOTAL_ROW = re.compile(r"^Total( from [\d,]+ rows)?:?$", re.I)
_SVG_TEXT = re.compile(r'<text x="([-\d.]+)" y="[-\d.]+"(?: transform="translate\(([-\d.]+),([-\d.]+)\)")?[^>]*>([^<]*)</text')
_STATE_COLORS = {"ff009d00": "runnable", "ffcc9d00": "waiting", "ffcc0000": "blocked", "ff66cccc": "net-io",
                 "rgb(0,157,0)": "runnable", "rgb(204,157,0)": "waiting", "rgb(204,0,0)": "blocked",
                 "rgb(102,204,204)": "net-io"}

VIEW_KINDS = {
    "hot spots": "cpu-hotspots",
    "call tree": "cpu-tree",
    "allocation hot spots": "alloc-hotspots",
    "allocation call tree": "alloc-tree",
    "heap walker - allocations": "heap-alloc-tree",
    "all objects": "all-objects",
    "recorded objects": "recorded-objects",
    "heap walker - classes": "heap-classes",
    "heap walker - biggest objects": "biggest-objects",
    "monitor history": "monitor-history",
    "thread dumps": "thread-dumps",
    "thread history": "thread-history",
}


def clean(fragment):
    s = fragment.replace("<wbr />", "").replace("<wbr/>", "")
    s = _TAGS.sub(" ", s)
    s = htmllib.unescape(s).replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip()


def parse_export_time(s):
    s = re.sub(r"\s+[A-Z]{2,5}$", "", s.strip())
    for fmt in ("%B %d, %Y, %I:%M:%S %p", "%b %d, %Y, %I:%M:%S %p", "%B %d, %Y %I:%M:%S %p"):
        try:
            return int(datetime.strptime(s, fmt).timestamp() * 1000)
        except ValueError:
            continue
    return None


def parse_clock(s):
    """'07:18' -> 438 s, '1:02:03' -> 3723 s, '27:07.800' -> 1627.8 s."""
    if not s:
        return None
    parts = s.strip().split(":")
    try:
        vals = [float(p) for p in parts]
    except ValueError:
        return None
    total = 0.0
    for v in vals:
        total = total * 60 + v
    return total


class JProfilerHtml:
    name = "jprofiler"
    version = 5

    def sniff(self, path, head):
        if path.suffix.lower() not in (".html", ".htm"):
            return False
        h = head.decode("utf-8", "replace")
        return "jprofiler_images/" in h or ("<b>Session:</b>" in h and "<b>JVM time:</b>" in h)

    def ingest(self, ctx, sid, path):
        con = ctx.con
        s = path.read_text(encoding="utf-8", errors="replace")
        title_m = _TITLE.search(s)
        title = clean(title_m.group(1)) if title_m else path.stem
        hr = s.find("<hr")
        head = s[:hr] if hr >= 0 else s[:5000]
        body = s[hr:] if hr >= 0 else s
        settings = {}
        for k, v in _SETTING.findall(head):
            key = clean(k).rstrip(":").strip().lower()
            settings[key] = clean(v)
        kind = VIEW_KINDS.get(title.lower(), "jprofiler-table")
        export_ms = parse_export_time(settings.get("time of export", ""))
        jvm_s = parse_clock(settings.get("jvm time"))
        m = {"profiler": "jprofiler", "view": title, "export_ms": export_ms, "jvm_time_s": jvm_s,
             "jvm_start_ms": int(export_ms - jvm_s * 1000) if export_ms and jvm_s is not None else None}
        for k, v in settings.items():
            m["setting:" + k] = v
        agg = settings.get("aggregation level", "").lower()
        ctx_res = ctx.resolver()

        self.saw_packages = False
        self.deobf = ctx.deobf
        if kind == "thread-dumps":
            unit = self._dumps(con, sid, body)
        elif kind == "thread-history":
            unit = self._history(con, sid, body, m)
        else:
            unit = self._table(con, sid, body, kind, agg, settings, ctx_res, m)
        store.put_meta(con, sid, m)
        if kind in ("all-objects", "recorded-objects", "heap-classes"):
            agg = agg or ("packages" if self.saw_packages else "classes")
            kind = f"{kind}:{agg}"
        # Fingerprint the data only: re-exports of the same view differ just in export time.
        fp = hashlib.sha1((title + "\0" + body).encode("utf-8", "replace")).hexdigest()
        return {"kind": kind, "unit": unit, "fingerprint": fp}

    # -- tables and trees ---------------------------------------------------
    def _table(self, con, sid, body, kind, agg, settings, res, m):
        headers = [clean(h) for h in _TH.findall(body)]
        rows = []
        for rm in _ROW.finditer(body):
            row_html = rm.group(1)
            if "<th" in row_html:
                continue
            cells = _CELL.findall(row_html)
            if not cells:
                continue
            first = cells[0]
            tree = _TREE_IMG.findall(first)
            icons = [i for i in _ICON.findall(first) if not i.startswith("pixel_")]
            depth = max(len(tree) - 1, 0)
            expander = tree[-1] if tree else ""
            texts = [clean(c) for c in cells]
            rows.append({"depth": depth, "expander": expander, "icon": icons[0] if icons else "",
                         "cells": texts})
        thread = settings.get("thread selection") or "(all)"
        if thread.lower() == "all thread groups":
            thread = "(all)"
        status = settings.get("thread status")
        if status:
            m["thread_status"] = status
        unit = None
        raw = []
        if headers and len(headers) > 1:
            unit = self._columns(con, sid, rows, headers, kind, thread, res, raw)
        else:
            unit = self._tree(con, sid, rows, kind, thread, res, raw, m)
        con.executemany("INSERT INTO table_rows VALUES(?,?,?)",
                        [(sid, i, json.dumps(r)) for i, r in enumerate(raw)])
        return unit

    def _columns(self, con, sid, rows, headers, kind, thread, res, raw):
        hdr = [h.lower() for h in headers]
        unit = None
        frames = []
        heap = []
        monitors = []
        for r in rows:
            cells = r["cells"]
            if len(cells) < 2:
                continue
            rec = {"depth": r["depth"], "icon": r["icon"]}
            for i, h in enumerate(headers):
                if i < len(cells):
                    rec[h or f"col{i}"] = cells[i]
            raw.append(rec)
            if any(_TOTAL_ROW.match(c) for c in cells[:2]):
                rec["total_row"] = True
                continue
            if kind == "monitor-history":
                monitors.append(self._monitor(sid, dict(zip(hdr, cells)), res))
                continue
            if r["depth"] > 0:
                continue  # expanded back traces / children: kept in table_rows only
            name_i = next((i for i, h in enumerate(hdr) if h in ("hot spot", "name", "object")), 1)
            name = self.deobf(cells[name_i]) if name_i < len(cells) else ""
            vals = {}
            for i, h in enumerate(hdr):
                if i == name_i or i >= len(cells) or not h:
                    continue
                vm = _VALUE.match(cells[i])
                if vm:
                    v = num(vm.group("val"))
                    v, u = to_canonical(v, vm.group("unit"))
                    vals[h] = (v, u, num(vm.group("pct")))
            if kind in ("cpu-hotspots", "alloc-hotspots"):
                main_key = next((h for h in hdr if h.startswith("self")), None)
                v, u, p = vals.get(main_key, (None, None, None))
                cnt_key = next((h for h in hdr if h in ("invocations", "allocations")), None)
                cnt = vals.get(cnt_key, (None,))[0] if cnt_key else None
                unit = u or unit
                cls, method = modmap.split_frame(name)
                frames.append((sid, thread, name, cls, method, res.mod(cls), modmap.is_mixin_handler(method),
                               v, None, cnt, u, "jprofiler-" + kind))
            elif kind.startswith(("all-objects", "recorded-objects", "heap-classes", "biggest-objects")) \
                    or "instance count" in hdr:
                cm = _CLASSES_SUFFIX.match(name)
                classes = int(num(cm.group("n"))) if cm else None
                clean_name = cm.group("name") if cm else name
                inst = vals.get("instance count", (None, None, None))
                size = vals.get("size") or vals.get("retained size") or vals.get("shallow size") or (None, None, None)
                view = kind
                if classes is not None:
                    self.saw_packages = True
                heap.append((sid, view, clean_name, modmap.name_mod(res, clean_name), inst[0], size[0],
                             size[2] if size[2] is not None else inst[2], classes))
                unit = BYTES
        if frames:
            con.executemany("INSERT INTO frames VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", frames)
        if heap:
            con.executemany("INSERT INTO heap VALUES(?,?,?,?,?,?,?,?)", heap)
        if monitors:
            con.executemany("INSERT INTO monitors VALUES(?,?,?,?,?,?,?,?,?,?)", monitors)
            unit = MS
        return unit or COUNT

    def _monitor(self, sid, rec, res):
        t = rec.get("time", "")
        jvm = parse_clock(t.split("[", 1)[0].strip())
        wall = None
        wm = re.search(r"\[(.*?)\]", t)
        if wm:
            wall = parse_export_time(wm.group(1))
        dm = _VALUE.match(rec.get("duration", "") or "")
        dur = None
        if dm:
            dur, _ = to_canonical(num(dm.group("val")), dm.group("unit") or "ms")
        cls = rec.get("monitor class", "")
        strip = lambda x: re.sub(r"\s*\(\d+\)\s*(\[[^\]]*\])?$", "", x or "").strip()
        return (sid, jvm * 1000 if jvm is not None else None, wall, dur, rec.get("type", "").strip(),
                rec.get("monitor id"), cls, modmap.name_mod(res, cls),
                strip(rec.get("waiting thread")), strip(rec.get("owning thread")))

    def _tree(self, con, sid, rows, kind, thread, res, raw, m):
        unit = None
        nodes = []
        stack = []  # (depth, id)
        totals = {}
        children = {}
        expanders = {}
        parsed = []
        for r in rows:
            text = r["cells"][0] if r["cells"] else ""
            tm = _TREE_TEXT.match(text)
            rec = {"depth": r["depth"], "icon": r["icon"], "expander": r["expander"], "text": text}
            raw.append(rec)
            if not tm or _TOTAL_ROW.match(tm.group("name").strip()):
                continue
            v, u = to_canonical(num(tm.group("val")), tm.group("unit"))
            unit = u or unit
            cnt = num(tm.group("cnt")) if tm.group("cnt") else None
            depth = r["depth"]
            while stack and stack[-1][0] >= depth:
                stack.pop()
            parent = stack[-1][1] if stack else -1
            nid = len(parsed)
            stack.append((depth, nid))
            parsed.append((nid, parent, depth, self.deobf(tm.group("name").strip()), v, cnt))
            totals[nid] = v or 0.0
            children.setdefault(parent, []).append(nid)
            expanders[nid] = r["expander"]
        incomplete = any(e.endswith("plus_18") for e in expanders.values())
        m["tree_complete"] = 0 if incomplete else 1
        agg_total = {}
        agg_self = {}
        agg_cnt = {}
        path_frames = {}
        for nid, parent, depth, name, v, cnt in parsed:
            kids = children.get(nid, [])
            collapsed = expanders.get(nid, "").endswith("plus_18")
            self_v = None if collapsed else max((v or 0.0) - sum(totals[k] for k in kids), 0.0)
            nodes.append((sid, thread, nid, parent, depth, name, None, self_v, v, cnt, None))
            ancestors = path_frames.get(parent, frozenset())
            path_frames[nid] = ancestors | {name}
            if name not in ancestors:
                agg_total[name] = agg_total.get(name, 0.0) + (v or 0.0)
                if cnt is not None:
                    agg_cnt[name] = agg_cnt.get(name, 0.0) + cnt
            if self_v is not None:
                agg_self[name] = agg_self.get(name, 0.0) + self_v
        con.executemany("INSERT INTO nodes VALUES(?,?,?,?,?,?,?,?,?,?,?)", nodes)
        frames = []
        for name, tot in agg_total.items():
            cls, method = modmap.split_frame(name)
            frames.append((sid, thread, name, cls, method, res.mod(cls), modmap.is_mixin_handler(method),
                           agg_self.get(name), tot, agg_cnt.get(name), unit, "jprofiler-" + kind))
        con.executemany("INSERT INTO frames VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", frames)
        return unit or COUNT

    # -- thread dumps -------------------------------------------------------
    def _dumps(self, con, sid, body):
        rows = []
        parts = re.split(r"<p>Thread dump taken at <b>(.*?)</b>:?</p>", body)
        # parts = [pre, label1, content1, label2, content2, ...]
        for i in range(1, len(parts) - 1, 2):
            label = clean(parts[i])
            content = parts[i + 1]
            events = []
            for gm in re.finditer(r"Thread group <b>\s*(.*?)</b>", content, re.S):
                events.append((gm.start(), "group", clean(gm.group(1))))
            for tm in re.finditer(r'<li style="list-style-image: url\(jprofiler_images/(\w+)\.png\);">'
                                  r"Thread <b>\s*(.*?)</b>:(.*?)(?=<li |</ul>|$)", content, re.S):
                events.append((tm.start(), "thread", tm))
            events.sort(key=lambda e: e[0])
            group = ""
            for _, typ, val in events:
                if typ == "group":
                    group = val
                    continue
                color, name, stack_html = val.group(1), clean(val.group(2)), val.group(3)
                frames = [self.deobf(clean(f)) for f in re.findall(r"at (.*?)<br\s*/?>", stack_html, re.S)]
                rows.append((sid, label, group, name, _STATE_COLORS.get(color, color),
                             frames[0] if frames else "", "\n".join(frames)))
        con.executemany("INSERT INTO dumps VALUES(?,?,?,?,?,?,?)", rows)
        return COUNT

    # -- thread history (SVG timeline) -------------------------------------
    def _history(self, con, sid, body, m):
        groups = re.finditer(r'<g transform="translate\(([-\d.]+),([-\d.]+)\)"[^>]*>(.*?)</g\s*>', body, re.S)
        names = {}
        segs = {}
        axis = []
        name_parts = {}
        for g in groups:
            x, y, inner = float(g.group(1)), float(g.group(2)), g.group(3)
            if x < 100 and y > 0:
                for tx, _, ty, t in _SVG_TEXT.findall(inner):
                    name_parts.setdefault(y + float(ty or 0), []).append((float(tx), t))
            elif x >= 100 and y == 0:
                for tx, _, _, t in _SVG_TEXT.findall(inner):
                    sec = parse_clock(t)
                    if sec is not None:
                        axis.append((float(tx), sec))
            elif x >= 100 and y > 0:
                for _x, w, fill in re.findall(
                        r'<rect x="([-\d.]+)" y="[-\d.]+" width="([-\d.]+)" style="[^"]*?fill:(rgb\([^)]*\))', inner):
                    state = _STATE_COLORS.get(fill)
                    if state:
                        d = segs.setdefault(y, {})
                        d[state] = d.get(state, 0.0) + float(w)
        for y, parts in name_parts.items():
            names[y] = re.sub(r"\s+", " ", "".join(t for _, t in sorted(parts))).strip()
        px_per_s = None
        if len(axis) >= 2:
            axis.sort()
            (x0, s0), (x1, s1) = axis[0], axis[-1]
            if s1 > s0:
                px_per_s = (x1 - x0) / (s1 - s0)
        m["px_per_second"] = px_per_s
        scale = (1.0 / px_per_s) if px_per_s else 1.0
        unit = "s" if px_per_s else "px"
        rows = []
        for y, states in segs.items():
            name = names.get(y) or f"row@{y:g}"
            tid = grp = None
            nm = re.match(r"^(.*?)\s*\((\d+)\)\s*(?:\[([^\]]*)\])?\s*$", name)
            if nm:
                name, tid, grp = nm.group(1), nm.group(2), nm.group(3)
            tot = sum(states.values()) * scale
            rows.append((sid, name, tot, unit, states.get("runnable", 0) * scale, states.get("waiting", 0) * scale,
                         states.get("blocked", 0) * scale, states.get("net-io", 0) * scale,
                         json.dumps({"thread_id": tid, "group": grp})))
        con.executemany("INSERT INTO threads VALUES(?,?,?,?,?,?,?,?,?)", rows)
        return unit
