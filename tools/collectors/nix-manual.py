#!/usr/bin/env python3
"""Nix reference manual, for the Nix that the pinned Nixpkgs ships as "nix": every page, also the ones upstream
generates while building the manual (each command, the settings of nix.conf, the built-ins, the store types).

The manual is built twice from the pinned Nixpkgs. The "doc" output of nix comes from the binary cache and is the HTML
that nix.dev shows. The second build is the same manual with the Markdown kept that upstream's build writes next to
the HTML and then leaves behind; its HTML has to be the same, byte for byte, as the one from the cache. The pages are
made from the HTML, because only there every include, generated list and anchor is worked out. The Markdown says which
quotes, dashes and dots upstream typed and which ones the HTML renderer made out of ' " -- and ...
"""
import html
import os
import posixpath
import re
import sys
import urllib.parse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import _nixdocs as A  # noqa: E402
from common import MAX_PAGE, PINS, Source, collect, git_source, headings, nixpkgs, run, slug  # noqa: E402

# Both builds are for x86_64-linux, whatever computer this runs on: that is what the binary cache and nix.dev have.
BUILDS = """
{ nixpkgs }:
let
  pkgs = import nixpkgs { config = { }; overlays = [ ]; system = "x86_64-linux"; };
  parts = builtins.getAttr ("nixComponents_" + builtins.replaceStrings [ "." ] [ "_" ] (pkgs.lib.versions.majorMinor pkgs.nix.version)) pkgs.nixVersions;
in
{
  version = pkgs.nix.version;
  html = pkgs.nix.doc;
  markdown = parts.nix-manual.overrideAttrs (old: {
    postInstall = (old.postInstall or "") + "\\ncp -r markdown $out/share/doc/nix/markdown\\n";
  });
}
"""
TYPOGRAPHIC = {"‘": "'", "’": "'", "“": '"', "”": '"', "…": "...", "–": "--", "—": "---"}
MARKUP = re.compile(r"[\s*_\x60\[\]\\]")
AROUND = ((16, 16), (8, 8), (4, 4), (8, 0), (0, 8), (2, 2), (4, 0), (0, 4))  # how many characters before and after to compare
SIGNS = re.compile(r"[\\\x60*_\[\]<>]")  # what Markdown would read as its own in a title


def nix(tool: str, attribute: str, checkout: Path, *more: str) -> str:
    return run(tool, *more, "-E", BUILDS, "-A", attribute, "--argstr", "nixpkgs", checkout).strip().split("\n")[-1]


def same_files(a: Path, b: Path) -> bool:
    names = [sorted(p.relative_to(d) for p in d.rglob("*") if p.is_file()) for d in (a, b)]
    return names[0] == names[1] and all((a / p).read_bytes() == (b / p).read_bytes() for p in names[0])


def contents(manual: Path) -> list[tuple[str, str, str]]:
    """(path without .html, title, the chapters it's in) of every page, in the order of the manual's sidebar."""
    numbered: dict[str, str] = {}
    out: dict[str, tuple[str, str, str]] = {}
    for href, number, inner in re.findall(r'<a href="([^"#]+)\.html"[^>]*>(?:<strong[^>]*>([\d.]+)</strong>)?(.*?)</a>', (manual / "toc.html").read_text(encoding="utf-8"), flags=re.S):
        title = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        levels = number.rstrip(".").split(".") if number else []
        numbered[number] = title
        above = [numbered.get(".".join(levels[:i]) + ".", "") for i in range(1, len(levels))]
        out.setdefault(href, (href, title, " > ".join([a for a in above if a] + [title])))
    return list(out.values())


def prepare(page: str) -> str:
    """The text part of a page of the HTML manual, with the few things changed that pandoc would read wrongly."""
    h = page[page.index("<main>") + 6 : page.rindex("</main>")]
    h = re.sub(r"<!--.*?-->", "", h, flags=re.S)
    h = re.sub(r'<dt id="([^"]+)">(.*?)</dt>', r'<dt><span id="\1">\2</span></dt>', h, flags=re.S)
    h = re.sub(r"<code>(.*?)</code>", lambda m: "<code>" + re.sub(r"</?var>", "", m[1]) + "</code>", h, flags=re.S)
    h = re.sub(r'<span class="img-wrapper">.*?</span>|<input[^>]*>', "", h, flags=re.S)
    parts = re.split(r"(<pre>.*?</pre>|<code[^>]*>.*?</code>)", h, flags=re.S)
    for i in range(0, len(parts), 2):  # mathematics for MathJax, outside code: \( ... \) in a line and \[ ... \] on its own
        parts[i] = re.sub(r"<p>\s*\\\[(.+?)\\\]\s*</p>", r'<pre><code class="nixlib-display-math">\1</code></pre>', parts[i], flags=re.S)
        parts[i] = re.sub(r"\\\[(.+?)\\\]", r'<code class="nixlib-display-math">\1</code>', parts[i], flags=re.S)
        parts[i] = re.sub(r"\\\((.+?)\\\)", r'<code class="nixlib-math">\1</code>', parts[i], flags=re.S)
    return "".join(parts)


