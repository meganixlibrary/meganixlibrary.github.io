#!/usr/bin/env python3
"""impermanence: keep only the files and folders you choose between reboots."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import Source  # noqa: E402


def main() -> None:
    repo = Repo("impermanence", "nix-community/impermanence", branch="master")
    repo.add("README.org")
    source = Source(id="impermanence", name="impermanence", homepage="https://github.com/nix-community/impermanence", license="MIT", kind="ecosystem", official=True,
                    description="NixOS and Home Manager modules for a root file system that is wiped at every boot: how to set it up (tmpfs, Btrfs) and how to say what stays.",
                    attribution="Nix community projects (the impermanence contributors)")
    repo.changes = "The README is written in Org: pandoc made Markdown of it first."
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
