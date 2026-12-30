#!/usr/bin/env python3
"""NixOS & Flakes Book: an unofficial book for beginners, the English edition."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import Source  # noqa: E402

SITE = "https://nixos-and-flakes.thiscute.world/"


def address(file: str) -> str:
    """The site drops ".md", and "index" at the end of a folder."""
    name = file.removeprefix("docs/en/").removesuffix(".md")
    return SITE + (name[: -len("index")] if name == "index" or name.endswith("/index") else name)


def main() -> None:
    repo = Repo("nixos-and-flakes-book", "ryan4yin/nixos-and-flakes-book", branch="main", flavour="vitepress", root="docs/en")
    # docs/en/index.md is the front page of the site: a slogan and three buttons. docs/zh is the Chinese edition.
    repo.add("docs/en/**/*.md", skip=["docs/en/index.md"], path=lambda f: f.removeprefix("docs/en/").removesuffix(".md"), url=address)
    source = Source(id="nixos-and-flakes-book", name="NixOS & Flakes Book", homepage=SITE, license="CC-BY-SA-4.0", kind="ecosystem", official=False,
                    description="An unofficial, opinionated book for beginners: NixOS with flakes, Home Manager, the module system, Nixpkgs overrides and overlays, the Nix store and binary caches, development environments, best practices.",
                    attribution="Ryan Yin and the contributors of the NixOS & Flakes Book")
    repo.collect(source, license_files=["LICENSE.md"])


if __name__ == "__main__":
    main()
