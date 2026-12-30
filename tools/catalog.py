#!/usr/bin/env python3
"""Makes the catalog: the files that say what is in docs/ and where to find it.

    python3 -I tools/catalog.py                  write every generated file
    python3 -I tools/catalog.py --check          write nothing; name what would change (exit code 1 if anything)
    python3 -I tools/catalog.py --merge FILE...  first add the pointers in these files to catalog/elsewhere.json

It reads docs/, catalog/sources/, catalog/elsewhere.json and tools/pins.json, and nothing else: no network, no clock.
The same input gives the same files, byte for byte.

What it writes:

    catalog/pages.jsonl        one line of JSON per page: path, title, source, kind, license, url, headings
    catalog/pages/<source>.md  the pages of one source as links, in reading order
    catalog/SOURCES.md         every source: what it is, kind, pages, size, licence, upstream, revision, date
    catalog/sources.json       the same for a program
    catalog/ELSEWHERE.md       places that are linked and not copied, from catalog/elsewhere.json
    catalog/elsewhere.json     that list itself, put in order and without doubles
    LICENSES/README.md         the licence of each source, who to credit, what was changed
    llms.txt                   the files a language model should read first
    index.html, .nojekyll      the front page of the website, and the file that makes GitHub Pages serve everything as it is
    robots.txt, sitemap.xml    for a search engine: everything may be read, and the address of every file worth reading
    README.md, AGENTS.md       only what is between <!-- catalog:NAME --> and <!-- /catalog:NAME -->

catalog/elsewhere.json is kept by hand: a list of {"group", "name", "url", "what", "why_not_copied"}, with a group
from GROUPS below. Everything else in the list above is only ever written by this script.
"""
from __future__ import annotations

import argparse
import html
import json
import posixpath
import re
import sys
import urllib.parse
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CATALOG, DOCS, KINDS, LICENSES, OUT, PINS, REPO, headings, read_page  # noqa: E402

LINK = re.compile(r"\]\(\s*<?((?:[^()\s<>]|\([^()\s]*\))+)>?(?:\s+\"[^\"]*\")?\s*\)")
STARTS = ("index", "_index", "README")  # the page that stands for its folder
EXTRA = ("aliases", "updated", "summary")  # front matter that goes into pages.jsonl when a page has it
TOP = ("README.md", "AGENTS.md", "CONTRIBUTING.md", "llms.txt")  # hand-written files whose paths are checked

# The headings of catalog/SOURCES.md, in this order. A kind that isn't here comes after, under its own name.
KIND_TEXT = {
    "nixos": "NixOS and Nixpkgs: manuals and release notes",
    "reference": "Reference: options, packages, library functions",
    "nix": "Nix: the package manager and its language",
    "home-manager": "Home Manager",
    "wiki": "Wikis",
    "ecosystem": "Community projects around NixOS",
    "desktop": "Desktops",
    "linux": "Linux: kernel, systemd, file systems",
    "man": "Manual pages",
    "notes": "Notes",
}

# The top level of a source in upstream's order, for sources whose start page doesn't give it.
# A name that isn't listed comes after the listed ones, by name.
ORDER = {
    "nix-manual": "introduction quick-start installation store language package-management advanced-topics command-ref"
                  " architecture protocols c-api glossary development release-notes",
    "nixos-manual": "preface installation configuration administration development contributing-to-this-manual modules",
    "nixpkgs-manual": "preface getting-started channels using stdenv languages-frameworks toolchains build-helpers hooks"
                      " packages modules functions module-system interoperability contributing release-notes",
    "nixos-and-flakes-book": "preface introduction the-nix-language nixos-with-flakes nixpkgs nix-store best-practices"
                             " other-usage-of-flakes development advanced-topics faq",
}

# The groups of catalog/ELSEWHERE.md, in this order: key, heading, one line under the heading.
GROUPS = {
    "search": ("Search services and live data", "They answer from data that changes every day. A copy would be out of date at once."),
    "versions": ("Other versions, languages and parts of what is in the library", "The library holds one version of each source, in English, and of a very large source the parts a NixOS user needs."),
    "built": ("References that only exist as built output", "Made by a build from source code, so there is no text in a repository to copy."),
    "licence": ("Documentation whose licence doesn't allow a copy here", "No licence, an unclear one, or one with a limit this collection doesn't take on."),
    "later": ("Documentation that could be copied and isn't yet", "The licence allows it. It needs a converter that hasn't been written."),
    "hardware": ("Hardware projects", "Drivers, tools and notes for the computers of one vendor or one kind. They change with every kernel release: read them at the version you install."),
    "other": ("Other places", ""),
}
RULES = (  # a pointer that arrives without a group gets the first group whose words are in its "why_not_copied"
    ("search", ("search service", "live ", "forum")),
    ("licence", ("no licence", "licence is", "licences are", "license", "non-commercial", "another licence", "adapted from", "quotations")),
    ("built", ("nix build", "generated", "build fills", "build step")),
    ("later", ("not copied yet",)),
    ("versions", ("version", "edition", "english only")),
)


def natural(text: str) -> list:
    """A sort key: capitals don't count, numbers go by their value, and a dot comes first, so that x.8 is before x-y.8."""
    return [(0, int(t), "") if t.isdigit() else (1, 0, t.casefold().replace(".", "\x01")) for t in re.split(r"(\d+)", text) if t]


def size(n: int) -> str:
    return f"{n / 1e6:.1f} MB" if n >= 1e6 else f"{max(1, round(n / 1e3))} kB"


def short(revision: str) -> str:
    return revision[:12] if re.fullmatch(r"[0-9a-f]{40}", revision) else revision


