#!/usr/bin/env python3
"""Nix Pills: the series of 20 chapters that builds up Nix, derivations and Nixpkgs step by step.

Upstream writes Markdown for mdBook, with a little HTML in it. A box (<div class="info">) becomes a quote, and
terminal output written as HTML (<pre><code>) becomes a code block, without the bold it had in some places. A heading
with a name of its own ("## Install something {#install-something}") keeps the name for links, not in its text.
"""
import html
import posixpath
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import _nixdocs as A  # noqa: E402
from common import Source, collect, git_source  # noqa: E402

SITE = "https://nixos.org/guides/nix-pills/"


def plain(text: str) -> str:
    """The Markdown of a chapter without its HTML."""
    def code(m: re.Match) -> str:
        inside = html.unescape(re.sub(r"</?b>", "", m[1])).strip("\n")
        fence = "\x60" * max(3, max(map(len, re.findall(r"\x60+", inside)), default=0) + 1)
        return f"{fence}\n{inside}\n{fence}"

    def box(m: re.Match) -> str:
        inside = re.sub(r"^<h\d>(.*?)</h\d>$", r"**\1**\n", m[1].strip("\n"), flags=re.M)
        return "\n".join(("> " + line).rstrip() for line in inside.split("\n"))

    text = re.sub(r"<pre><code[^>]*>(.*?)</code></pre>", code, text, flags=re.S)
    text = re.sub(r"^(#{1,6} .*?)\s*\{#([^{}\s]+)\}\s*$", r"[]{#\2}\n\n\1", text, flags=re.M)
    return re.sub(r"^<div class=\"[a-z]+\">\n(.*?)\n</div>$", box, text, flags=re.S | re.M)


def main() -> None:
    src = git_source("nix-pills", "https://github.com/NixOS/nix-pills.git", paths=["/pills/", "/LICENSE", "/book.toml"])
    assert 'src = "pills"' in (src.path / "book.toml").read_text(encoding="utf-8")
    source = Source(id="nix-pills", name="Nix Pills", homepage=SITE, license="CC-BY-SA-4.0", kind="nix", official=True,
                    description="A tutorial in 20 short chapters that builds up Nix from the ground: the store, the language, derivations by hand, generic builders, callPackage, overrides, search paths and the standard environment of Nixpkgs.",
                    attribution="Luca Bruno (Lethalman); ported to the current format by Graham Christensen and other contributors",
                    changes="Converted from mdBook Markdown to plain Markdown, front matter added, links adjusted. Boxes written as HTML are quotes, and terminal output written as HTML is a code block, without the bold it had in some places. The text itself is unchanged.")
    summary = (src.path / "pills/SUMMARY.md").read_text(encoding="utf-8")
    chapters = [posixpath.splitext(name)[0] for name in re.findall(r"\]\(([^)#]+\.md)\)", summary)]
    assert chapters and len(chapters) == len(set(chapters)), "the list of chapters"

    def where(key: str, address: str) -> str | tuple[str, str]:
        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", address):
            return address
        path, _, anchor = address.partition("#")
        to = posixpath.splitext(posixpath.normpath(posixpath.join(posixpath.dirname(key), urllib.parse.unquote(path))))[0] if path else key
        return (to, urllib.parse.unquote(anchor)) if to in chapters else SITE + address

    pages = {k: A.Text(k, plain((src.path / f"pills/{k}.md").read_text(encoding="utf-8")), lambda address, k=k: where(k, address)) for k in chapters}
    anchors = {k: p.anchors() for k, p in pages.items()}
    with collect(source, checkout=src, license_files=["LICENSE"], external=lambda key: SITE + key + ".html") as c:
        for k in chapters:
            c.page(k, title=pages[k].title, body=pages[k].body(anchors), url=SITE + k + ".html")


if __name__ == "__main__":
    main()
