#!/usr/bin/env python3
"""nix-ld: run programs that were not built for NixOS, at the version in the pinned Nixpkgs."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo, packaged  # noqa: E402
from common import Source  # noqa: E402


def main() -> None:
    version = packaged("nix-ld")
    repo = Repo("nix-ld", "nix-community/nix-ld", branch="main", release=version)
    repo.add("README.md")
    source = Source(id="nix-ld", name="nix-ld", homepage="https://github.com/nix-community/nix-ld", license="MIT", kind="ecosystem", official=True,
                    description="Running unpatched programs on NixOS (downloaded binaries, editors' language servers, pip wheels): how nix-ld gives them a dynamic linker and libraries, installation, usage, FAQ. " + repo.describes(version),
                    attribution="Jörg Thalheim, Zhaofeng Li and the nix-ld contributors")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
