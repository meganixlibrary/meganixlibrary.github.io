#!/usr/bin/env python3
"""Nix RFCs: the accepted requests for comments of the Nix community."""
import posixpath
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import Source  # noqa: E402


def main() -> None:
    repo = Repo("nix-rfcs", "NixOS/rfcs", branch="master")
    # An RFC that was accepted is a file in rfcs/. 0000-template.md is the form for a new one.
    repo.add("README.md", "rfcs/*.md", path=lambda f: posixpath.basename(f).removesuffix(".md"))

    def before(page, text: str) -> str:
        """An RFC starts with its facts (feature, start date, authors, shepherds) as front matter: they stay, as a block."""
        number = re.match(r"(\d{4})-", posixpath.basename(page.doc.file))
        if not number or not (m := re.match(r"---[ \t]*\n(.*?)\n---[ \t]*\n", text, re.S)):
            return text
        feature = re.search(r"(?m)^feature:[ \t]*(.+?)[ \t]*$", m[1])
        page.doc.title = f"RFC {number[1]}" + (": " + feature[1].strip("\"'") if feature else "")
        fence = chr(96) * 3
        return f"{fence}yaml\n{m[1].strip()}\n{fence}\n\n" + text[m.end():]
    repo.before = before
    repo.changes = "The header of an RFC (feature, start date, pull request, shepherds) is shown as a block of YAML, and the title of its page is made from the number and the feature."
    source = Source(id="nix-rfcs", name="Nix RFCs", homepage="https://github.com/NixOS/rfcs", license="CC-BY-SA-4.0", kind="nix", official=True,
                    description="The accepted RFCs of the Nix community, and how the RFC process works: flakes-era design decisions on Nix, Nixpkgs and NixOS, such as content-addressed paths, by-name packages, formatting, release schedules, bootspec.",
                    attribution="The authors of each RFC, named at its start, and the NixOS/rfcs contributors")
    repo.collect(source, license_files=["LICENSE.txt"])


if __name__ == "__main__":
    main()
