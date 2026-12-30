#!/usr/bin/env python3
"""Flatpak: the documentation of docs.flatpak.org, from the reStructuredText in docs/ of flatpak-docs."""
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Source, collect, download, git_source, slug  # noqa: E402
from _pandoc_ast import NO_ATTR, el, words  # noqa: E402
from _sphinx_rst import Sphinx, plain_title, sections, sphinx_id  # noqa: E402

SITE = "https://docs.flatpak.org/en/latest"
UPSTREAM = "https://github.com/flatpak/flatpak-docs"


def main() -> None:
    # upstream has no tags and no branch per Flatpak release: the documentation of the current Flatpak
    src = git_source("flatpak-docs", f"{UPSTREAM}.git", "master", ["/docs/", "/LICENSE*", "/COPYING*", "/README*", "/*.md", "/*.txt"])
    docs = src.path / "docs"
    sphinx = Sphinx(docs, src.path)
    # a page that only shows HTML made from another repository (the command references, the API reference) is no page here
    sphinx.add(sorted(f for f in docs.glob("*.rst") if ".. raw:: html" not in f.read_text(encoding="utf-8")))
    sphinx.outside = lambda name: f"{SITE}/{name}.html" if (docs / f"{name}.rst").is_file() else None
    sphinx.picture = lambda path: f"{UPSTREAM}/blob/{src.revision}/{path.relative_to(src.path).as_posix()}"
    titles: dict[str, dict[str, str]] = {}

    def ref(text: str, name: str) -> object:
        """conf.py turns on autosectionlabel: a section is referred to as document:Title of the section."""
        m = re.fullmatch(r"(.*?)\s*<([^<>]+)>", text, re.S)
        shown, target = (" ".join(m[1].split()), m[2].strip()) if m else ("", " ".join(text.split()))
        doc, _, section = target.partition(":")
        if section and doc in sphinx.pages:
            if doc not in titles:
                titles[doc] = {plain_title(t).lower(): plain_title(t) for _, t in sections(sphinx.expanded(doc))}
            there = titles[doc].get(section.lower())
            return el("Link", [NO_ATTR, words(shown or there or section), [f"nixlib:{doc}" + (f"#{slug(there)}" if there else ""), ""]])
        del sphinx.roles["ref"]
        try:
            return sphinx.role("ref", text, name)
        finally:
            sphinx.roles["ref"] = ref

    sphinx.roles["ref"] = ref
    sphinx.scan()
    source = Source(
        id="flatpak-docs", name="Flatpak documentation", homepage=f"{SITE}/", license="CC-BY-4.0", kind="linux", official=True,
        description="The documentation of Flatpak for people who build and publish applications: basic concepts, using the flatpak command, "
                    "building with flatpak-builder, manifests, sandbox permissions, portals, repositories and debugging.",
        attribution="Flatpak Team",
        changes="Converted from reStructuredText to Markdown: Sphinx directives worked out, references between the documents turned into links, "
                "pictures replaced by links. Every page starts with its title as its only top heading: a further top heading is one level lower. "
                "Front matter added. The text itself is unchanged.")
    limit = int(os.environ.get("NIXLIB_LIMIT") or 0)
    # upstream's COPYING names the licence and its address; the text itself comes from Creative Commons
    legal = download("https://creativecommons.org/licenses/by/4.0/legalcode.txt", "CC-BY-4.0.txt")
    with collect(source, checkout=src, license_files=["COPYING", legal], anchor=sphinx_id) as c:
        for name in sorted(sphinx.pages)[: limit or None]:
            title, body = sphinx.markdown(name)
            c.page(name, title=title, body=body, url=f"{SITE}/{name}.html")
    for m in sorted(sphinx.missing):
        print(f"not found: {m}", file=sys.stderr)


if __name__ == "__main__":
    main()
