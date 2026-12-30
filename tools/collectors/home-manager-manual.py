#!/usr/bin/env python3
"""Home Manager manual and release notes, from the Markdown of the release branch."""
import posixpath
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Source, collect, nixpkgs, slug  # noqa: E402

from _homemanager import SITE, built_options, checkout, option_url, options_index  # noqa: E402
from _optionpages import xml_id  # noqa: E402
from _renderdocs import Dialect, outline, parse, relative, render  # noqa: E402

INCLUDE = re.compile(r"^```\{=include=\}[^\n]*\n(.*?)^```[ \t]*$", re.M | re.S)
OPTION_LISTS = {"options": "opt-", "nixos-options": "nixos-opt-", "nix-darwin-options": "nix-darwin-opt-"}   # pages that are only a list of options
LISTED = "<!--included-->"


def main() -> None:
    src = checkout()
    docs = src.path / "docs"
    names = {}   # the id of an option in upstream's manual -> its name, which a link with no text of its own shows
    for prefix, options in zip(("opt-", "nixos-opt-"), built_options(src, nixpkgs())):
        for name, o in options.items():
            names[prefix + xml_id(name)] = names[prefix + ".".join(map(xml_id, o["loc"]))] = name
    # The pages are named as on upstream's site, where the manual is the top folder and the release notes are a folder in it.
    files = {f.relative_to(docs / "manual").with_suffix("").as_posix(): f for f in sorted(docs.glob("manual/**/*.md")) if f.name != "SUMMARY.md"}
    files.update({f.relative_to(docs).with_suffix("").as_posix(): f for f in sorted(docs.glob("release-notes/*.md"))})
    lists = {}   # page -> (URL of that list of options, its title, the id of its heading)
    for name, prefix in OPTION_LISTS.items():
        m = re.match(r"#\s+(.*?)\s*(?:\{#([\w.-]+)\})?\s*$", files.pop(name).read_text(encoding="utf-8").split("\n")[0])
        lists[name] = (options_index(prefix), m[1], m[2] or "")
    files = {"index" if p == "manual" else p: f for p, f in files.items()}

    def named(page: str, path: str) -> str:
        """The page that a path in the text of a page means."""
        to = posixpath.normpath(posixpath.join(posixpath.dirname(page), path.removesuffix(".md")))
        return "index" if to == "manual" else to

    def included(page: str, m: re.Match) -> str:
        """An include becomes a list of the pages it names. Upstream's site has each of them as a page of its own, too."""
        out = []
        for line in filter(None, map(str.strip, m[1].split("\n"))):
            to = named(page, line)
            if to in files:
                out.append(f"- [](#nixlib-page-{to}){LISTED}")
            elif to in lists:
                out.append(f"- [{lists[to][1]}]({lists[to][0]}){LISTED}")
        return "\n".join(out) + "\n"

    parsed, where = {}, {}   # page -> its syntax tree and title; id -> (page, anchor, text of the heading)
    for page, f in files.items():
        text = INCLUDE.sub(lambda m: included(page, m), f.read_text(encoding="utf-8"))
        doc = parse(re.sub(rf"({re.escape(LISTED)}\n)\n+(?=- \[[^\n]*{re.escape(LISTED)})", r"\1", text))   # includes after each other are one list
        heads, ids = outline(doc)
        assert heads, f
        seen, anchors = Counter(), []
        for h in heads:
            a = slug(h)
            anchors.append(a if not seen[a] else f"{a}-{seen[a]}")
            seen[a] += 1
        parsed[page] = (doc, heads[0].replace("`", ""))
        where.setdefault(f"nixlib-page-{page}", (page, "", heads[0]))
        for ident, n in ids.items():
            where.setdefault(ident, (page, anchors[n] if n else "", heads[n]))

    def option(name: str) -> str:
        """Where upstream has an option that the text names. It is one of the NixOS module when Home Manager itself has none of that name."""
        ident = xml_id(name)
        ident = ("nixos-opt-" if "opt-" + ident not in names and "nixos-opt-" + ident in names else "opt-") + ident
        return option_url(ident) if ident in names else option_url(ident).split("#")[0]

    source = Source(id="home-manager-manual", name="Home Manager manual", homepage=SITE, license="MIT", kind="home-manager", official=True,
                    description="The Home Manager manual: installing, using, Nix flakes, writing modules, contributing, FAQ, and the release notes of every release.",
                    attribution="Home Manager contributors",
                    changes="Converted from the Markdown of nixos-render-docs to plain Markdown, one page for each file as on upstream's site, "
                            "front matter added, links adjusted; the text itself is unchanged.")
    with collect(source, checkout=src, license_files=["LICENSE"]) as c:
        for page, (doc, title) in parsed.items():
            def anchor(ident: str, here: str = page) -> tuple[str, str] | None:
                if ident in where:
                    to, a, text = where[ident]
                    return ("" if to == here else relative(to, here)) + (f"#{a}" if a else "" if to != here else f"#{slug(text)}"), text
                if url := option_url(ident):
                    return (url if ident in names else url.split("#")[0]), names.get(ident) or ident.split("opt-", 1)[1]
                return next(((url, text) for url, text, i in lists.values() if i == ident), None)

            def link(url: str, here: str = page) -> str | None:
                path, _, ident = url.partition("#")
                if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", url) or not path.endswith(".md"):
                    return None
                to = named(here, path)
                if to in lists:
                    return lists[to][0]
                if to not in files:
                    return None
                known = ident in where and where[ident][0] == to and where[ident][1]
                return ("" if to == here else relative(to, here)) + (f"#{where[ident][1]}" if known else "" if to != here else f"#{slug(parsed[to][1])}")

            dialect = Dialect(option=option, anchor=anchor, link=link, headings=0)
            body = render(doc, dialect)
            if dialect.unknown:
                print(f"{page}: links to ids that aren't known: {sorted(dialect.unknown)}", file=sys.stderr)
            url = f"{SITE}{page}.html"
            assert c.page(page, title=title, body=body, url=url) == page


if __name__ == "__main__":
    main()
