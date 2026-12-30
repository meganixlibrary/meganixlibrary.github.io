#!/usr/bin/env python3
"""Btrfs: the manual pages of the btrfs commands and the guides, from Documentation/ of btrfs-progs at the version that
the pinned Nixpkgs ships."""
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Source, collect, git_source, nixpkgs, slug  # noqa: E402
from _pandoc_ast import NO_ATTR, el, words  # noqa: E402
from _part_anchors import Anchors  # noqa: E402
from _sphinx_rst import Sphinx, sphinx_id  # noqa: E402

SITE = "https://btrfs.readthedocs.io/en/latest"
LEFT_OUT = ("CHANGES", "Contributors")   # the release notes of the tools, and statistics about who wrote them


def main() -> None:
    package = (nixpkgs().path / "pkgs/by-name/bt/btrfs-progs/package.nix").read_text(encoding="utf-8")
    version = re.search(r'^\s*version = "([0-9][^"]*)";', package, re.M)[1]
    src = git_source("btrfs-progs", "https://github.com/kdave/btrfs-progs.git", f"v{version}", ["/Documentation/", "/COPYING", "/INSTALL", "/VERSION"])
    docs = src.path / "Documentation"
    sphinx = Sphinx(docs, src.path)
    sphinx.add(sorted(f for f in docs.rglob("*.rst") if f.stem not in LEFT_OUT))
    sphinx.without_included()
    sphinx.outside = lambda name: f"{SITE}/{name}.html" if (docs / f"{name}.rst").is_file() else None
    sphinx.picture = lambda path: f"https://github.com/kdave/btrfs-progs/blob/v{version}/{path.relative_to(src.path).as_posix()}"
    sphinx.substitutions = {"version": version, "release": version}
    sphinx.source = lambda text: re.sub(r"\[\[[^\]|\n]*\|([^\]\n]*)\]\]", r"\1", text)   # links of the wiki that the text came from: their text stays

    def docref(text: str, name: str) -> object:
        """Documentation/conf.py: a reference to a label in a named document, :docref:`text <document:label>`."""
        m = re.fullmatch(r"(.*?)\s*<([^<>:]+):([^<>]+)>", text, re.S)
        if not m or m[2] not in sphinx.pages:
            return words(m[1] if m else text)
        section = sphinx.labels.get(m[3].lower(), (None, None))[1]
        frag = f"#{slug(section)}" if section else ""
        there = f" (in {m[2]})" if m[2] != name else ""
        return el("Link", [NO_ATTR, words(" ".join(m[1].split()) + there), [f"nixlib:{m[2]}{frag}" if there or not frag else frag, ""]])

    def manref(text: str, name: str) -> object:
        """Documentation/conf.py: a manual page of another project, at man7.org."""
        m = re.fullmatch(r"\s*([^()\s]+)\((\w+)\)\s*", text)
        return el("Link", [NO_ATTR, words(text.strip()), [f"https://man7.org/linux/man-pages/man{m[2]}/{m[1]}.{m[2]}.html", ""]]) if m else words(text)

    sphinx.roles = {"docref": docref, "manref": manref}
    sphinx.scan()
    source = Source(
        id="btrfs-docs", name="Btrfs documentation", homepage=f"{SITE}/", license="GPL-2.0-only", kind="linux", official=True,
        description=f"The documentation of Btrfs from btrfs-progs {version}: the manual pages of btrfs, mkfs.btrfs and the other commands, mount options, "
                    "and guides to subvolumes, snapshots, compression, scrub, balance, RAID profiles and send/receive.",
        attribution="The Btrfs developers and contributors",
        changes="Converted from reStructuredText to Markdown: the chapters that several pages include are worked in, Sphinx directives worked out, "
                "references between the documents turned into links, pictures replaced by links, two links in the syntax of the former wiki "
                "replaced by their text. Front matter added. The text itself is unchanged.")
    limit = int(os.environ.get("NIXLIB_LIMIT") or 0)
    anchors = Anchors(sphinx_id)
    with collect(source, checkout=src, license_files=["COPYING"], anchor=anchors) as c:
        for name in sorted(sphinx.pages)[: limit or None]:
            title, body = sphinx.markdown(name)
            anchors.page(body, sphinx.anchor(name))
            c.page(name, title=title, body=body, url=f"{SITE}/{name}.html")
    for m in sorted(sphinx.missing):
        print(f"not found: {m}", file=sys.stderr)


if __name__ == "__main__":
    main()
