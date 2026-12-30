#!/usr/bin/env python3
"""NixOS-WSL: NixOS on the Windows Subsystem for Linux, from the branch for the pinned release."""
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import PINS, Source  # noqa: E402

SITE = "https://nix-community.github.io/NixOS-WSL/"


def main() -> None:
    repo = Repo("nixos-wsl", "nix-community/NixOS-WSL", branch="main", release=f"release-{PINS['release']}", flavour="mdbook", root="docs/src")
    # SUMMARY.md is the menu. The list of options is made by a Nix build and is only on the site.
    # The site shows the main branch, so the pages of a release branch point to its files on GitHub.
    repo.add("docs/src/**/*.md", skip=["docs/src/SUMMARY.md"], path=lambda f: f.removeprefix("docs/src/").removesuffix(".md"),
             url=None if repo.release else lambda f: SITE + re.sub(r"(^|/)README$", r"\1index", f.removeprefix("docs/src/").removesuffix(".md")) + ".html")
    source = Source(id="nixos-wsl", name="NixOS-WSL", homepage=SITE, license="Apache-2.0", kind="ecosystem", official=True,
                    description="NixOS on the Windows Subsystem for Linux: installation, design, building the tarball, VS Code remote, changing the user name, flakes, recovery shell. " + repo.describes(),
                    attribution="The NixOS-WSL contributors")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
