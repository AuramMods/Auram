#!/usr/bin/env python3
"""Install the gzip produced by AuramIndex's explicit singleplayer export."""

import argparse
import gzip
import json
from pathlib import Path
import tempfile


ROOT = Path(__file__).resolve().parents[1]
PART_BYTES = 4 * 1024 * 1024


def install(root: Path, source: Path) -> None:
    version = json.loads((root / "auram.json").read_text(encoding="utf-8"))["version"]
    directory = root / "minecraft/config/auram/jei"
    directory.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=directory.parent) as workspace:
        staged = Path(workspace) / "new"
        backup = Path(workspace) / "previous"
        staged.mkdir()
        parts = 0
        with source.open("rb") as stream:
            with gzip.GzipFile(fileobj=stream) as data:
                if data.read(4) != b"AJC\x08":
                    raise ValueError("Expected an AuramIndex JEI export")
                while data.read(1024 * 1024):
                    pass
            stream.seek(0)
            while chunk := stream.read(PART_BYTES):
                (staged / f"{parts}.part").write_bytes(chunk)
                parts += 1
        manifest = {"version": version, "parts": parts}
        (staged / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        if directory.exists():
            directory.rename(backup)
        try:
            staged.rename(directory)
        except BaseException:
            if backup.exists():
                backup.rename(directory)
            raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path)
    install(ROOT, parser.parse_args().export)
