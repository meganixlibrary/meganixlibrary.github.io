#!/usr/bin/env python3
"""nix-index: find the package that has a file, at the version in the pinned Nixpkgs."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo, packaged  # noqa: E402
from common import Source  # noqa: E402


def main() -> None:
    version = packaged("nix-index-unwrapped")
    repo = Repo("nix-index", "nix-community/nix-index", branch="master", release=f"v{version}" if version else "")
    repo.add("README.md")
    source = Source(id="nix-index", name="nix-index", homepage="https://github.com/nix-community/nix-index", license="BSD-3-Clause", kind="ecosystem", official=True,
                    description="nix-index and nix-locate: find which Nixpkgs package has a file, and a command-not-found replacement for the shell. " + repo.describes(version),
                    attribution="Benno Fünfstück and the nix-index contributors")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