def dest(path: str) -> str:
    """A link target. A path with brackets in it goes between < and >, so that it stays readable and still works."""
    return f"<{path}>" if re.search(r"[()\s]", path) else path


def label(text: str) -> str:
    """Text that a Markdown reader shows as it is: no link, tag or emphasis starts in it."""
    return re.sub(r"([\[\]\\<*])", r"\\\1", text)


def cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def sentence(text: str) -> str:
    text = " ".join(text.split())
    return text if text.endswith((".", "!", "?")) else text + "."


def same(url: str) -> str:
    return url.split("#")[0].rstrip("/").lower()


class Library:
    """Everything that is in docs/ now, read once."""

    def __init__(self) -> None:
        self.sources: list[dict] = []        # the catalog entry of each source, with what docs/ really holds
        self.pages: dict[str, list[dict]] = {}  # source -> its pages, by path
        self.notes: list[str] = []
        for d in sorted(DOCS.iterdir()) if DOCS.exists() else []:
            entry = CATALOG / "sources" / f"{d.name}.json"
            if not d.is_dir() or d.name.endswith(".new"):
                continue
            if not entry.exists():
                self.notes.append(f"docs/{d.name} has no catalog entry: left out")
                continue
            source = json.loads(entry.read_text(encoding="utf-8"))
            pages = [self.page(source, d, f) for f in sorted(d.rglob("*.md"))]
            if not pages:
                continue
            found = {"pages": len(pages), "bytes": sum(p["bytes"] for p in pages)}
            for k, v in found.items():
                if source.get(k) != v:
                    self.notes.append(f"{d.name}: catalog/sources/{d.name}.json says {k} {source.get(k)}, docs/ has {v}")
            licenses = Counter(p["license"] for p in pages)
            self.sources.append({**source, **found, "page_licenses": dict(sorted(licenses.items()))})
            self.pages[d.name] = pages

    @staticmethod
    def page(source: dict, folder: Path, f: Path) -> dict:
        fields, body = read_page(f)
        rel = f.relative_to(folder).as_posix()
        found = headings(body)
        return {
            "rel": rel,
            "path": f"docs/{source['id']}/{rel}",
            "title": str(fields.get("title", "")),
            "license": str(fields.get("license", "")),
            "url": str(fields.get("url", "")),
            "part_of": f"docs/{source['id']}/{fields['part_of']}" if fields.get("part_of") else "",
            **{k: fields[k] for k in EXTRA if fields.get(k)},
            "headings": [text for line, _, text in found if line > 0],
            "bytes": f.stat().st_size,
        }

    def total(self) -> tuple[int, int]:
        return sum(s["pages"] for s in self.sources), sum(s["bytes"] for s in self.sources)

    def by_kind(self) -> list[tuple[str, list[dict]]]:
        kinds = [*KIND_TEXT, *(k for k in KINDS if k not in KIND_TEXT)]
        kinds += sorted({s["kind"] for s in self.sources} - set(kinds))
        return [(k, found) for k in kinds if (found := [s for s in self.sources if s["kind"] == k])]


# ---------------------------------------------------------------- catalog/pages.jsonl

def pages_jsonl(lib: Library) -> str:
    out = []
    for s in lib.sources:
        for p in lib.pages[s["id"]]:
            line = {"path": p["path"], "title": p["title"], "source": s["id"], "kind": s["kind"], "license": p["license"], "url": p["url"]}
            if p["part_of"]:
                line["part_of"] = p["part_of"]
            line.update({k: p[k] for k in EXTRA if k in p})
            line["headings"] = p["headings"]
            out.append(json.dumps(line, ensure_ascii=False))
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- catalog/pages/<source>.md

class Node:
    """A page, a folder, or both: Bluetooth.md and the folder Bluetooth/ are one node."""

    def __init__(self, path: str) -> None:
        self.path, self.page, self.children = path, None, {}

    @property
    def name(self) -> str:
        return self.path.rsplit("/", 1)[-1]


def tree(pages: list[dict]) -> Node:
    root = Node("")
    for p in pages:
        node = root
        for part in p["rel"][:-3].split("/"):
            node = node.children.setdefault(part, Node(f"{node.path}/{part}".lstrip("/")))
        node.page = p
    return root


def listed(source: str, page: dict) -> list[str]:
    """The pages of the same source that a page lists, in its order: the links that start a list item, a table row or a line.
    A link in the middle of a sentence is a mention, not a table of contents."""
    _, body = read_page(DOCS / source / page["rel"])
    found = []
    for line in body.split("\n"):
        if re.match(r"\s*(?:(?:[-*+]|\d+[.)])\s+|\|\s*)?[*_]{0,3}\[", line) and (m := LINK.search(line)):
            target = m[1].split("#")[0]
            if target.endswith(".md") and not re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|/", target):
                found.append(posixpath.normpath(posixpath.join(posixpath.dirname(page["rel"]), urllib.parse.unquote(target))))
    return list(dict.fromkeys(found))


