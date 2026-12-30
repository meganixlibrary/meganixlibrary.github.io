#!/usr/bin/env python3
"""Lanzaboote: Secure Boot for NixOS."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import Source  # noqa: E402

SITE = "https://nix-community.github.io/lanzaboote/"


def main() -> None:
    repo = Repo("lanzaboote", "nix-community/lanzaboote", branch="master", flavour="mdbook", root="docs")
    repo.add("README.md", "CHANGELOG.md")
    repo.add("docs/**/*.md", skip=["docs/SUMMARY.md"], path=lambda f: f.removeprefix("docs/").removesuffix(".md"),
             url=lambda f: SITE + f.removeprefix("docs/").removesuffix(".md") + ".html")
    source = Source(id="lanzaboote", name="Lanzaboote", homepage=SITE, license="GPL-3.0-only", kind="ecosystem", official=True,
                    description="Secure Boot for NixOS: preparing the system, creating and enrolling keys, measured boot with the TPM, dual boot with Windows and BitLocker, troubleshooting, changelog.",
                    attribution="The Lanzaboote contributors")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
