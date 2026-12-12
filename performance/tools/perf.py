#!/usr/bin/env python3
"""Entry point for perfkit. Usage: python3 performance/tools/perf.py <command> [options]."""

import sys
from pathlib import Path

if sys.version_info < (3, 10):
    sys.exit("perfkit needs Python 3.10 or newer")

sys.path.insert(0, str(Path(__file__).resolve().parent))

from perfkit.cli import main  # noqa: E402

if __name__ == "__main__":
    main()