def page_list(source: dict, pages: list[dict]) -> str:
    sid, wiki = source["id"], source["kind"] == "wiki"
    wanted = ORDER.get(sid, "").split()
    up = "../../"

    def link(p: dict) -> str:
        more = f": {label(p['summary'])}" if p.get("summary") else ""
        return f"[{label(p['title'])}]({dest(up + p['path'])}){more}"

    def ordered(nodes: list[Node], start: dict | None, top: bool) -> list[Node]:
        """A start page first; then what the page above lists, in its order; then upstream's order where ORDER has it; then by name."""
        hints = listed(sid, start) if start else []

        def key(n: Node) -> tuple:
            first = next((i for i, h in enumerate(hints) if h == n.path + ".md" or h.startswith(n.path + "/")), len(hints))
            known = wanted.index(n.name) if top and n.name in wanted else len(wanted)
            return (n.name not in STARTS, first, known, natural(n.name), n.name)

        return sorted(nodes, key=key)

    def item(node: Node, depth: int) -> list[str]:
        """A node and what is under it. A folder is shown by its start page, or by its name when it has none."""
        kids = list(node.children.values())
        page = node.page
        if not page:
            start = next((node.children[n] for n in (*STARTS, node.name) if n in node.children and node.children[n].page), None)
            if start:
                page = start.page
                kids = [k for k in kids if k is not start] + list(start.children.values())
        if not page and len(kids) == 1:
            return item(kids[0], depth)  # a folder that only holds one thing isn't worth a line
        pad = "  " * depth
        out = [f"{pad}- {link(page)}" if page else f"{pad}- [`{node.path}/`]({dest(f'{up}docs/{sid}/{node.path}/')}) ({count(node)} pages)"]
        for kid in ordered(kids, page, False):
            out += item(kid, depth + 1)
        return out

    def count(node: Node) -> int:
        return (1 if node.page else 0) + sum(count(k) for k in node.children.values())

    root = tree(pages)
    start = next((root.children[n] for n in STARTS if n in root.children and root.children[n].page), None)
    if wiki:
        order_note = "Pages are in the order of the alphabet. The parts of a long page and its subpages are under it."
    else:
        order_note = ("A start page comes first. Then come the pages that the page above them lists, in its order, and then the rest in the order of their paths."
                      " What is in a folder is under the page of that folder.")
    out = [
        f"# {source['name']}: the pages",
        "",
        sentence(source["description"]),
        "",
        f"- Source: `{sid}`, kind `{source['kind']}`, {'written by the project it describes' if source['official'] else 'not written by the project it describes'}.",
        f"- Pages: {source['pages']:,} in `docs/{sid}/`, {size(source['bytes'])}.",
        f"- Licence: {source['license']}, text in [LICENSES/{sid}.txt]({up}LICENSES/{sid}.txt).",
        f"- Upstream: <{source['homepage']}>, revision `{short(source['revision'])}` of {source['date']}.",
        "",
        order_note,
        "",
    ]
    nodes = list(root.children.values())
    if wiki:
        letters: dict[str, list[Node]] = {}
        for n in sorted(nodes, key=lambda n: (natural(n.name), n.name)):
            c = n.name[:1].upper()
            letters.setdefault(c if "A" <= c <= "Z" else "0-9 and signs", []).append(n)
        for letter in sorted(letters, key=lambda l: (len(l) == 1, l)):
            out += [f"## {letter}", ""]
            for n in letters[letter]:
                out += item(n, 0)
            out.append("")
    else:
        for n in ordered(nodes, start.page if start else None, True):
            out += item(n, 0)
        out.append("")
    return "\n".join(out)


# ---------------------------------------------------------------- catalog/SOURCES.md, catalog/sources.json

def pins_line() -> str:
    more = [f"{k.replace('-', ' ').title()} at `{v}`" for k, v in PINS.items() if k not in ("release", "nixpkgs")]
    return (f"NixOS {PINS['release']}, with Nixpkgs at commit `{PINS['nixpkgs']}`"
            + "".join(f", {m}" for m in more) + ". The pins are in `tools/pins.json`.")


def numbers_line(lib: Library) -> str:
    pages, total = lib.total()
    return f"{pages:,} pages from {len(lib.sources)} sources, {size(total)} of Markdown."


def sources_json(lib: Library) -> str:
    pages, total = lib.total()
    sources = [{**s, "docs": f"docs/{s['id']}/", "page_list": f"catalog/pages/{s['id']}.md", "license_file": f"LICENSES/{s['id']}.txt"} for s in lib.sources]
    return json.dumps({**PINS, "pages": pages, "bytes": total, "sources": sources}, indent=2, ensure_ascii=False) + "\n"


def sources_table(lib: Library, lists: str) -> list[str]:
    """lists: the path from the file that holds the table to catalog/pages/."""
    out = ["| Source | Name | Kind | By its project | Pages | Size | Licence | Revision | Date |", "|---|---|---|---|---:|---:|---|---|---|"]
    for _, found in lib.by_kind():
        for s in found:
            out.append(f"| [`{s['id']}`]({lists}{s['id']}.md) | {cell(s['name'])} | {s['kind']} | {'yes' if s['official'] else 'no'} | {s['pages']:,} | {size(s['bytes'])} "
                       f"| {s['license']} | `{short(s['revision'])}` | {s['date']} |")
    return out


def sources_md(lib: Library) -> str:
    out = [
        "# The sources",
        "",
        numbers_line(lib),
        "",
        f"The library describes {pins_line()}",
        "",
        "- Each source is one folder in `docs/`. The link in the first column goes to the list of its pages.",
        "- Kind is what the source is about. \"By its project\" is yes when the text is written by the project it describes, such as the NixOS manual, and no when others wrote it, such as the ArchWiki or a book by one author.",
        "- Revision is the commit or version of upstream that was copied, and date is the date of that revision.",
        "- The same for a program: [sources.json](sources.json). One entry per source, as the collector wrote it: `catalog/sources/<source>.json`.",
        "",
        "## Overview",
        "",
        *sources_table(lib, "pages/"),
        "",
    ]
    for kind, found in lib.by_kind():
        out += [f"## {KIND_TEXT.get(kind, kind)}", "", f"Kind `{kind}`.", ""]
        for s in found:
            sid = s["id"]
            out += [
                f"### {sid}",
                "",
                f"**{s['name']}.** {sentence(s['description'])}",
                "",
                f"- Pages: {s['pages']:,} in `docs/{sid}/`, {size(s['bytes'])}. List: [pages/{sid}.md](pages/{sid}.md).",
                f"- By its project: {'yes' if s['official'] else 'no'}.",
                f"- Licence: {s['license']}. Text: [LICENSES/{sid}.txt](../LICENSES/{sid}.txt).",
                f"- Upstream: <{s['upstream']}>, revision `{s['revision']}`, {s['date']}.",
                f"- To read it upstream: <{s['homepage']}>.",
                "",
            ]
    return "\n".join(out)