def as_typed(blocks: list[dict], markdown: str) -> None:
    """mdBook's HTML has typographic quotes, dashes and dots, also where upstream typed ' " -- and ... This puts back
    what upstream typed. Every such character in the text is looked up in upstream's Markdown of the same page, by the
    characters before and after it, with spaces and Markdown's own signs left out on both sides. It stays only when
    upstream has it there too. The search goes on from the place found last, so that the same words further down the
    page are not mixed up."""
    typed = MARKUP.sub("", re.sub(r"\]\([^)\s]*\)", "]", html.unescape(re.sub(r"<!--.*?-->", "", markdown, flags=re.S))))
    literal, plain, n = {}, [], 0
    for c in typed:
        if c in TYPOGRAPHIC:
            literal[n] = c
        plain.append(TYPOGRAPHIC.get(c, c))
        n += len(plain[-1])
    upstream = "".join(plain)
    found, plain, n = [], [], 0
    for node in A.nodes(blocks):
        if node["t"] not in ("Str", "Code", "CodeBlock"):
            continue
        s = node["c"] if node["t"] == "Str" else node["c"][1]
        ours = node["t"] == "Str" or any(c.startswith("nixlib-") for c in node["c"][0][1])  # text and mathematics, not code
        for i, c in enumerate(s):
            if MARKUP.match(c):
                continue
            if ours and c in TYPOGRAPHIC:
                found.append((node, i, n))
            plain.append(TYPOGRAPHIC.get(c, c))
            n += len(plain[-1])
    here = "".join(plain)
    change: dict[int, tuple[dict, set[int]]] = {}
    last = 0
    for node, i, n in found:
        c = (node["c"] if node["t"] == "Str" else node["c"][1])[i]
        for before, after in AROUND:
            start = max(0, n - before)
            wanted = here[start : n + len(TYPOGRAPHIC[c]) + after]
            at = upstream.find(wanted, max(0, last - (n - start)))
            at = upstream.find(wanted) if at < 0 else at
            if at >= 0:
                last = at + n - start
                break
        if at < 0 or literal.get(last) != c:
            change.setdefault(id(node), (node, set()))[1].add(i)
    for node, where in change.values():
        s = node["c"] if node["t"] == "Str" else node["c"][1]
        s = "".join(TYPOGRAPHIC[c] if i in where else c for i, c in enumerate(s))
        if node["t"] == "Str":
            node["c"] = s
        else:
            node["c"][1] = s


