"""Translate Forge SRG member names (m_130011_, f_46443_) to Mojang names.

Forge 1.20.1 runs with Mojang class names but SRG member names, so profiler
frames read like MinecraftServer.m_5703_. Two files that Prism already keeps
in its libraries folder are joined here:

  mcp_config-<ver>-mappings-merged.txt  tsrg2: obf class -> Mojang class,
                                        obf member + obf descriptor -> SRG
  client-<ver>-mappings.txt             ProGuard: Mojang class/member -> obf

The join key is (obf class, obf member name, obf descriptor). The result is
cached in the index table `names` (srg -> mojang).
"""

import os
import re
from pathlib import Path

SRG = re.compile(r"(?<![A-Za-z0-9])([mf]_\d+_)(?![A-Za-z0-9])")
_PRIM = {"void": "V", "boolean": "Z", "byte": "B", "char": "C", "short": "S", "int": "I", "long": "J",
         "float": "F", "double": "D"}


def library_dirs(mods_dir=None):
    out = []
    env = os.environ.get("AURAM_MAPPINGS_DIR")
    if env:
        out.append(Path(env).expanduser())
    if mods_dir:
        # <prism>/instances/<instance>/minecraft/mods -> <prism>/libraries
        p = Path(mods_dir).resolve()
        if len(p.parents) >= 4:
            out.append(p.parents[3] / "libraries")
    home = Path.home()
    out += [home / "Library/Application Support/PrismLauncher/libraries",
            home / ".local/share/PrismLauncher/libraries",
            Path(os.environ.get("APPDATA", home)) / "PrismLauncher/libraries"]
    return [d for d in out if d.is_dir()]


def find_files(mc_version, mods_dir=None):
    """Return (merged_tsrg, proguard) paths for a Minecraft version, or None."""
    for lib in library_dirs(mods_dir):
        merged = sorted((lib / "de/oceanlabs/mcp/mcp_config").glob(f"{mc_version}-*/mcp_config-{mc_version}-*-mappings-merged.txt"))
        client = sorted((lib / "net/minecraft/client").glob(f"{mc_version}-*/client-{mc_version}-*-mappings.txt"))
        if merged and client:
            return merged[-1], client[-1]
    return None


def _desc_type(t, cls_map):
    dims = 0
    while t.endswith("[]"):
        dims += 1
        t = t[:-2]
    if t in _PRIM:
        d = _PRIM[t]
    else:
        d = "L" + cls_map.get(t, t).replace(".", "/") + ";"
    return "[" * dims + d


def build(merged_path, proguard_path):
    # ProGuard: Mojang -> obf
    classes = {}        # mojang class -> obf class
    members = []        # (mojang class, mojang name, return type, [param types], obf name)
    cur = None
    with open(proguard_path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if not line.strip() or line.startswith("#"):
                continue
            if not line.startswith(" "):
                left, _, right = line.strip().rstrip(":").partition(" -> ")
                cur = left
                classes[left] = right
                continue
            body = line.strip()
            left, _, obf = body.partition(" -> ")
            left = re.sub(r"^\d+:\d+:", "", left)
            left = re.sub(r"\):\d+(:\d+)?$", ")", left)
            if "(" not in left:
                continue  # field: srg ids for fields are mapped below by name
            ret_name, _, params = left.partition("(")
            ret, _, name = ret_name.rpartition(" ")
            params = params.rstrip(")")
            plist = [p.strip() for p in params.split(",")] if params.strip() else []
            plist = [re.sub(r"^\d+:\d+:", "", p) for p in plist]
            members.append((cur, name, ret, plist, obf))
    # obf -> mojang for fields too (ProGuard lists fields as 'type name -> obf')
    field_names = {}
    cur = None
    with open(proguard_path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if not line.strip() or line.startswith("#"):
                continue
            if not line.startswith(" "):
                cur = (classes.get(line.strip().rstrip(":").partition(" -> ")[0]) or "").replace(".", "/")
                continue
            body = line.strip()
            left, _, obf = body.partition(" -> ")
            if "(" in left:
                continue
            field_names[(cur, obf)] = left.rpartition(" ")[2]
    method_key = {}
    for cls, name, ret, plist, obf in members:
        desc = "(" + "".join(_desc_type(p, classes) for p in plist) + ")" + _desc_type(ret, classes)
        method_key[((classes.get(cls) or "").replace(".", "/"), obf, desc)] = name
    # tsrg2 merged: obf class -> mojang class; members obf -> srg
    names = {}
    obf_cls = None
    with open(merged_path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if line.startswith("tsrg2") or not line.strip():
                continue
            if not line.startswith("\t"):
                obf_cls = line.split()[0]
                continue
            if line.startswith("\t\t"):
                continue
            parts = line.split()
            if len(parts) == 3 and parts[1].startswith("("):
                obf, desc, srg = parts
                name = method_key.get((obf_cls, obf, desc))
                if name and srg.startswith("m_") and name != srg:
                    names.setdefault(srg, name)
            elif len(parts) == 2:
                obf, srg = parts
                name = field_names.get((obf_cls, obf))
                if name and srg.startswith("f_"):
                    names.setdefault(srg, name)
    return names


class Deobf:
    def __init__(self, con):
        self.names = {r[0]: r[1] for r in con.execute("SELECT srg, name FROM names")}

    def __bool__(self):
        return bool(self.names)

    def __call__(self, text):
        if not text or not self.names or "_" not in text:
            return text
        return SRG.sub(lambda m: self.names.get(m.group(1), m.group(1)), text)


def ensure(con, mc_version, mods_dir=None):
    """Fill the names table once. Returns the number of names available."""
    have = con.execute("SELECT COUNT(*) FROM names").fetchone()[0]
    if have:
        return have
    files = find_files(mc_version, mods_dir)
    if not files:
        return 0
    names = build(*files)
    con.executemany("INSERT OR IGNORE INTO names(srg, name) VALUES(?,?)", list(names.items()))
    con.execute("INSERT OR REPLACE INTO info(key, value) VALUES('mappings', ?)", (f"{files[0]} + {files[1]}",))
    con.commit()
    return len(names)