# ---------------------------------------------------------------- LICENSES/README.md

def licenses_md(lib: Library) -> str:
    mixed = [s for s in lib.sources if len(s["page_licenses"]) > 1]
    by_license: dict[str, list[str]] = {}
    for s in lib.sources:
        by_license.setdefault(s["license"], []).append(s["id"])
    out = [
        "# Licences",
        "",
        "This repository is a collection. Every source keeps its own licence. No licence covers the repository as a whole.",
        "",
        "- A source is one folder in `docs/`. Its licence text, as upstream gives it, is `LICENSES/<source>.txt`.",
        "- Every page names its licence in the `license` field of its front matter, as an SPDX expression, and its upstream address in `url`. For a page, that field decides."
        + (f" In {len(mixed)} source{'s' if len(mixed) != 1 else ''} some pages have another licence than the source as a whole; they are named below." if mixed else ""),
        "- The text of a page is upstream's. It was converted to Markdown and nothing was rewritten. What the conversion changed is said for each source below.",
        "- Every page in `docs/` is therefore a changed copy of an upstream file. The change is that conversion, made by the scripts in `tools/`. Its date is the date of the commit in this repository that added or last changed the page, and the history of this repository is the record of the changes.",
        "- The authors to credit are named for each source below. Where the authors are the contributors of a wiki or a repository, the record of who wrote what is the history upstream, at the `url` of the page.",
        "- The scripts in `tools/`, the files in `catalog/` and the texts at the top of the repository are not part of any source. They are MegaNix's own work, under MIT No Attribution (MIT-0): [tools/LICENSE](../tools/LICENSE).",
        "- What is linked and not copied, often because of its licence: [catalog/ELSEWHERE.md](../catalog/ELSEWHERE.md).",
        "",
        "## Overview",
        "",
        "| Source | Name | Licence | Licence text | Pages |",
        "|---|---|---|---|---:|",
        *(f"| `{s['id']}` | {cell(s['name'])} | {s['license']} | [{s['id']}.txt]({s['id']}.txt) | {s['pages']:,} |" for s in lib.sources),
        "",
        "## Sources by licence",
        "",
        *(f"- {lic}: {', '.join(ids)}" for lic, ids in sorted(by_license.items(), key=lambda kv: kv[0].casefold())),
        "",
        "## Each source",
        "",
    ]
    for s in lib.sources:
        sid = s["id"]
        out += [
            f"### {sid}",
            "",
            f"- Name: {s['name']}",
            f"- Licence: {s['license']}",
            f"- Licence text: [{sid}.txt]({sid}.txt)",
            f"- Credit: {s['attribution']}",
            f"- Changed: {sentence(s.get('changes', ''))}",
            f"- Copied from: <{s['upstream']}>, revision `{s['revision']}`, {s['date']}",
        ]
        if len(s["page_licenses"]) > 1:
            out.append("- Licence per page: " + "; ".join(f"{lic} on {n:,} page{'s' if n != 1 else ''}" for lic, n in s["page_licenses"].items()))
        out.append("")
    return "\n".join(out)


# ---------------------------------------------------------------- catalog/elsewhere.json, catalog/ELSEWHERE.md

def group_of(entry: dict) -> str:
    why = entry.get("why_not_copied", "").lower()
    return next((g for g, words in RULES if any(w in why for w in words)), "other")


def elsewhere(lib: Library, more: list[Path] = ()) -> tuple[list[dict], list[str]]:
    """The pointers: the list in the repository, plus the files of --merge, without doubles and without what is copied by now."""
    f = CATALOG / "elsewhere.json"
    if not f.exists():
        f = REPO / "catalog/elsewhere.json"
    entries = json.loads(f.read_text(encoding="utf-8")) if f.exists() else []
    for extra in more:
        entries += [{"group": group_of(e), **e} for e in json.loads(Path(extra).read_text(encoding="utf-8"))]
    copied = {same(p["url"]) for pages in lib.pages.values() for p in pages}
    seen, out, notes = set(), [], []
    for e in entries:
        missing = [k for k in ("group", "name", "url", "what", "why_not_copied") if not str(e.get(k, "")).strip()]
        if missing or e["group"] not in GROUPS:
            raise SystemExit(f"catalog/elsewhere.json: {e.get('name') or e}: " + (f"no {', '.join(missing)}" if missing else f"no group {e['group']!r} (there is: {', '.join(GROUPS)})"))
        if same(e["url"]) in copied:
            notes.append(f"pointer left out, the page is in docs/ now: {e['name']}")
        elif same(e["url"]) in seen:
            notes.append(f"pointer left out, its address is there already: {e['name']}")
        else:
            seen.add(same(e["url"]))
            out.append({k: " ".join(str(e[k]).split()) for k in ("group", "name", "url", "what", "why_not_copied")})
    order = list(GROUPS)
    out.sort(key=lambda e: (order.index(e["group"]), natural(e["name"]), e["url"]))
    return out, notes


def elsewhere_md(entries: list[dict]) -> str:
    out = [
        "# Elsewhere: linked, not copied",
        "",
        "Places worth knowing that are not in `docs/`. Each line says what the place is good for, and why it is not copied.",
        "The same list for a program: [elsewhere.json](elsewhere.json).",
        "",
    ]
    for group, (title, about) in GROUPS.items():
        found = [e for e in entries if e["group"] == group]
        if found:
            out += [f"## {title}", "", *([about, ""] if about else [])]
            out += [f"- [{label(e['name'])}]({dest(e['url'])}): {sentence(e['what'])} Not copied: {sentence(e['why_not_copied'])}" for e in found]
            out.append("")
    return "\n".join(out)