class Page:
    def __init__(self, key: str, title: str, nav: str, manual: Path, markdown: Path, base: str, pages: set[str]):
        self.key, self.nav, self.base, self.pages = key, nav, base, pages
        self.links: list[tuple[str, str]] = []  # (page, anchor upstream) of every link to a page of the manual
        blocks = A.read(prepare((manual / f"{key}.html").read_text(encoding="utf-8")), "html")["blocks"]
        as_typed(blocks, (markdown / f"{key}.md").read_text(encoding="utf-8"))
        blocks = A.walk(blocks, self.clean)
        blocks, self.title = self.titled(blocks, title)
        blocks = self.entries(self.without_contents(blocks))
        self.top: list[str] = []          # the anchors upstream before the first heading
        self.heads: list[list[str]] = []  # and for every heading the ones in it and in the text below it
        for b in blocks:
            if b["t"] == "Header":
                self.heads.append([])
            (self.heads[-1] if self.heads else self.top).extend(A.ids(b))
        self.text = A.write(A.join_lists(A.walk(blocks, self.finish)))
        self.lines = headings(self.text)
        assert len(self.lines) == len(self.heads), f"{key}: {len(self.lines)} headings written, {len(self.heads)} expected"

    def clean(self, n: dict) -> object:
        t = n["t"]
        if t in ("RawBlock", "RawInline"):
            return None
        if t == "Div":
            return n["c"][1]
        if t == "Code":
            classes = n["c"][0][1]
            if "nixlib-math" in classes or "nixlib-display-math" in classes:
                return A.node("Math", {"t": "InlineMath" if "nixlib-math" in classes else "DisplayMath"}, n["c"][1])
            return A.node("Code", A.NO_ATTR, n["c"][1])
        if t == "CodeBlock":
            if "nixlib-display-math" in n["c"][0][1]:
                return A.node("Para", [A.node("Math", {"t": "DisplayMath"}, "\n" + n["c"][1].strip("\n") + "\n")])
            return A.code_block(n)
        if t == "Image":  # no pictures in this library: a link to the picture
            url = self.outside(n["c"][2][0])
            return A.node("Link", A.NO_ATTR, n["c"][1] or [A.Str(posixpath.basename(url))], [url, ""])
        if t == "Link":
            (name, classes, _), inside, (url, _) = n["c"]
            if "header" in classes:  # the link every heading has to itself
                return inside
            if name:  # an anchor that links to itself, or to something else
                return A.node("Span", [name, [], []], inside if url == "#" + name else [A.node("Link", A.NO_ATTR, inside, [url, ""])])
            return A.node("Link", A.NO_ATTR, inside, [url, ""])
        if t == "Span":
            name = n["c"][0][0]
            if not name:
                return n["c"][1]
            return A.node("Span", [name, [], []], A.walk(n["c"][1], lambda m: m["c"][1] if m["t"] == "Link" and m["c"][2][0] == "#" + name else m))
        return n

    @staticmethod
    def titled(blocks: list[dict], title: str) -> tuple[list[dict], str]:
        """Every page gets one heading of level 1, its title. A page that upstream wrote like a manual page (Name,
        Synopsis, Description, all of level 1) gets the title from the sidebar, and its headings go one level down."""
        first = [i for i, b in enumerate(blocks) if b["t"] == "Header" and b["c"][0] == 1]

        def lower(some: list[dict]) -> list[dict]:
            return [A.node("Header", min(b["c"][0] + 1, 6), *b["c"][1:]) if b["t"] == "Header" else b for b in some]

        if first == [0]:
            return blocks, A.text(blocks[0]["c"][2]).strip()
        if first[:1] == [0] and re.sub(r"\W", "", A.text(blocks[0]["c"][2])).lower() == re.sub(r"\W", "", title).lower():
            return blocks[: first[1]] + lower(blocks[first[1] :]), title
        return [A.node("Header", 1, A.NO_ATTR, A.words(title))] + (lower(blocks) if first else blocks), title

    @staticmethod
    def without_contents(blocks: list[dict]) -> list[dict]:
        """Without a list right under a heading that only repeats the headings below it, each as a link to it."""
        in_headings = {i for b in blocks if b["t"] == "Header" for i in A.ids(b)}

        def repeats(items: list[list[dict]]) -> bool:
            for item in items:
                line = A.trim(item[0]["c"]) if item and item[0]["t"] in ("Plain", "Para") else []
                if len(line) != 1 or line[0]["t"] != "Link" or line[0]["c"][2][0][:1] != "#" or line[0]["c"][2][0][1:] not in in_headings:
                    return False
                if not all(more["t"] == "BulletList" and repeats(more["c"]) for more in item[1:]):
                    return False
            return True

        return [b for b, before in zip(blocks, [None, *blocks]) if not (b["t"] == "BulletList" and (before or b)["t"] in ("Header", "BulletList") and len(b["c"]) > 1 and repeats(b["c"]))]

    @staticmethod
    def entries(blocks: list[dict]) -> list[dict]:
        """A list of entries that each start with a name that has an anchor (the options of a command, the settings of
        nix.conf, the terms of the glossary) and the list of built-ins become headings with their text below: Markdown
        has an anchor for a heading only, and a long page can only be cut at headings. Not when more text of the same
        section follows the list: it would be read as text of the last entry. A note is the exception, because every
        list of options ends with one: it stays where it is, and a line above it says that the last entry ends there."""

        def name(item: list[dict]) -> list[dict]:
            """The first line of an entry, when it starts with an anchor and is short enough to be a name."""
            line = item[0]["c"] if item and item[0]["t"] in ("Plain", "Para") else []
            line = line[: next((i for i, x in enumerate(line) if x["t"] == "LineBreak"), len(line))]
            return line if line and line[0]["t"] == "Span" and len(A.text(line)) <= 100 else []

        out, level = [], 1
        for i, b in enumerate(blocks):
            if b["t"] == "Header":
                level = b["c"][0]
            note = b["t"] == "BulletList" and blocks[i + 1 : i + 2] and blocks[i + 1]["t"] == "BlockQuote"
            after = blocks[i + 2 : i + 3] if note else blocks[i + 1 : i + 2]
            fits = level < 6 and (not after or (after[0]["t"] == "Header" and after[0]["c"][0] <= level + 1))
            if b["t"] == "BulletList" and fits and all(name(item) for item in b["c"]):
                found = [(name(item), [A.node("Para", item[0]["c"][len(name(item)) + 1 :]), *item[1:]]) for item in b["c"]]
            elif b["t"] == "DefinitionList":
                found = [(term, [x for d in texts for x in d]) for term, texts in b["c"]]
            else:
                out.append(b)
                continue
            for term, below in found:
                out.append(A.node("Header", level + 1, A.NO_ATTR, term) if fits else A.node("Para", [A.node("Strong", term)]))
                out += [A.node("Para", x["c"]) if x["t"] == "Plain" else x for x in below if x["c"]]
            if note:
                out.append({"t": "HorizontalRule"})
        return out

    def outside(self, url: str) -> str:
        """The full address of something that isn't a page here."""
        return urllib.parse.urljoin(self.base + self.key + ".html", url)

    def finish(self, n: dict) -> object:
        t = n["t"]
        if t == "Span":
            return n["c"][1]
        if t == "Header":
            return A.node("Header", n["c"][0], A.NO_ATTR, A.trim(n["c"][2]))
        if t in ("Para", "Plain"):
            return A.node(t, A.trim(n["c"])) if A.trim(n["c"]) else None
        if t == "BlockQuote":
            return A.admonition(n)
        if t == "Table":
            return A.table(n)
        if t == "Link":
            url = n["c"][2][0]
            if not re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", url):
                path, _, anchor = url.partition("#")
                to = posixpath.normpath(posixpath.join(posixpath.dirname(self.key), urllib.parse.unquote(path))) if path else self.key + ".html"
                if to.endswith(".html") and to[:-5] in self.pages:
                    self.links.append((to[:-5], urllib.parse.unquote(anchor)))
                    url = f"nixlib-link:{len(self.links) - 1}"
                else:
                    url = self.outside(url)
            return A.node("Link", A.NO_ATTR, n["c"][1], [url, ""])
        return n

    def anchors(self) -> dict[str, str]:
        """For every anchor upstream the anchor here: the one of the heading it's in or under, "" for the top of the page."""
        out, seen = {a: "" for a in self.top}, Counter()
        for (_, _, text), names in zip(self.lines, self.heads):
            here = slug(text) + (f"-{seen[slug(text)]}" if seen[slug(text)] else "")
            seen[slug(text)] += 1
            for a in names:
                out.setdefault(a, here)
        return out

    def upstream(self, n: int) -> str:
        """The anchor upstream of heading number n; of the nearest heading above it when it has none of its own."""
        return next((names[0] for names in reversed(self.heads[: n + 1]) if names), "")

    def body(self, anchors: dict[str, dict[str, str]]) -> str:
        def link(m: re.Match, short: bool) -> str:
            to, anchor = self.links[int(m[1])]
            here = anchors[to].get(anchor, "") if anchor else ""
            return f"](#{here})" if short and to == self.key and here else f"](nixlib:{to}{'#' + here if here else ''})"

        long = re.sub(r"\]\(nixlib-link:(\d+)\)", lambda m: link(m, False), self.text)
        # a link inside a page is short, unless the page is cut in parts: then common.py has to find the part
        return long if len(long) > MAX_PAGE else re.sub(r"\]\(nixlib-link:(\d+)\)", lambda m: link(m, True), self.text)


