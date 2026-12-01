#!/usr/bin/env python3
"""Export the shared join data from a disposable, installed Auram server."""

import argparse
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import time


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "minecraft/config/auram/auram-join-snapshot.v2.gz"


def export(args: argparse.Namespace) -> None:
    server = args.server.resolve()
    manifest = json.loads((ROOT / "mmc-pack.json").read_text())
    forge = next(component["version"] for component in manifest["components"]
                 if component["uid"] == "net.minecraftforge")
    minecraft = next(component["version"] for component in manifest["components"]
                     if component["uid"] == "net.minecraft")
    forge_args = "win_args.txt" if os.name == "nt" else "unix_args.txt"
    launch_args = Path("libraries/net/minecraftforge/forge") / f"{minecraft}-{forge}" / forge_args
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    (server / "eula.txt").write_text("eula=true\n")

    with TemporaryDirectory(prefix="auram-join-export-", dir=output.parent) as temporary:
        staged = Path(temporary) / output.name
        command = [args.java]
        if (server / "user_jvm_args.txt").is_file():
            command.append("@user_jvm_args.txt")
        command.extend([f"-Dauram.join.exportSnapshot={staged}", f"@{launch_args.as_posix()}", "nogui"])
        with subprocess.Popen(command, cwd=server, stdin=subprocess.PIPE) as process:
            try:
                deadline = time.monotonic() + args.timeout
                while not staged.is_file():
                    code = process.poll()
                    if code is not None:
                        raise RuntimeError(f"Server exited {code} before exporting join data")
                    if time.monotonic() >= deadline:
                        raise TimeoutError(f"Server did not export join data within {args.timeout} seconds")
                    time.sleep(0.25)
                if process.poll() is None:
                    process.stdin.write(b"stop\n")
                    process.stdin.flush()
                code = process.wait(timeout=180)
                if code != 0:
                    raise RuntimeError(f"Server returned {code} after the snapshot export")
            finally:
                if process.poll() is None:
                    process.terminate()
                    try:
                        process.wait(timeout=30)
                    except subprocess.TimeoutExpired:
                        process.kill()
                        process.wait()
        staged.chmod(0o644)
        staged.replace(output)
    print(f"Saved {output} ({output.stat().st_size:,} bytes)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("server", type=Path, help="disposable installed Forge server from the target pack")
    parser.add_argument("--java", default="java", help="Java executable for the server")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="snapshot path in the client pack")
    parser.add_argument("--timeout", type=int, default=900, help="deadline for the server to export")
    export(parser.parse_args())
