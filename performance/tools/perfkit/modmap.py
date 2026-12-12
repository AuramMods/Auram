"""Attribute classes and packages to mods.

Sources, most specific first: spark's class_sources (exact class -> mod), a
scan of minecraft/mods jars (package -> mod id from mods.toml), then built-in
prefixes for the JDK, Minecraft, Forge and common libraries.
"""

import re
import zipfile
from pathlib import Path

BUILTIN = [
    ("net.minecraft.", "minecraft"), ("com.mojang.", "minecraft"), ("net.minecraftforge.", "forge"),
    ("cpw.mods.", "forge-loader"), ("net.neoforged.", "forge"), ("java.", "jdk"), ("javax.", "jdk"),
    ("jdk.", "jdk"), ("sun.", "jdk"), ("com.sun.", "jdk"), ("org.lwjgl.", "lwjgl"),
    ("org.spongepowered.", "mixin"), ("com.llamalad7.mixinextras", "mixinextras"),
    ("it.unimi.dsi.fastutil", "fastutil"), ("com.google.", "google-libs"), ("io.netty.", "netty"),
    ("org.apache.", "apache-libs"), ("org.slf4j.", "logging"), ("org.prismlauncher.", "launcher"),
    ("me.lucko.spark.", "spark"), ("oshi.", "oshi"), ("com.electronwill.", "nightconfig"),
    ("org.objectweb.asm.", "asm"), ("kotlin.", "kotlin"), ("kotlinx.", "kotlin"), ("scala.", "scala"),
    ("org.joml.", "joml"), ("com.ibm.icu.", "icu"), ("net.jodah.", "typetools"),
    ("org.jetbrains.", "jetbrains-libs"), ("io.github.classgraph.", "classgraph"),
]

PRIMITIVES = {"boolean", "byte", "char", "short", "int", "long", "float", "double", "void"}

MIXIN_HANDLER = re.compile(
    r"^(handler|redirect|modify\w*|localvar|wrapOperation|wrapWithCondition|wrapMethod|"
    r"constant|args|inject|md|mixinextras\$\w+|\w+)\$[a-z]{3}\d{3}\$")

_MODID = re.compile(r'^\s*modId\s*=\s*"([^"]+)"', re.M)
_FABRIC_ID = re.compile(r'"id"\s*:\s*"([^"]+)"')


def scan_jars(mods_dir):
    """Return {package: mod_id} for every class package in the mods folder."""
    pkgs = {}
    mods_dir = Path(mods_dir)
    for jar in sorted(mods_dir.glob("*.jar")):
        try:
            with zipfile.ZipFile(jar) as z:
                names = z.namelist()
                mod_id = None
                if "META-INF/mods.toml" in names:
                    m = _MODID.search(z.read("META-INF/mods.toml").decode("utf-8", "replace"))
                    mod_id = m.group(1) if m else None
                if not mod_id and "fabric.mod.json" in names:
                    m = _FABRIC_ID.search(z.read("fabric.mod.json").decode("utf-8", "replace"))
                    mod_id = m.group(1) if m else None
                if not mod_id:
                    mod_id = re.sub(r"[-_ ]?\d.*$", "", jar.stem) or jar.stem
                for n in names:
                    if not n.endswith(".class") or n.startswith("META-INF/") or "/" not in n:
                        continue
                    pkg = n.rsplit("/", 1)[0].replace("/", ".")
                    pkgs.setdefault(pkg, mod_id)
        except (zipfile.BadZipFile, OSError, KeyError):
            continue
    return pkgs


def rebuild_jar_map(con, mods_dir):
    pkgs = scan_jars(mods_dir)
    con.execute("DELETE FROM modmap WHERE origin='jar'")
    con.executemany("INSERT OR IGNORE INTO modmap(prefix, mod, origin) VALUES(?,?, 'jar')",
                    list(pkgs.items()))
    return len(pkgs)


def add_spark_classes(con, class_sources):
    con.executemany("INSERT OR REPLACE INTO modmap(prefix, mod, origin) VALUES(?,?,'spark')",
                    [(c, m) for c, m in class_sources.items() if c and m])


class Resolver:
    def __init__(self, con):
        self.classes = {}
        self.packages = {}
        for r in con.execute("SELECT prefix, mod, origin FROM modmap"):
            (self.classes if r["origin"] == "spark" else self.packages)[r["prefix"]] = r["mod"]
        self.cache = {}

    def mod(self, cls):
        if not cls:
            return "native"
        hit = self.cache.get(cls)
        if hit is not None:
            return hit
        m = self.classes.get(cls) or self.classes.get(cls.split("$", 1)[0]) or self.packages.get(cls)
        if m is None and (cls in PRIMITIVES or cls.startswith("[primitive")):
            m = "jdk"
        if m is None:
            pkg = cls.rsplit(".", 1)[0] if "." in cls else ""
            while pkg:
                m = self.packages.get(pkg)
                if m:
                    break
                pkg = pkg.rsplit(".", 1)[0] if "." in pkg else ""
        if m is None:
            for prefix, name in BUILTIN:
                if cls.startswith(prefix):
                    m = name
                    break
        if m is None:
            m = "native" if "." not in cls and "/" in cls or cls.endswith(".so") else "unknown"
        self.cache[cls] = m
        return m


def split_frame(frame):
    """'a.b.C.method' -> ('a.b.C', 'method'); tolerates descriptors and '(line: 3)'."""
    f = frame.split("(", 1)[0].strip()
    if "." not in f:
        return "", f
    cls, method = f.rsplit(".", 1)
    return cls, method


def is_mixin_handler(method):
    return 1 if method and MIXIN_HANDLER.match(method) else 0


def name_mod(res, name):
    """Mod for a heap/monitor class name; None when there is no name."""
    cls = clean_class(name)
    return res.mod(cls) if cls else None


def logger_mod(res, logger, known):
    """Loggers are either class names or free-form names that often equal a mod id."""
    if not logger:
        return None
    if "." in logger:
        return res.mod(logger)
    return logger.lower() if logger.lower() in known else "unknown"


def remap(con):
    """Re-attribute mods in frames, heap, monitors and log after the map changes."""
    res = Resolver(con)
    known = {r[0].lower() for r in con.execute("SELECT DISTINCT mod FROM modmap") if r[0]}
    rows = con.execute("SELECT rowid AS k, class AS c FROM frames").fetchall()
    con.executemany("UPDATE frames SET mod=? WHERE rowid=?", [(res.mod(r["c"]), r["k"]) for r in rows])
    for table, col in (("heap", "name"), ("monitors", "monitor_class")):
        rows = con.execute(f"SELECT rowid AS k, {col} AS c FROM {table}").fetchall()
        con.executemany(f"UPDATE {table} SET mod=? WHERE rowid=?", [(name_mod(res, r["c"]), r["k"]) for r in rows])
    rows = con.execute("SELECT rowid AS k, logger AS c FROM log").fetchall()
    con.executemany("UPDATE log SET mod=? WHERE rowid=?", [(logger_mod(res, r["c"], known), r["k"]) for r in rows])


def clean_class(name):
    """Strip array brackets, JProfiler suffixes and object ids from a class name."""
    if not name:
        return name
    n = name.strip()
    n = re.sub(r"\s*\[\d+ classes\]$", "", n)
    n = re.sub(r"\s*\(0x[0-9a-f]+\)$", "", n)
    n = n.replace("[]", "")
    if n.startswith("[primitive"):
        return "[primitive arrays]"
    return n
