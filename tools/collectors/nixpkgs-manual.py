#!/usr/bin/env python3
"""The Nixpkgs manual: stdenv, build helpers, hooks, languages and frameworks, overrides, overlays, contributing."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _manuals import emit  # noqa: E402

if __name__ == "__main__":
    emit("nixpkgs-manual")
