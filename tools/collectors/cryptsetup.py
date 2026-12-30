#!/usr/bin/env python3
"""cryptsetup: the manual pages (AsciiDoc in man/) and the FAQ (FAQ.md), at the version that the pinned Nixpkgs ships."""
import os
import re
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import FENCE, Source, collect, download, git_source, nixpkgs  # noqa: E402
from _pandoc_ast import el, links_in_long_page, markdown, read, text_of, tree, walk  # noqa: E402

UPSTREAM = "https://gitlab.com/cryptsetup/cryptsetup"
FOLDERS = ["/man/", "/FAQ.md", "/COPYING*", "/README*", "/docs/*.txt", "/docs/*.md", "/AUTHORS"]


def expand(path: Path, top: Path, defined: set[str], depth: int = 0) -> list[str]:
    """A manual page as AsciiDoc, with what pandoc doesn't do: the files it includes, and the parts that are only for
    some commands (ifdef and ifndef, decided by the names that the page sets at its start)."""
    assert top in path.resolve().parents and depth < 5, path
    out, open_ = [], []
    for line in path.read_text(encoding="utf-8").split("\n"):
        if m := re.fullmatch(r"(ifdef|ifndef)::([^\[]*)\[\]\s*", line):
            hit = (all if "+" in m[2] else any)(n in defined for n in re.split(r"[,+]", m[2]))
            open_.append(hit == (m[1] == "ifdef"))
        elif re.fullmatch(r"endif::[^\[]*\[\]\s*", line):
            open_.pop()
        elif not all(open_):
            continue
        elif m := re.fullmatch(r"include::([^\[]+)\[\]\s*", line):
            out += expand(top / m[1], top, defined, depth + 1)
        elif m := re.fullmatch(r":([A-Za-z0-9_-]+):.*", line):
            defined.add(m[1])
        else:
            out.append(line)
    assert not open_, path
    return out


def manual_page(path: Path, top: Path) -> tuple[str, list[str], str, dict]:
    """(title, names, purpose, syntax tree) of a manual page."""
    lines = expand(path, top, set())
    title = re.fullmatch(r"= (\S+\(\d\))\s*", lines[0])[1]
    doc = tree(read("\n".join(lines[1:]), "asciidoc"))
    doc["blocks"] = walk(doc["blocks"], lambda e: el("Header", [e["c"][0] + 1, *e["c"][1:]]) if e["t"] == "Header" else None)
    mail = lambda e: e["t"] == "Link" and re.fullmatch(r"[^\s/:@]+@[^\s/:@]+", e["c"][2][0])   # pandoc drops mailto: of an AsciiDoc link
    doc["blocks"] = walk(doc["blocks"], lambda e: el("Link", [e["c"][0], e["c"][1], ["mailto:" + e["c"][2][0], ""]]) if mail(e) else None)
    name = next((text_of(b) for a, b in zip(doc["blocks"], doc["blocks"][1:]) if a["t"] == "Header" and text_of(a).strip().lower() == "name"), "")
    names, _, purpose = " ".join(name.split()).partition(" - ")
    return title, [n.strip() for n in names.split(",") if n.strip()], purpose, doc


def references(text: str, known: set[str], own: str) -> str:
    """**name**(8) in the text becomes a link when the library has that manual page."""
    def link(m: re.Match) -> str:
        key = f"{m[1]}.{m[2]}"
        return f"[{m[0]}](nixlib:{key})" if key in known and key != own else m[0]

    out, fence = [], None
    for line in text.split("\n"):
        f = FENCE.match(line)
        if f and fence is None:
            fence = f[1]
        elif f and f[1][0] == fence[0] and len(f[1]) >= len(fence):
            fence = None
        elif fence is None:
            line = re.sub(r"\*\*([A-Za-z0-9_.-]+)\*\*\((\d)\)", link, line)
        out.append(line)
    return "\n".join(out)


