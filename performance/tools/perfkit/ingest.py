"""Walk the benchmarks folder and keep the index in step with it."""

import hashlib
import os
import sys
import time
import traceback
from pathlib import Path

from . import mappings, modmap, readers, store

# Hidden folders, and "analysis" folders that hold agents' notes about captures.
SKIP_DIRS = {"analysis", "__pycache__"}


class Context:
    def __init__(self, con, root):
        self.con = con
        self.root = root
        self._res = None
        self._known = None
        self.deobf = mappings.Deobf(con)

    def resolver(self, refresh=False):
        if self._res is None or refresh:
            self._res = modmap.Resolver(self.con)
        return self._res

    def known_mods(self):
        if self._known is None:
            self._known = {r[0].lower() for r in self.con.execute("SELECT DISTINCT mod FROM modmap") if r[0]}
        return self._known


def walk(root):
    root = Path(root)
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS and not d.startswith("."))
        for f in sorted(filenames):
            yield Path(dirpath) / f


def sha1(path):
    h = hashlib.sha1()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def capture_of(root, path):
    rel = path.relative_to(root)
    return rel.parts[0] if len(rel.parts) > 1 else ""


def ensure_jar_map(con, root, quiet=False):
    have = con.execute("SELECT COUNT(*) FROM modmap WHERE origin='jar'").fetchone()[0]
    if have:
        return False
    mods = store.mods_dir_for(root)
    if not mods:
        return False
    if not quiet:
        print(f"building package -> mod map from {mods} ...", file=sys.stderr)
    modmap.rebuild_jar_map(con, mods)
    con.commit()
    return True


def ensure_names(con, root, quiet=False):
    have = con.execute("SELECT COUNT(*) FROM names").fetchone()[0]
    if have:
        return have
    ver = store.minecraft_version(root)
    n = mappings.ensure(con, ver, store.mods_dir_for(root))
    if not quiet:
        print(f"SRG -> Mojang names for {ver}: {n or 'mapping files not found; frames keep SRG names'}",
              file=sys.stderr)
    return n


def ingest(con, root, force=False, only=None, quiet=False):
    root = Path(root)
    built = ensure_jar_map(con, root, quiet)
    ensure_names(con, root, quiet)
    ctx = Context(con, root)
    changed = 0
    results = []
    seen = set()
    for path in walk(root):
        rel = str(path.relative_to(root))
        if only and only.lower() not in rel.lower():
            continue
        seen.add(str(path))
        st = path.stat()
        row = con.execute("SELECT * FROM sources WHERE path=?", (str(path),)).fetchone()
        reader, _ = readers.pick(path)
        rname = reader.name if reader else None
        rver = str(getattr(reader, "version", 0)) if reader else None
        if row and not force and row["size"] == st.st_size and abs((row["mtime"] or 0) - st.st_mtime) < 1e-6 \
                and row["reader"] == rname and row["status"] in ("ok", "ignored", "unsupported"):
            vrow = con.execute("SELECT value FROM meta WHERE source_id=? AND key='reader_version'",
                               (row["id"],)).fetchone()
            if row["status"] != "ok" or (vrow and vrow[0] == rver):
                continue
        if row:
            sid = row["id"]
            store.clear_source(con, sid)
        else:
            sid = con.execute("INSERT INTO sources(path) VALUES(?)", (str(path),)).lastrowid
        status, err, kind, unit = "ok", None, None, None
        t0 = time.time()
        if reader is None:
            status = "unsupported"
            err = "no reader recognized this file"
        elif reader.name == "ignore":
            status = "ignored"
        else:
            try:
                out = reader.ingest(ctx, sid, path) or {}
                kind, unit = out.get("kind"), out.get("unit")
                store.put_meta(con, sid, {"reader_version": rver, "sha1": out.get("fingerprint") or sha1(path)})
            except Exception as e:  # keep going; the error is recorded on the source
                con.rollback()
                if not con.execute("SELECT 1 FROM sources WHERE id=?", (sid,)).fetchone():
                    con.execute("INSERT INTO sources(id, path) VALUES(?,?)", (sid, str(path)))
                store.clear_source(con, sid)
                status = "error"
                err = f"{type(e).__name__}: {e}"
                if os.environ.get("PERFKIT_DEBUG"):
                    traceback.print_exc()
        con.execute("UPDATE sources SET rel=?, capture=?, reader=?, kind=?, unit=?, size=?, mtime=?, ingested_at=?, "
                    "status=?, error=? WHERE id=?",
                    (rel, capture_of(root, path), rname, kind, unit, st.st_size, st.st_mtime, time.time(),
                     status, err, sid))
        con.commit()
        changed += 1
        results.append((rel, rname, status, kind, time.time() - t0, err))
        if not quiet and status not in ("ignored",):
            print(f"  {status:<11} {rname or '-':<10} {kind or '':<22} {time.time() - t0:6.1f}s  {rel}"
                  + (f"  [{err}]" if err else ""), file=sys.stderr)
    # Forget sources whose files are gone.
    gone = [r["id"] for r in con.execute("SELECT id, path FROM sources") if r["path"] not in seen
            and (not only)]
    for sid in gone:
        store.clear_source(con, sid)
        con.execute("DELETE FROM sources WHERE id=?", (sid,))
    if changed or built:
        modmap.remap(con)
    con.commit()
    return results, gone
