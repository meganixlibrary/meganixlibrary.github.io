#!/usr/bin/env python3
"""awesome-nix: a curated list of Nix resources."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import Source  # noqa: E402


def main() -> None:
    repo = Repo("awesome-nix", "nix-community/awesome-nix", branch="main")
    repo.add("README.md")
    source = Source(id="awesome-nix", name="Awesome Nix", homepage="https://github.com/nix-community/awesome-nix", license="CC0-1.0", kind="ecosystem", official=False,
                    description="A curated list of the best Nix resources, each with a link and one line: learning material, tools for the command line, development, deployment, desktop, NixOS modules, overlays, programming languages.",
                    attribution="The awesome-nix contributors")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
