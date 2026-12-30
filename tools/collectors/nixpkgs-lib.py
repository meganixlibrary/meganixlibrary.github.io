#!/usr/bin/env python3
"""The functions of the Nixpkgs library (lib.strings, lib.attrsets, lib.lists and so on), a page per set."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _manuals import emit  # noqa: E402

if __name__ == "__main__":
    emit("nixpkgs-lib")
