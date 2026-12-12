"""Formatting, units and output helpers shared by every command."""

import csv
import io
import json
import re
import sys
import time

# Canonical units stored in the index.
MS = "ms"          # milliseconds of sampled time
BYTES = "bytes"    # bytes (allocated or retained)
COUNT = "count"    # instances, invocations, samples, events
SAMPLES = "samples"


def num(text):
    """Parse '43,016', '1.5', 'n/a' -> float or None."""
    if text is None:
        return None
    t = str(text).strip().replace(",", "").replace(" ", "")
    if not t or t.lower() in ("n/a", "-", "?"):
        return None
    try:
        return float(t)
    except ValueError:
        return None


_UNIT_SCALE = {
    "ns": (MS, 1e-6), "µs": (MS, 1e-3), "us": (MS, 1e-3), "ms": (MS, 1.0), "s": (MS, 1000.0),
    "b": (BYTES, 1.0), "bytes": (BYTES, 1.0), "byte": (BYTES, 1.0), "kb": (BYTES, 1024.0),
    "mb": (BYTES, 1024.0 ** 2), "gb": (BYTES, 1024.0 ** 3), "tb": (BYTES, 1024.0 ** 4),
}


def to_canonical(value, unit):
    """Convert (value, 'kB') -> (bytes, 'bytes'); unknown units pass through as counts."""
    if value is None:
        return None, None
    if not unit:
        return value, COUNT
    key = unit.strip().lower()
    if key in _UNIT_SCALE:
        canon, scale = _UNIT_SCALE[key]
        return value * scale, canon
    return value, unit


def human_bytes(b):
    if b is None:
        return ""
    neg = b < 0
    b = abs(b)
    for u in ("B", "KB", "MB", "GB", "TB"):
        if b < 1024 or u == "TB":
            s = f"{b:.0f} {u}" if u == "B" else f"{b:.2f} {u}"
            return ("-" if neg else "") + s
        b /= 1024.0
    return str(b)


def human_ms(v):
    if v is None:
        return ""
    a = abs(v)
    if a >= 60000:
        return f"{v / 60000:.2f} min"
    if a >= 1000:
        return f"{v / 1000:.2f} s"
    if a >= 1:
        return f"{v:.2f} ms"
    if a >= 0.001:
        return f"{v * 1000:.1f} µs"
    return f"{v * 1e6:.0f} ns" if v else "0"


def fmt(v, unit):
    if v is None:
        return ""
    if unit == BYTES:
        return human_bytes(v)
    if unit == MS:
        return human_ms(v)
    if isinstance(v, float):
        if v == int(v) and abs(v) < 1e15:
            return f"{int(v):,}"
        return f"{v:,.3f}" if abs(v) < 1000 else f"{v:,.0f}"
    if isinstance(v, int):
        return f"{v:,}"
    return str(v)


def pct(part, whole):
    if not whole or part is None:
        return ""
    return f"{100.0 * part / whole:.2f}%"


def local_time(ms, with_date=True):
    if ms is None:
        return ""
    t = time.localtime(ms / 1000.0)
    return time.strftime("%Y-%m-%d %H:%M:%S" if with_date else "%H:%M:%S", t)


def rx(pattern):
    """Case-insensitive regex; plain substrings work as-is."""
    if pattern is None:
        return None
    try:
        return re.compile(pattern, re.I)
    except re.error:
        return re.compile(re.escape(pattern), re.I)


def short_frame(frame, width=110):
    if frame is None:
        return ""
    if len(frame) <= width:
        return frame
    return "…" + frame[-(width - 1):]


def emit(rows, columns, fmt_name="text", title=None, out=None, note=None):
    """Print rows (list of dicts) as an aligned table, CSV, JSON or Markdown.

    columns: list of (key, header) or (key, header, formatter) tuples.
    """
    out = out or sys.stdout
    cols = [c if len(c) == 3 else (c[0], c[1], None) for c in columns]
    if fmt_name == "json":
        payload = {"title": title, "note": note, "rows": [{k: r.get(k) for k, _, _ in cols} for r in rows]}
        out.write(json.dumps(payload, indent=1, default=str) + "\n")
        return
    if fmt_name == "csv":
        w = csv.writer(out)
        w.writerow([h for _, h, _ in cols])
        for r in rows:
            w.writerow([r.get(k) for k, _, _ in cols])
        return

    def cell(r, k, f):
        v = r.get(k)
        if f is not None:
            return f(v, r)
        if v is None:
            return ""
        if isinstance(v, float):
            return fmt(v, None)
        return str(v)

    table = [[cell(r, k, f) for k, _, f in cols] for r in rows]
    headers = [h for _, h, _ in cols]
    if fmt_name == "md":
        if title:
            out.write(f"\n**{title}**\n\n")
        out.write("| " + " | ".join(headers) + " |\n")
        out.write("|" + "|".join("---" for _ in headers) + "|\n")
        for row in table:
            out.write("| " + " | ".join(c.replace("|", "\\|") for c in row) + " |\n")
        if note:
            out.write(f"\n{note}\n")
        return
    widths = [len(h) for h in headers]
    for row in table:
        for i, c in enumerate(row):
            widths[i] = max(widths[i], len(c))
    if title:
        out.write(f"\n== {title}\n")
    out.write("  ".join(h.ljust(widths[i]) for i, h in enumerate(headers)).rstrip() + "\n")
    out.write("  ".join("-" * widths[i] for i in range(len(headers))) + "\n")
    for row in table:
        out.write("  ".join(c.ljust(widths[i]) if i == len(row) - 1 or not _numeric(c) else c.rjust(widths[i])
                            for i, c in enumerate(row)).rstrip() + "\n")
    if note:
        out.write(f"{note}\n")


_NUMERIC = re.compile(r"^-?[\d,.]+( ?(%|ms|s|min|µs|ns|B|KB|MB|GB|TB|/tick|/s|/min))*$")


def _numeric(c):
    return bool(c) and bool(_NUMERIC.match(c.split(" /")[0]))


def to_text(fn, *a, **kw):
    buf = io.StringIO()
    fn(*a, out=buf, **kw)
    return buf.getvalue()
