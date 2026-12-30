#!/usr/bin/env python3
"""nix-direnv: a fast, persistent use_nix and use_flake for direnv, at the version in the pinned Nixpkgs."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo, packaged  # noqa: E402
from common import Source  # noqa: E402


def main() -> None:
    version = packaged("nix-direnv")
    repo = Repo("nix-direnv", "nix-community/nix-direnv", branch="master", release=version)
    repo.add("README.md")
    source = Source(id="nix-direnv", name="nix-direnv", homepage="https://github.com/nix-community/nix-direnv", license="MIT", kind="ecosystem", official=True,
                    description="direnv with Nix: development shells that load when you enter a folder, are cached and are safe from garbage collection. Installation on NixOS and Home Manager, use with flakes, options. " + repo.describes(version),
                    attribution="Nix community projects (the nix-direnv contributors)")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