class Parts:
    """The address upstream of every part of a page that common.py cuts.

    common.py asks for the anchor of a part with the words of its heading and nothing else. Upstream numbers headings
    with the same words (format, format-1, format-2), so the words don't say which one is meant. This object follows
    common.py while it cuts (it picks the headings to cut at in the same way) and so knows which heading of the page
    each question is about. If common.py starts to cut in another way, this stops with an error."""

    def __init__(self) -> None:
        self.pages: dict[str, Page] = {}  # path of a page -> the page
        self.now: list[dict] = []          # what is being cut: a page, and inside it a part that is too long itself

    def follow(self, c: object) -> None:
        cut = c._parts

        def parts(name: str, fields: dict, body: str, top: str = "") -> None:
            page = self.pages[top or name]
            inside = self.now[-1]["below"] if top else list(range(1, len(page.lines)))  # the headings in this text, as numbers in the page
            hs = [h for h in headings(body) if h[0] > 0]
            if len(hs) != len(inside):
                raise RuntimeError(f"{name}: common.py cuts long pages in another way than this collector follows")
            level = next((l for l in range(1, 7) if sum(h[1] == l for h in hs) >= 2), 0)
            at = [i for i, h in enumerate(hs) if h[1] <= level]
            self.now.append({"page": page, "name": name, "below": [], "cuts": [(inside[a], hs[a][2], inside[a + 1 : b]) for a, b in zip(at, [*at[1:], len(hs)])]})
            cut(name, fields, body, top)
            if self.now.pop()["cuts"]:
                raise RuntimeError(f"{name}: common.py cuts long pages in another way than this collector follows")

        c._parts = parts

    def anchor(self, plain: str) -> str:
        now = self.now[-1]
        letters = lambda s: re.sub(r"\W", "", s)
        if not now["cuts"] or letters(plain) != letters(re.sub(r"\]\([^)]*\)", "", now["cuts"][0][1])):
            raise RuntimeError(f"{now['name']}: common.py cuts long pages in another way than this collector follows")
        n, _, now["below"] = now["cuts"].pop(0)
        found = now["page"].upstream(n)
        assert found, f"{now['name']}: no anchor upstream for {plain}"
        return found


