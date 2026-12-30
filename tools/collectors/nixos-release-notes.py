#!/usr/bin/env python3
"""The release notes of every NixOS release, one page per release."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _manuals import emit  # noqa: E402

if __name__ == "__main__":
    emit("nixos-release-notes")
