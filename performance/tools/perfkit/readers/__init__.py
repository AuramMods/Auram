"""Reader registry. Each reader decides from the file name and first bytes
whether it understands a file, then writes homogenized rows into the index.

To support a new format: add a module with a class exposing name, version,
sniff(path, head) -> bool and ingest(ctx, source_id, path) -> dict(kind, unit),
then list it in READERS before the generic fallbacks.
"""

from . import spark, jprofiler, forgelog, gclog, jfr, generic, aurambench

READERS = [
    spark.SparkSampler(),
    spark.SparkHeap(),
    jprofiler.JProfilerHtml(),
    jfr.Jfr(),
    gclog.GcLog(),
    forgelog.ForgeLog(),
    aurambench.Trace(),
    generic.Csv(),
    generic.Json(),
    generic.Ignore(),
    generic.Text(),
]

HEAD_BYTES = 65536


def pick(path):
    try:
        with open(path, "rb") as fh:
            head = fh.read(HEAD_BYTES)
    except OSError:
        return None, b""
    for r in READERS:
        try:
            if r.sniff(path, head):
                return r, head
        except Exception:
            continue
    return None, head


def by_name(name):
    for r in READERS:
        if r.name == name:
            return r
    return None
