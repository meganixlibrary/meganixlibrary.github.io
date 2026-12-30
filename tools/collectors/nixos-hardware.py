#!/usr/bin/env python3
"""nixos-hardware: the list of hardware profiles and the notes that come with a device."""
import posixpath
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import Source  # noqa: E402


def main() -> None:
    repo = Repo("nixos-hardware", "NixOS/nixos-hardware", branch="master")
    # The README has the list of all profiles; a device folder may have notes of its own: most as Markdown, some as MediaWiki
    # text (README.wiki), one as a README without an ending. The Nix code is not collected.
    names = {posixpath.normpath(target): name for name, target in re.findall(r"\[([^\]\n]+)\]\(([\w./-]+)\)", (repo.checkout.path / "README.md").read_text(encoding="utf-8"))}

    def title(f: str) -> str:
        """A note in MediaWiki text that starts with "Overview" or with no heading has no name of its own: it gets the one that the list of profiles gives its device."""
        if not f.endswith(".wiki"):
            return ""
        first = re.match(r"\s*=([^=\n]+)=[ \t]*\n", (repo.checkout.path / f).read_text(encoding="utf-8", errors="replace"))
        return "" if first and first[1].strip().lower() != "overview" else names.get(posixpath.dirname(f), "")
    repo.add("README.md", "*/**/*.md", "*/**/README.wiki", "*/**/README", skip=[".github/*"], title=title)
    repo.changes = ("The device notes that upstream wrote as MediaWiki text (README.wiki) are converted with pandoc; Markdown code marks and lists in them are read as code and lists, "
                    "and three of these notes that have no name of their own are named after their device in the list of profiles.")
    source = Source(id="nixos-hardware", name="nixos-hardware", homepage="https://github.com/NixOS/nixos-hardware", license="CC0-1.0", kind="ecosystem", official=True,
                    description="NixOS profiles for specific hardware: how to use them, the list of all profiles with their module names, and the notes that come with a device (laptops, boards, servers).",
                    attribution="The nixos-hardware contributors")
    repo.collect(source, license_files=["COPYING"])


if __name__ == "__main__":
    main()