def faq(text: str) -> tuple[str, dict]:
    """(title, syntax tree) of the FAQ. Upstream writes every question as a list item in bold: here it is a heading, so
    that a question can be found and linked. The sections move one level down, below the title."""
    lines, out, title = text.split("\n"), [], ""
    i = 0
    while i < len(lines):
        line = lines[i]
        if m := re.fullmatch(r" {0,3}\* \*\*(\d+\.\d+ .*)", line):
            question = m[1]
            while not question.rstrip().endswith("**"):
                i += 1
                question += " " + lines[i].strip()
            line = "### " + question.rstrip()[:-2].strip()
        elif line.startswith("# ") and not title:
            title, line = line[2:].strip(), ""
        elif line.strip() == "# Sections":   # upstream's list of the sections: the library makes its own
            while i + 1 < len(lines) and not lines[i + 1].startswith("# "):
                i += 1
            line = ""
        elif line.startswith("# "):
            line = "#" + line
        out.append(line)
        i += 1
    doc = tree(read("\n".join(out), "gfm-raw_html"))   # <device> in the text is a word of the text, not HTML
    doc["blocks"] = walk(doc["blocks"], lambda e: el("CodeBlock", [e["c"][0], textwrap.dedent(e["c"][1])]) if e["t"] == "CodeBlock" else None)
    return title, doc


def main() -> None:
    package = (nixpkgs().path / "pkgs/by-name/cr/cryptsetup/package.nix").read_text(encoding="utf-8")
    version = re.search(r'^\s*version = "([0-9][^"]*)";', package, re.M)[1]
    src = git_source("cryptsetup", f"{UPSTREAM}.git", f"v{version}", FOLDERS)
    at = f"{UPSTREAM}/-/blob/v{version}"
    pages = [(f, *manual_page(f, src.path)) for f in sorted((src.path / "man").glob("*.[1-9].adoc"))]
    known = {f.name.removesuffix(".adoc") for f, *_ in pages}
    keys = {f.name: [f"{n}.{f.name.split('.')[-2]}" for n in names if f"{n}.{f.name.split('.')[-2]}" not in known] for f, _, names, _, _ in pages}
    source = Source(
        id="cryptsetup", name="cryptsetup manual pages and FAQ", homepage=UPSTREAM, license="GPL-2.0-or-later AND CC-BY-SA-4.0", kind="linux", official=True,
        description=f"The manual pages of cryptsetup {version} (cryptsetup, its commands such as open, luksFormat, luksAddKey and reencrypt, integritysetup, "
                    "veritysetup) and the cryptsetup FAQ about disk encryption with LUKS and dm-crypt: setup, common problems, security, backup and recovery.",
        attribution="The cryptsetup project and its contributors; the FAQ is maintained by Arno Wagner and names its contributors in its last section",
        changes="Manual pages converted from AsciiDoc to Markdown: the options that all pages share are worked in for the command of each page, "
                "references between the manual pages are links. FAQ: every question is a heading where upstream has a list item, the sections are one level "
                "lower, the list of sections at the start is left out. Front matter added. The text itself is unchanged.")
    limit = int(os.environ.get("NIXLIB_LIMIT") or 0)
    # the FAQ names its licence and the address of it; the text itself comes from Creative Commons
    legal = download("https://creativecommons.org/licenses/by-sa/4.0/legalcode.txt", "CC-BY-SA-4.0.txt")
    with collect(source, checkout=src, license_files=["README.licensing", "COPYING", legal]) as c:
        linked = known | {k for ks in keys.values() for k in ks}
        for f, title, names, purpose, doc in pages[: limit or None]:
            name = f.name.removesuffix(".adoc")
            c.page(name, title=title, body=references(markdown(doc), linked, name), url=f"{at}/man/{f.name}", keys=keys[f.name], license="GPL-2.0-or-later", summary=purpose)
        title, doc = faq((src.path / "FAQ.md").read_text(encoding="utf-8"))
        c.page("FAQ", title=title, body=links_in_long_page(doc, "FAQ", markdown(doc)), url=f"{at}/FAQ.md", license="CC-BY-SA-4.0")


if __name__ == "__main__":
    main()