def main() -> None:
    packages = nixpkgs()
    version = nix("nix-instantiate", "version", packages.path, "--eval", "--strict").strip('"')
    cached = Path(nix("nix-build", "html", packages.path, "--no-out-link", "--cores", "4", "--max-jobs", "2")) / "share/doc/nix/manual"
    built = Path(nix("nix-build", "markdown", packages.path, "--no-out-link", "--cores", "4", "--max-jobs", "2")) / "share/doc/nix"
    if not same_files(cached, built / "manual"):
        raise RuntimeError("the manual built here is not the one from the binary cache, so its Markdown can't be trusted")
    src = git_source("nix", "https://github.com/NixOS/nix.git", version, paths=["/COPYING", "/doc/manual/meson.build"])
    assert "license : 'LGPL-2.1-or-later'" in (src.path / "doc/manual/meson.build").read_text(), "the licence of the manual changed"
    base = f"https://nix.dev/manual/nix/{'.'.join(version.split('.')[:2])}/"
    source = Source(id="nix-manual", name="Nix Reference Manual", homepage=base, license="LGPL-2.1-or-later", kind="nix", official=True,
                    description=f"The reference manual of Nix {version}, the Nix of NixOS {PINS['release']}: every command, the settings of nix.conf, the Nix language and its built-ins, the store, formats and protocols, and the release notes.",
                    attribution="Eelco Dolstra and the Nix contributors",
                    changes="Converted from the HTML of the built manual to Markdown, front matter added, links adjusted. Quotes, dashes and dots are as upstream typed them, not as the HTML renderer shows them. Lists of named entries (settings, options, built-ins, glossary terms, environment variables) are headings with their text below, when nothing but a note follows the list in its section; that note stays below the last entry, under a line. Pages written like a manual page have their headings one level lower, under the title. A page that is only a title has the list of the pages below it, from the sidebar of the manual. Tables with code blocks in their cells are lists. Lists of contents that only repeat the headings are left out, the picture is a link, and mathematics is between $ signs. The text itself is unchanged.")
    listed = [c for c in contents(cached) if re.sub(r"<!--.*?-->|\s", "", (cached / f"{c[0]}.html").read_text(encoding="utf-8").partition("<main>")[2].partition("</main>")[0], flags=re.S)]
    listed = listed[: int(os.environ.get("NIXLIB_LIMIT") or len(listed))]
    known = {c[0] for c in listed}
    with ThreadPoolExecutor(4) as pool:
        pages = list(pool.map(lambda c: Page(*c, cached, built / "markdown", base, known), listed))
    anchors = {p.key: p.anchors() for p in pages}
    bodies = {p.key: p.body(anchors) for p in pages}
    for p in pages:
        if len(p.lines) == 1 and "\n" not in p.text.strip():  # only a title: the pages below it in the sidebar, as upstream's sidebar lists them
            below = [(q.nav.count(" > ") - p.nav.count(" > ") - 1, q) for q in pages if q.nav.startswith(p.nav + " > ")]
            bodies[p.key] += "\n" + "".join(f"{'  ' * depth}- [{SIGNS.sub(lambda m: chr(92) + m[0], q.title)}](nixlib:{q.key})\n" for depth, q in below)
    with collect(source, checkout=src, license_files=["COPYING"], anchor=(parts := Parts()).anchor, external=lambda key: base + key + ".html") as c:
        parts.follow(c)
        for p in pages:
            parts.pages[c.page(p.key, title=p.title, body=bodies[p.key], url=base + p.key + ".html", nav=p.nav)] = p


if __name__ == "__main__":
    main()
