#!/usr/bin/env python3
"""Nixvim: Neovim configured with Nix, the guides, from the branch for the pinned release."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import PINS, Source  # noqa: E402


def main() -> None:
    repo = Repo("nixvim", "nix-community/nixvim", branch="main", release=f"nixos-{PINS['release']}", flavour="mdbook", root="docs")
    site = "https://nix-community.github.io/nixvim/" + (f"{PINS['release']}/" if repo.release else "")      # the site has a copy per release
    repo.add("README.md")
    # The guides. The pages about options, plugins and the library functions are made by a Nix build and are only on the site.
    repo.add("docs/user-guide/*.md", "docs/platforms/*.md", path=lambda f: f.removeprefix("docs/").removesuffix(".md"),
             url=lambda f: site + f.removeprefix("docs/").removesuffix(".md") + ".html")
    source = Source(id="nixvim", name="Nixvim", homepage=site, license="MIT", kind="ecosystem", official=True,
                    description="Neovim configured with Nix modules: installation on NixOS, Home Manager and standalone, lazy loading, configuration examples, FAQ. The list of options is only on the site. " + repo.describes(),
                    attribution="The Nixvim contributors")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
