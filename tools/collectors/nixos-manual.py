#!/usr/bin/env python3
"""The NixOS manual: installing, configuring and running NixOS, the chapters beside the modules, writing modules and tests."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _manuals import emit  # noqa: E402

if __name__ == "__main__":
    emit("nixos-manual")
