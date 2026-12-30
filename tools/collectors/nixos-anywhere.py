#!/usr/bin/env python3
"""nixos-anywhere: install NixOS on a remote machine over SSH."""
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import Source  # noqa: E402

SITE = "https://nix-community.github.io/nixos-anywhere/"


def main() -> None:
    repo = Repo("nixos-anywhere", "nix-community/nixos-anywhere", branch="main", flavour="mdbook", root="docs")
    repo.add("README.md", "terraform/*.md")
    # SUMMARY.md, INDEX.md and howtos/INDEX.md are tables of contents. The site is built from SUMMARY.md and has only the
    # pages listed there; a file that it doesn't list is read on GitHub.
    listed = set(re.findall(r"\]\(\./([^)#\s]+\.md)\)", (repo.checkout.path / "docs/SUMMARY.md").read_text(encoding="utf-8")))
    repo.add("docs/**/*.md", skip=["docs/SUMMARY.md", "docs/INDEX.md", "docs/howtos/INDEX.md"], path=lambda f: f.removeprefix("docs/").removesuffix(".md"),
             url=lambda f: SITE + f.removeprefix("docs/").removesuffix(".md") + ".html" if f.removeprefix("docs/") in listed else repo.blob(f))

    def before(page, text: str) -> str:
        return re.sub(r"(?m)^\[Documentation Index\]\([^)]*INDEX\.md\)\n", "", text)       # a link back to the table of contents
    repo.before = before
    source = Source(id="nixos-anywhere", name="nixos-anywhere", homepage=SITE, license="MIT", kind="ecosystem", official=True,
                    description="Installing NixOS on a remote machine over SSH, with disko for the disks: quickstart, how-to guides (no operating system, secrets, IPv6, limited memory), command reference, Terraform modules.",
                    attribution="Numtide and the nixos-anywhere contributors")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
