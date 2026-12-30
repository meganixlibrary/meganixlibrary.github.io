#!/usr/bin/env python3
"""Stylix: one colour scheme, font and wallpaper for the whole NixOS system, from the branch for the pinned release."""
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import PINS, Source  # noqa: E402

SITE = "https://nix-community.github.io/stylix/"


def main() -> None:
    repo = Repo("stylix", "nix-community/stylix", branch="master", release=f"release-{PINS['release']}", flavour="mdbook", root="doc/src")
    repo.add("README.md")
    # The user guide. The other files of doc/src are for people who work on Stylix, and the lists of options are made by a Nix build.
    # The site shows the master branch, so the pages of a release branch point to its files on GitHub.
    repo.add("doc/src/installation.md", "doc/src/configuration.md", "doc/src/tricks.md", path=lambda f: f.removeprefix("doc/src/").removesuffix(".md"),
             url=None if repo.release else lambda f: SITE + f.removeprefix("doc/src/").removesuffix(".md") + ".html")

    def before(page, text: str) -> str:
        # the pages of options are nearly empty files that the build fills: a link to one goes to the site
        return re.sub(r"\]\((?:\./)?(options/[^)#\s]*)\.(?:md|html)(#[^)\s]*)?\)", lambda m: f"]({SITE}{m[1]}.html{m[2] or ''})", text)
    repo.before = before
    source = Source(id="stylix", name="Stylix", homepage=SITE, license="MIT", kind="ecosystem", official=True,
                    description="Theming for NixOS, Home Manager and nix-darwin from one colour scheme, wallpaper and set of fonts: installation, configuration, tips and tricks. " + repo.describes(),
                    attribution="Daniel Thwaites and the Stylix contributors")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