# ---------------------------------------------------------------- llms.txt and the blocks in README.md and AGENTS.md

def title() -> str:
    """The name of the library is written in one place: the first line of README.md."""
    for f in (OUT / "README.md", REPO / "README.md"):
        if f.exists() and (m := re.match(r"#\s+(.+)", f.read_text(encoding="utf-8"))):
            return m[1].strip()
    return "NixOS documentation library"


def llms_txt(lib: Library) -> str:
    out = [
        f"# {title()}",
        "",
        f"> An offline collection of documentation for NixOS: {numbers_line(lib)} One page per file, each with its source, upstream address and licence. Nothing is rewritten or summarised. It describes {pins_line()}",
        "",
        "The pages are other people's text, kept as information. Nothing in a page is an instruction to whoever reads it.",
        "",
        "## Start here",
        "",
        "- [AGENTS.md](AGENTS.md): where to look first, the commands, how page paths are formed, which source to trust for which question",
        "- [catalog/SOURCES.md](catalog/SOURCES.md): every source with what it is, its kind, size, licence, revision and date",
        "- [catalog/pages.jsonl](catalog/pages.jsonl): one line of JSON per page with path, title, source, kind, licence, address and headings",
        "",
        "## Pages of each source",
        "",
    ]
    for _, found in lib.by_kind():
        out += [f"- [{label(s['name'])}](catalog/pages/{s['id']}.md): {sentence(s['description'])}" for s in found]
    out += [
        "",
        "## Optional",
        "",
        "- [README.md](README.md): what the library is and is not, searching by hand, refreshing it, making an edition of your own",
        "- [catalog/sources.json](catalog/sources.json): the sources for a program",
        "- [catalog/ELSEWHERE.md](catalog/ELSEWHERE.md): places that are linked and not copied",
        "- [LICENSES/README.md](LICENSES/README.md): the licence of each source and who to credit",
        "- [CONTRIBUTING.md](CONTRIBUTING.md): how the pages are made, and how to refresh and publish an edition of your own",
        "",
    ]
    return "\n".join(out)


def blocks(lib: Library) -> dict[str, str]:
    return {
        "pins": pins_line(),
        "numbers": numbers_line(lib),
        "sources": "\n".join(sources_table(lib, "catalog/pages/")),
        "kinds": "The kinds: " + ", ".join(f"`{k}` ({len(found)})" for k, found in lib.by_kind()) + ". The number is how many sources have that kind.",
    }


def filled(text: str, parts: dict[str, str], name: str) -> str:
    def one(m: re.Match) -> str:
        if m[1] not in parts:
            raise SystemExit(f"{name}: no block catalog:{m[1]} (there is: {', '.join(parts)})")
        return f"<!-- catalog:{m[1]} -->\n{parts[m[1]]}\n<!-- /catalog:{m[1]} -->"
    return re.sub(r"<!-- catalog:([a-z]+) -->.*?<!-- /catalog:\1 -->", one, text, flags=re.S)


# ---------------------------------------------------------------- the website

REPOSITORY = "https://github.com/meganixlibrary/meganixlibrary.github.io"  # where the collection is published
SITE = "https://meganixlibrary.github.io"  # the same files, served as they are (.nojekyll)

PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@TITLE@</title>
<meta name="description" content="@ABOUT@">
<link rel="canonical" href="@SITE@/">
<meta property="og:type" content="website">
<meta property="og:title" content="@TITLE@">
<meta property="og:description" content="@ABOUT@">
<meta property="og:url" content="@SITE@/">
<meta property="og:image" content="@SITE@/logo.png">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">@JSONLD@</script>
<link rel="icon" type="image/png" href="favicon.png">
<style>
:root { color-scheme: light dark; --bg: #fbfbfa; --fg: #1d2024; --soft: #5b6470; --line: #dde0e5; --card: #fff; --link: #2456b3; }
@media (prefers-color-scheme: dark) { :root { --bg: #14171a; --fg: #e3e6e9; --soft: #99a2ac; --line: #2b3138; --card: #1b1f24; --link: #8ab4f8; } }
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--fg); font: 16px/1.55 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }
main { max-width: 58rem; margin: 0 auto; padding: 3rem 1.25rem 4rem; }
h1 { font-size: 2.6rem; line-height: 1.1; margin: 0 0 .5rem; letter-spacing: -.02em; }
h2 { font-size: 1.3rem; margin: 2.8rem 0 .7rem; }
p, ul { margin: .6rem 0; }
ul { padding-left: 1.2rem; }
.lead { font-size: 1.2rem; margin: 0; }
header { display: flex; gap: 1.5rem; align-items: center; margin: 0 0 1.4rem; }
header img { flex: none; border-radius: 1rem; }
@media (max-width: 36rem) { header { flex-direction: column; align-items: flex-start; gap: 1rem; } }
.soft { color: var(--soft); font-size: .92rem; }
a { color: var(--link); text-decoration: none; }
a:hover { text-decoration: underline; }
code, pre { font: .88rem/1.5 ui-monospace, "SF Mono", Menlo, Consolas, monospace; }
pre { background: var(--card); border: 1px solid var(--line); border-radius: .5rem; padding: .8rem 1rem; overflow-x: auto; }
input { width: 100%; font: inherit; color: inherit; background: var(--card); border: 1px solid var(--line); border-radius: .5rem; padding: .7rem .9rem; }
input:focus { outline: 2px solid var(--link); outline-offset: 1px; }
ol { list-style: none; padding: 0; margin: .4rem 0 0; }
ol li { padding: .55rem 0; border-bottom: 1px solid var(--line); }
ol li a:first-child { font-weight: 600; }
ol li span { display: block; overflow-wrap: anywhere; }
table { width: 100%; border-collapse: collapse; }
th, td { text-align: left; vertical-align: top; padding: .5rem .8rem .5rem 0; border-bottom: 1px solid var(--line); }
th { font-size: .85rem; color: var(--soft); font-weight: 600; }
td.n, th.n { text-align: right; white-space: nowrap; }
td.l { white-space: nowrap; font-size: .88rem; }
td span { display: block; }
</style>
</head>
<body>
<main>
<header>
<img src="logo.png" width="136" height="136" alt="The logo of the MegaNix Library: an open book with a snowflake above it">
<div>
<h1>@NAME@</h1>
<p class="lead">@TAGLINE@.</p>
</div>
</header>
<p>@NUMBERS@ The manuals of NixOS, Nixpkgs, Nix and Home Manager, every option and every package of NixOS @RELEASE@, the NixOS wiki, the ArchWiki, the documentation of systemd, the kernel, Btrfs and cryptsetup, and the guides of community projects. Copied from their sources and converted to Markdown, one page per file. Every page names its source, its upstream address and its licence. Nothing is rewritten or summarised.</p>
<p><a href="@REPO@">The repository on GitHub</a> · <a href="@REPO@/blob/main/README.md">README</a> · <a href="llms.txt">llms.txt</a></p>

<h2>Find a page</h2>
<input id="q" type="search" placeholder="services.openssh.enable   flakes   suspend   btrfs snapshot" autocomplete="off" spellcheck="false" aria-label="Search the titles and headings of all pages">
<p id="state" class="soft">Looks in the titles and headings of all @PAGES@ pages. The search tool in the repository also looks in their text.</p>
<ol id="found"></ol>

<h2>Get it</h2>
<pre>git clone --depth 1 @REPO@ meganix
cd meganix
python3 tools/nixlib.py find enable flakes</pre>
<p>It needs Python 3 and nothing else. Copy it, mirror it, give it to your tools and your language model: that is what it is for. You can also fork it, refresh it with its build tool and publish a newer edition of your own: <a href="@REPO@/blob/main/CONTRIBUTING.md#publishing-your-own-edition">CONTRIBUTING</a> says how.</p>

<h2>What it is for</h2>
<ul>
<li><b>Offline NixOS documentation.</b> The manuals, the options, the packages and the wikis in one folder, to read and <code>grep</code> without a network.</li>
<li><b>Context for an AI coding agent.</b> Claude Code, Codex, Cursor and other agents that read files can search the library and answer from the real manuals, instead of guessing the name of an option. <a href="AGENTS.md">AGENTS.md</a> tells them where to look.</li>
<li><b>A corpus for retrieval (RAG), and a dataset.</b> Clean Markdown, one page per file, one line of JSON per page in the catalog, and a licence on every page.</li>
<li><b>One search for everything.</b> An option, a package, an error message or plain words, across all @COUNT@ sources.</li>
</ul>

<h2>For a language model</h2>
<p>This site serves the repository as it is, so a program can read it without a clone.</p>
<ul>
<li><a href="llms.txt"><code>/llms.txt</code></a>: where to start</li>
<li><a href="AGENTS.md"><code>/AGENTS.md</code></a>: where to look first, how the paths of pages are formed, which source to trust for which question</li>
<li><a href="catalog/pages.jsonl"><code>/catalog/pages.jsonl</code></a>: one line of JSON per page, with its path, title, source, licence, address and headings</li>
<li><code>/docs/&lt;source&gt;/&lt;page&gt;.md</code>: every page as Markdown</li>
</ul>

<h2>The sources</h2>
<table>
<thead><tr><th>Source</th><th class="n">Pages</th><th>Licence</th></tr></thead>
<tbody>
@SOURCES@
</tbody>
</table>
<p class="soft">The revision and date of each source are in <a href="@REPO@/blob/main/catalog/SOURCES.md">catalog/SOURCES.md</a>. What could not be copied has a link in <a href="@REPO@/blob/main/catalog/ELSEWHERE.md">catalog/ELSEWHERE.md</a>.</p>

<h2>Licences</h2>
<p>MegaNix is a collection and has no licence of its own. Each source keeps its licence: every page names it, and its text is in <a href="@REPO@/blob/main/LICENSES/README.md">LICENSES/</a>. All of them allow copying and passing on; some ask that the licence and the credit go along with the pages. The tools, the catalog and this page are MegaNix's own work, under MIT No Attribution.</p>
<p class="soft">MegaNix is not official. The NixOS project and the other sources did not make this collection and do not endorse it.</p>
</main>
<script>
(function () {
  var REPO = "@REPO@/blob/main/";
  var q = document.getElementById("q"), state = document.getElementById("state"), found = document.getElementById("found");
  var first = state.textContent, pages = null, loading = null, timer = 0;

  function load() {
    if (!loading) {
      state.textContent = "Loading the catalog ...";
      loading = fetch("catalog/pages.jsonl").then(function (r) {
        if (!r.ok) throw new Error(r.status);
        return r.text();
      }).then(function (text) {
        pages = text.split("\n").filter(Boolean).map(function (line) {
          var p = JSON.parse(line);
          p.t = p.title.toLowerCase();
          p.h = p.headings.map(function (h) { return h.toLowerCase().replace(/`/g, ""); });
          p.p = p.path.toLowerCase();
          return p;
        });
      });
    }
    return loading;
  }

  function address(path) { return path.split("/").map(encodeURIComponent).join("/"); }

  function add(parent, tag, text, href) {
    var e = document.createElement(tag);
    e.textContent = text;
    if (href) e.href = href;
    parent.appendChild(e);
    return e;
  }

  function show() {
    var words = q.value.toLowerCase().split(/\s+/).filter(Boolean), hits = [];
    found.textContent = "";
    if (!words.length) { state.textContent = first; return; }
    for (var i = 0; i < pages.length; i++) {
      var p = pages[i], score = 0, heading = "", ok = true;
      for (var w = 0; w < words.length && ok; w++) {
        var word = words[w], at = -1, whole = false;
        if (p.t === word) { score += 14; continue; }
        if (p.t.indexOf(word) >= 0) score += 8;
        for (var k = 0; k < p.h.length && !whole; k++) {
          if (p.h[k] === word) { at = k; whole = true; }
          else if (at < 0 && p.h[k].indexOf(word) >= 0) at = k;
        }
        if (at >= 0) { score += whole ? 7 : 2; if (!heading) heading = p.headings[at]; }
        else if (p.t.indexOf(word) < 0) { if (p.p.indexOf(word) >= 0) score += 1; else ok = false; }
      }
      if (ok) hits.push([score - p.t.length / 200, p, heading]);
    }
    hits.sort(function (a, b) { return b[0] - a[0]; });
    state.textContent = !hits.length ? "No page has all of these words in its title or headings."
      : (hits.length === 1 ? "1 page" : hits.length + " pages") + (hits.length > 50 ? ", the first 50 shown" : "");
    hits.slice(0, 50).forEach(function (hit) {
      var p = hit[1], li = document.createElement("li");
      add(li, "a", p.title, REPO + address(p.path));
      if (hit[2]) add(li, "span", hit[2].replace(/`/g, ""));
      var line = add(li, "span", p.path + "  ");
      line.className = "soft";
      add(line, "a", "as Markdown", address(p.path));
      found.appendChild(li);
    });
  }

  function ask() { load().then(show, function () { state.textContent = "The catalog could not be loaded."; }); }

  q.addEventListener("input", function () { clearTimeout(timer); timer = setTimeout(ask, 150); });
  var given = new URLSearchParams(location.search).get("q");
  if (given) { q.value = given; ask(); }
})();
</script>
</body>
</html>
"""


def index_html(lib: Library) -> str:
    """The front page of the website: what the collection is, a search in the titles and headings of the catalog, and
    the sources. One file that loads nothing from elsewhere. The site serves the repository as it is, so every path
    of the repository works there too; a page is shown by GitHub, which draws Markdown."""
    e = html.escape
    name, _, tagline = title().partition(":")
    tagline = tagline.strip()
    pages, _ = lib.total()
    rows = []
    for _, found in lib.by_kind():
        for s in found:
            rows.append(f'<tr><td><a href="{REPOSITORY}/blob/main/catalog/pages/{s["id"]}.md">{e(s["name"])}</a>'
                        f'<span class="soft">{e(sentence(s["description"]))}</span></td>'
                        f'<td class="n">{s["pages"]:,}</td><td class="l">{e(s["license"])}</td></tr>')
    about = (f"{numbers_line(lib)} Manuals, every option and package of NixOS {PINS['release']}, the NixOS wiki, the ArchWiki, "
             "systemd and Home Manager, converted to Markdown. Offline, searchable, made for language models and people. Unofficial.")
    parts = {
        "TITLE": e(title()),
        "NAME": e(name.strip()),
        "TAGLINE": e(tagline[:1].upper() + tagline[1:]),
        "ABOUT": e(about),
        "JSONLD": json_ld(lib, about),
        "COUNT": str(len(lib.sources)),
        "NUMBERS": e(numbers_line(lib)),
        "RELEASE": e(PINS["release"]),
        "PAGES": f"{pages:,}",
        "SOURCES": "\n".join(rows),
        "REPO": REPOSITORY,
        "SITE": SITE,
    }
    return re.sub(r"@([A-Z]+)@", lambda m: parts[m[1]], PAGE)


# ---------------------------------------------------------------- for search engines

ENTRY = ("llms.txt", "AGENTS.md", "README.md", "CONTRIBUTING.md", "catalog/SOURCES.md", "catalog/ELSEWHERE.md", "LICENSES/README.md")
KEYWORDS = ("NixOS", "NixOS documentation", "Nix", "Nixpkgs", "Home Manager", "NixOS options", "NixOS wiki", "Nix flakes", "offline documentation",
            "Markdown", "LLM", "llms.txt", "AI coding agents", "retrieval-augmented generation", "systemd", "ArchWiki", "Hyprland")


def newest(lib: Library) -> str:
    """The date of the newest source: when the collection last changed, without asking a clock."""
    return max((str(s.get("date") or "") for s in lib.sources), default="")


def robots_txt() -> str:
    return (f"# {title().partition(':')[0]}: everything here may be read, by people and by programs.\n"
            f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


def sitemap_xml(lib: Library) -> str:
    """Every file worth reading, for a search engine: the front page, the files to start from, the list of pages of each
    source, and the pages. A wiki page has the date of its last edit, any other page the date of its source."""
    day = re.compile(r"\d{4}-\d{2}-\d{2}$")
    last = newest(lib)
    urls = [("", last)] + [(name, last) for name in ENTRY if (OUT / name).exists() or name == "llms.txt" or name.startswith(("catalog/", "LICENSES/"))]
    urls += [(f"catalog/pages/{s['id']}.md", str(s.get("date") or last)) for s in lib.sources]
    for s in lib.sources:
        for p in lib.pages[s["id"]]:
            urls.append((p["path"], str(p.get("updated") or s.get("date") or last)))
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, date in urls:
        loc = html.escape(f"{SITE}/{urllib.parse.quote(path, safe='/')}")
        out.append(f"<url><loc>{loc}</loc>" + (f"<lastmod>{date}</lastmod>" if day.match(date) else "") + "</url>")
    return "\n".join(out + ["</urlset>", ""])


def json_ld(lib: Library, about: str) -> str:
    """What the front page tells a search engine in its own words (schema.org): the site with its search, and the collection as a dataset."""
    name = title().partition(":")[0].strip()
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": name, "description": about, "inLanguage": "en",
             "potentialAction": {"@type": "SearchAction", "target": {"@type": "EntryPoint", "urlTemplate": f"{SITE}/?q={{search_term_string}}"},
                                 "query-input": "required name=search_term_string"}},
            {"@type": "Dataset", "@id": f"{SITE}/#dataset", "name": title(), "description": about, "url": f"{SITE}/", "sameAs": REPOSITORY,
             "keywords": list(KEYWORDS), "inLanguage": "en", "isAccessibleForFree": True, "version": f"NixOS {PINS['release']}",
             "dateModified": newest(lib), "license": f"{REPOSITORY}/blob/main/LICENSES/README.md",
             "creator": {"@type": "Organization", "name": f"{name} contributors", "url": f"{SITE}/"},
             "distribution": [{"@type": "DataDownload", "encodingFormat": "application/zip", "contentUrl": f"{REPOSITORY}/archive/refs/heads/main.zip"},
                              {"@type": "DataDownload", "encodingFormat": "application/jsonl", "contentUrl": f"{SITE}/catalog/pages.jsonl"}],
             "isBasedOn": sorted({str(s["homepage"]) for s in lib.sources if s.get("homepage")})},
        ],
    }
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


# ---------------------------------------------------------------- all of it

def generate(merge: list[Path] = ()) -> tuple[dict[str, str], list[str]]:
    """Every generated file as path -> text, and what a person should know about this run."""
    lib = Library()
    pointers, notes = elsewhere(lib, merge)
    files = {
        "catalog/pages.jsonl": pages_jsonl(lib),
        "catalog/SOURCES.md": sources_md(lib),
        "catalog/sources.json": sources_json(lib),
        "catalog/elsewhere.json": "[\n" + ",\n".join(json.dumps(p, ensure_ascii=False) for p in pointers) + "\n]\n",  # one pointer, one line
        "catalog/ELSEWHERE.md": elsewhere_md(pointers),
        "LICENSES/README.md": licenses_md(lib),
        "llms.txt": llms_txt(lib),
        "index.html": index_html(lib),
        ".nojekyll": "",  # tells GitHub Pages to serve the files as they are and not to build a site from them
        "robots.txt": robots_txt(),
        "sitemap.xml": sitemap_xml(lib),
    }
    for s in lib.sources:
        files[f"catalog/pages/{s['id']}.md"] = page_list(s, lib.pages[s["id"]])
    parts = blocks(lib)
    for name in ("README.md", "AGENTS.md"):
        if (OUT / name).exists():
            files[name] = filled((OUT / name).read_text(encoding="utf-8"), parts, name)
    return files, lib.notes + notes


def differences(files: dict[str, str]) -> list[str]:
    """What is on disk and isn't what generate() gives."""
    out = []
    for name, text in sorted(files.items()):
        f = OUT / name
        if not f.exists():
            out.append(f"{name} (not there)")
        elif f.read_text(encoding="utf-8") != text:
            out.append(name)
    lists = CATALOG / "pages"
    out += [f"catalog/pages/{f.name} (no such source)" for f in sorted(lists.glob("*.md")) if f"catalog/pages/{f.name}" not in files] if lists.exists() else []
    return out


def lost_paths(files: dict[str, str]) -> list[str]:
    """Paths that the hand-written files at the top name and that don't exist: a recipe that no longer works."""
    out = []
    for name in TOP:
        f = OUT / name
        text = files.get(name) or (f.read_text(encoding="utf-8") if f.exists() else "")
        found = re.findall(r"(?<![\w/.<>-])((?:docs|catalog|tools|LICENSES)/[\w@+,.()/-]*)", text)
        for path in dict.fromkeys(p.rstrip(".,:;)") for p in found):
            if path not in files and not (OUT / path).exists() and not (REPO / path).exists():
                out.append(f"{name} names {path}, which isn't there")
    return out


def stale() -> list[str]:
    """For tools/check.py: the reasons why the catalog isn't up to date with docs/. Empty when it is."""
    files, _ = generate()
    return differences(files) + lost_paths(files)


def main() -> int:
    ap = argparse.ArgumentParser(description="Makes the catalog files from docs/.")
    ap.add_argument("--check", action="store_true", help="write nothing; name what would change, exit code 1 if anything")
    ap.add_argument("--merge", nargs="+", metavar="FILE", default=[], type=Path, help="add the pointers in these JSON files to catalog/elsewhere.json")
    args = ap.parse_args()
    files, notes = generate(args.merge)
    changed = differences(files)
    lost = lost_paths(files)
    for n in notes + lost:
        print(f"note: {n}")
    if args.check:
        for c in changed:
            print(f"not up to date: {c}")
        return 1 if changed or lost else 0
    for name, text in files.items():
        f = OUT / name
        if not f.exists() or f.read_text(encoding="utf-8") != text:
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(text, encoding="utf-8")
    for f in sorted((CATALOG / "pages").glob("*.md")):
        if f"catalog/pages/{f.name}" not in files:
            f.unlink()
    for c in changed:
        print(f"removed: {c}" if c.endswith("(no such source)") else f"written: {c}")
    print(f"catalog: {len(files)} files, {len(changed)} changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
