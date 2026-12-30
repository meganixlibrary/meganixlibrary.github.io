"""The documentation of a git repository, as pages.

Most community projects keep their documentation as Markdown in their repository, written for GitHub or for a site
generator (Hugo, VitePress, mdBook, MkDocs). A collector for such a source says which repository, which files, which
licence and how the upstream URL of a page is formed. This helper does the rest:

    repo = Repo("disko", "nix-community/disko", branch="master")
    repo.add("README.md", "docs/*.md")
    repo.collect(Source(id="disko", ...), license_files=["LICENSE"])

What happens to a file:

- a file in another markup (Org, MediaWiki) goes through pandoc first;
- front matter is read (for the title) and taken off;
- what a site generator adds to Markdown is worked out: Hugo shortcodes, VitePress containers, mdBook includes,
  MkDocs admonitions and tabs, GitHub alerts. A note becomes a quote that starts with "**Note:**";
- HTML is turned into Markdown (details, summary, line breaks, links, emphasis, code, tables, lists) or taken away
  (comments, styles, wrappers that only place things). Only a line break inside a table cell stays as <br>;
- pictures go: one with a description that says something becomes a link with that description, one that is what a
  table cell holds becomes a link too, badges vanish;
- headings: ids such as {#name} are taken off, "====" underlines become "#", and the page gets one title;
- links to other files that are pages become links between pages, links into one's own headings are checked against
  the headings that are really there, and every other relative link becomes the full upstream URL.

Code blocks and code spans are never touched: they are set aside first and put back last.

A source can be taken at the release this library describes instead of at upstream's newest state:
Repo(..., release="v" + packaged("niri")) takes the tag of the version that the pinned Nixpkgs has, and
Repo(..., release="release-" + PINS["release"]) a branch that upstream keeps per NixOS release. When upstream has no
such tag or branch, the collector says so and takes the branch.

Addresses of files on GitHub name the commit that was collected, not a branch, so they keep showing the text that was copied.

With NIXLIB_OFFLINE=1 a checkout that an earlier run fetched for the same branch, tag or commit is used as it is, without
asking upstream again. common.py has no such switch, so only the collectors that use this helper know it.
"""
from __future__ import annotations

import dataclasses
import fnmatch
import html
import os
import posixpath
import re
import sys
import unicodedata
from collections import Counter
from collections.abc import Callable, Iterable
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import MAX_PAGE, PINS, WORK, Checkout, Source, collect, git_source, nixpkgs, pandoc, run, slug  # noqa: E402

BLOCK, INLINE, ID = "B", "I", "H"   # what a placeholder stands for: a code block, a code span, the id of a heading or anchor
HOLE = re.compile(r"\x02([BIH])(\d+)\x03")
GONE = "\x02X\x03"                  # where a picture was
FENCE = re.compile(r"^([ \t]*(?:>[ \t]?)*[ \t]*(?:(?:[-*+]|\d{1,9}[.)])[ \t]+)*)(`{3,}|~{3,})(.*)$")       # also the first thing in a list item
HEADING = re.compile(r"^(#{1,6})[ \t]+(.*?)[ \t]*#*[ \t]*$")
ATTR = re.compile(r"""([\w:.-]+)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+))""")
TABLE_RULE = re.compile(r"^[ \t>]*\|?[ \t]*:?-+:?[ \t]*(\|[ \t]*:?-+:?[ \t]*)*\|?[ \t]*$")
TARGET = r"\(\s*(<[^>\n]*>|(?:[^()\s\\]|\\.|\((?:[^()\s\\]|\\.)*\))*)(\s+(?:\"[^\"\n]*\"|'[^'\n]*'))?\s*\)"
LINK = re.compile(r"(?<![\\!])\[((?:[^\[\]\\]|\\.|\[(?:[^\[\]\\]|\\.)*\])*)\]" + TARGET)
IMAGE = re.compile(r"!\[((?:[^\[\]\\]|\\.|\[[^\[\]]*\])*)\]" + TARGET)
REFERENCE = re.compile(r"(?<![\\!\]])\[((?:[^\[\]\\]|\\.)+)\](?:\[([^\[\]]*)\])?(?![\[(])")      # [text][label], [label][] or [label]; see defines()
DEFINITION = re.compile(r"^( {0,3}\[(?!\^)([^\]\n]+)\]:[ \t]*)(<[^>\n]*>|\S+)(.*)$", re.M)
BADGE = re.compile(r"shields\.io|deps\.rs/|badgen\.net|badge\.fury\.io|/badge\.svg|/badges?/|badge\.png|repology\.org/badge|garnix\.io/api/badges|codecov\.io|travis-ci|circleci\.com|liberapay\.com/assets|opencollective\.com/[^/]+/(?:tiers|backers|sponsors).*\.svg|builtwithnix\.org|flakehub\.com/f/.*/badge|img\.buymeacoffee|ko-fi\.com/img|deepwiki\.com/badge|zulipchat\.com/img|forthebadge|/workflows/.*\.svg", re.I)
DULL = re.compile(r"(?i)^(?:image|img|screenshot|screen ?shot|logo|banner|icon|badge|picture|photo|alt(?: text)?|demo|preview|untitled\w*|.*\blogo\b.*)?$")
WRAPPERS = "p|div|center|figure|figcaption|picture|section|article|header|footer|nav|main|aside|font|span|small|u|ins|mark|abbr|cite|sub|sup|tbody|thead|big|nobr"
MODIFIERS = r"mod\d?|ctrl|control|shift|alt|altgr|super|win|cmd|command|meta|opt|option|fn|hyper"       # keys that are held while another is pressed
# What this helper changes, said in the catalog entry of every source it makes: several licences ask for that.
CHANGES = ("Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML "
           "or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, "
           "and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.")
SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
TICK = "`"


@dataclasses.dataclass
class Doc:
    file: str                   # path in the repository
    path: str                   # path of the page in docs/<id>/, without .md
    url: str                    # where a person reads this page upstream
    title: str = ""             # filled in from the file when empty
    route: str = ""             # the address on upstream's site, for a generator where links follow addresses, not files
    meta: dict = dataclasses.field(default_factory=dict)      # the front matter, as plain strings
    text: str = ""              # the page while it is worked on, with code set aside
    kept: list = dataclasses.field(default_factory=list)      # what was set aside
    anchors: dict = dataclasses.field(default_factory=dict)   # anchor as upstream has it -> anchor in the page
    lost: set = dataclasses.field(default_factory=set)        # anchors of upstream that aren't at a heading
    ids: dict = dataclasses.field(default_factory=dict)       # the ids upstream gave to headings itself -> anchor in the page
    long: bool = False          # will be cut in parts
    notices: list = dataclasses.field(default_factory=list)   # copyright and licence lines that stood in comments of the file


def vitepress_slug(text: str) -> str:
    text = re.sub("[" + chr(0x300) + "-" + chr(0x36F) + "]", "", unicodedata.normalize("NFKD", text))
    text = re.sub(r"[\s~`!@#$%^&*()\-_+=\[\]{}|\\;:\"'“”‘’<>,.?/]+", "-", re.sub(r"[\x00-\x1f]", "", text))
    return re.sub(r"^(\d)", r"_\1", re.sub(r"-{2,}", "-", text).strip("-")).lower()


def mkdocs_slug(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[-\s]+", "-", re.sub(r"[^\w\s-]", "", text).strip().lower())


SLUGS: dict[str, Callable[[str], str]] = {"github": slug, "hugo": slug, "mdbook": slug, "vitepress": vitepress_slug, "mkdocs": mkdocs_slug}


def plain(text: str) -> str:
    """A heading without its Markdown: what a title is."""
    text = re.sub(r"!?\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"(?<![\\\w])([*_]{1,3})(?=\S)(.+?)(?<=\S)\1(?!\w)", r"\2", text)
    text = re.sub(r"(`+)(.+?)\1", r"\2", text)
    return re.sub(r"\s+", " ", re.sub(r"\\([\\`*_{}\[\]()#+.!<>|~-])", r"\1", text)).strip()


def attrs(tag: str) -> dict[str, str]:
    return {m[1].lower(): html.unescape(m[2] if m[2] is not None else m[3] if m[3] is not None else m[4]) for m in ATTR.finditer(tag)}


def defines(m: re.Match) -> bool:
    """Whether what REFERENCE found is the label of a link definition ("[label]: target" at the start of a line) and not a use.
    A use can have a colon after it too: "see [the notes][notes]: they say ..."."""
    return m.string.startswith(":", m.end()) and not m.string[m.string.rfind("\n", 0, m.start()) + 1 : m.start()].strip(" \t>")


def front_matter(text: str) -> tuple[dict[str, str], str]:
    """Front matter in YAML (---) or TOML (+++): the plain "key: value" lines of its top level, and the text after it."""
    m = re.match(r"(---|\+\+\+)[ \t]*\n(.*?\n)?\1[ \t]*(?:\n|$)", text, re.S)
    if not m:
        return {}, text
    meta: dict[str, str] = {}
    for line in (m[2] or "").split("\n"):
        if kv := re.match(r"([A-Za-z_][\w-]*)\s*[:=]\s*(.*?)\s*$", line):
            value = kv[2]
            if len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1].replace('\\"', '"') if value[0] == '"' else value[1:-1].replace("''", "'")
            meta[kv[1]] = value
    return meta, text[m.end():]


def quote_block(kind: str, title: str, body: list[str]) -> list[str]:
    """A note or warning as a quote: "> **Warning:** text"."""
    while body and not body[0].strip():
        body = body[1:]
    while body and not body[-1].strip():
        body = body[:-1]
    label = kind.replace("-", " ").replace("_", " ").strip().capitalize()
    if title:
        lines = [f"**{label}: {title}**" if label and label.lower() != title.lower() else f"**{title}**", "", *body]
    elif not label:
        lines = body
    elif body and re.match(r"[^\s#>|\-*+\x02\d]|\d+[^.)\d]", body[0]):
        lines = [f"**{label}:** {body[0]}", *body[1:]]
    else:
        lines = [f"**{label}:**", "", *body]
    return ["> " + l if l.strip() else ">" for l in lines]


class Page:
    """One file on its way to a page. The steps are methods, so a collector can change one in a class of its own."""

    def __init__(self, repo: "Repo", doc: Doc):
        self.repo, self.doc = repo, doc

    # setting code aside ------------------------------------------------------------------------------------------

    def keep(self, what: str, kind: str = INLINE) -> str:
        self.doc.kept.append(what)
        return f"\x02{kind}{len(self.doc.kept) - 1}\x03"

    def set_code_aside(self, text: str) -> str:
        out, lines, i = [], text.split("\n"), 0
        while i < len(lines):
            m = FENCE.match(lines[i])
            if not m or (m[2][0] == TICK and TICK in m[3]):
                out.append(lines[i])
                i += 1
                continue
            j = i + 1
            while j < len(lines):
                c = FENCE.match(lines[j])
                if c and c[2][0] == m[2][0] and len(c[2]) >= len(m[2]) and not c[3].strip() and not re.search(r"[^ \t>]", c[1]):
                    break
                j += 1
            lead = re.sub(r"[^ \t>]", " ", m[1])        # under a list marker the lines of the block start with spaces
            bare = lead.rstrip()
            language, label = self.repo.fence_info(m[3].strip())
            block = [m[2] + language]
            for l in lines[i + 1 : j + 1]:
                block.append(l[len(lead):] if l.startswith(lead) else l[len(bare):].lstrip(" ") if bare and l.startswith(bare) else l.lstrip())
            if j >= len(lines):
                block.append(m[2])
            block[-1] = block[-1].strip()
            if label:
                out += [f"{m[1]}**{label}**", bare]
            out.append((lead if label else m[1]) + self.keep("\n".join(block), BLOCK))
            i = j + 1
        return "\n".join(re.sub(r"(?<![\\`])(`+)(?!`)(.+?)(?<!`)\1(?!`)", lambda m: self.keep(m[0]), l) for l in out)

    def put_back(self, text: str, ids: bool = False) -> str:
        kept = self.doc.kept
        out = []
        for line in text.split("\n"):
            if (m := re.fullmatch(r"(.*?)\x02B(\d+)\x03[ \t]*", line)) and "\x02" not in m[1]:
                lead = m[1]
                rest = lead if re.fullmatch(r"[ \t>]*", lead) else " " * len(lead)
                block = kept[int(m[2])].split("\n")
                # a line of code keeps the spaces at its end (a diff has lines that are one space); an empty line gets no indent
                out += [(lead if n == 0 else rest) + l if l else rest.rstrip() for n, l in enumerate(block)]
            else:
                out.append(line)
        text = "\n".join(out)
        for _ in range(5):
            if not HOLE.search(text):
                break
            text = HOLE.sub(lambda m: (kept[int(m[2])] if ids else "") if m[1] == ID else kept[int(m[2])], text)
        return text

    # what site generators add ------------------------------------------------------------------------------------

    def includes(self, text: str) -> str:
        """mdBook: {{#include file}}, also with lines (file:2:10) or a named part (file:name)."""
        def one(m: re.Match) -> str:
            name, _, part = m[2].partition(":")
            f = (self.repo.checkout.path / posixpath.dirname(self.doc.file) / name).resolve()
            if not f.is_file() or self.repo.checkout.path.resolve() not in f.parents:
                return m[0]
            lines = f.read_text(encoding="utf-8", errors="replace").rstrip("\n").split("\n")
            if part and not re.fullmatch(r"\d*(:\d*)?", part):
                start = next((i for i, l in enumerate(lines) if re.search(rf"ANCHOR:\s*{re.escape(part)}\s*$", l)), None)
                end = next((i for i, l in enumerate(lines) if re.search(rf"ANCHOR_END:\s*{re.escape(part)}\s*$", l)), len(lines))
                lines = lines[start + 1 : end] if start is not None else lines
            elif part:
                a, colon, b = part.partition(":")
                lines = lines[int(a) - 1 if a else 0 : int(b) if b else (None if colon else int(a))]
            return "\n".join(l for l in lines if not re.search(r"ANCHOR(_END)?:", l))
        text = re.sub(r"(?<!\\)\{\{\s*#(include|rustdoc_include|playground)\s+([^}\s]+)[^}]*\}\}", one, text)
        return re.sub(r"(?<!\\)\{\{\s*#title[^}]*\}\}\n?", "", text)

    def comments(self, text: str) -> str:
        """Comments go. One with the copyright or licence lines of the file is remembered: Repo.collect puts those on top of the licence text."""
        for m in re.finditer(r"<!--(.*?)-->", text, re.S):
            if re.search(r"(?i)SPDX-|copyright|licen[sc]ed under", m[1]):
                self.doc.notices.append("\n".join(l.strip() for l in m[1].strip().split("\n")))
        text = re.sub(r"(?m)^[ \t]*<!--(?:(?!-->).)*-->[ \t]*\n", "", text, flags=re.S)
        return re.sub(r"<!--.*?-->", "", text, flags=re.S)

    def shortcodes(self, text: str) -> str:
        """Hugo: {{< name args >}} ... {{< /name >}}."""
        code = r"\{\{[<%]\s*/?\s*(?!(?:rel)?ref\b)[\w-]+(?:\s[^}\n]*?)?\s*/?[>%]\}\}"
        lines: list[str] = []
        for line in text.split("\n"):
            if re.search(code, line) and not re.fullmatch(r"[ \t]*" + code + r"[ \t]*", line):
                lead = re.match(r"[ \t]*", line)[0]
                lines += [lead + p.strip() for p in re.split("(" + code + ")", line) if p.strip()]
            else:
                lines.append(line)
        out: list[str] = []
        open_notes: list[tuple[int, str, str]] = []   # where a callout started, its kind and title
        tabs: list[list[str]] = []                     # names of the tabs of the groups we're in, from items="a,b"
        for line in lines:
            m = re.fullmatch(r"([ \t]*)\{\{[<%]\s*(/?)\s*([\w-]+)\s*(.*?)\s*/?[>%]\}\}[ \t]*", line)
            if not m or m[3] in ("ref", "relref"):
                out.append(re.sub(r"\{\{[<%]\s*(?:rel)?ref\s+\"?([^\"\s>%]+)\"?\s*[>%]\}\}", r"\1", line))
                continue
            lead, closing, name, rest = m[1], m[2], m[3], m[4]
            given = attrs(rest)
            first = given.get("name") or given.get("title") or given.get("summary") or next(iter(re.findall(r'^"([^"]*)"', rest)), "")
            if name in self.repo.shortcodes:
                out += ["", *(lead + l for l in self.repo.shortcodes[name](self.doc, given).split("\n")), ""] if not closing else []
            elif name in ("callout", "hint", "alert", "notice", "admonition"):
                if not closing:
                    open_notes.append((len(out), given.get("type") or next(iter(re.findall(r"^\"?(\w+)\"?$", rest)), "") or "note", given.get("title", "")))
                elif open_notes:
                    start, kind, title = open_notes.pop()
                    out[start:] = ["", *(lead + l for l in quote_block(kind, title, out[start:])), ""]
            elif name == "tabs":
                if closing:
                    tabs and tabs.pop()
                else:
                    tabs.append([t.strip() for t in given.get("items", "").split(",") if t.strip()])
            elif name in ("tab", "details", "expand", "collapse"):
                if not closing:
                    title = first or (tabs[-1].pop(0) if tabs and tabs[-1] else "")
                    out += ["", f"{lead}**{title.replace('*', chr(92) + '*')}**", ""] if title else [""]
                else:
                    out.append("")
            elif name == "card" and not closing and given.get("link"):
                out.append(f"{lead}- [{given.get('title') or given['link']}]({given['link']})")
            elif name in ("steps", "cards", "card", "filetree", "container", "div", "columns", "column"):
                out.append("")
            else:
                self.repo.note(f"{self.doc.file}: shortcode {name!r} taken away")
                out.append("")
        return "\n".join(out)

    def containers(self, text: str) -> str:
        """VitePress and other markdown-it sites: "::: tip Title" ... ":::"."""
        out: list[str] = []
        stack: list[tuple[int, str, str, str]] = []
        for line in text.split("\n"):
            if m := re.fullmatch(r"([ \t]*):{3,}[ \t]*([\w-]+)[ \t]*(.*?)[ \t]*", line):
                stack.append((len(out), m[1], m[2].lower(), re.sub(r"^\[(.*)\]$", r"\1", re.sub(r"\{[^}]*\}\s*$", "", m[3]).strip())))
            elif re.fullmatch(r"[ \t]*:{3,}[ \t]*", line) and stack:
                start, lead, kind, title = stack.pop()
                body = [l[len(lead):] if l.startswith(lead) else l.lstrip() for l in out[start:]]
                if kind in ("code-group", "raw", "v-pre", "tabs", "steps"):
                    new = body
                elif kind in ("details", "tab", "collapse"):
                    new = ([f"**{title}**", ""] if title else []) + body
                else:
                    new = quote_block(kind, title, body)
                out[start:] = ["", *(lead + l for l in new), ""]
            else:
                out.append(line)
        return "\n".join(out)

    def admonitions(self, text: str) -> str:
        """MkDocs: '!!! note "Title"' and '=== "Tab"' with the text indented under it."""
        lines, out, i = text.split("\n"), [], 0
        while i < len(lines):
            m = re.fullmatch(r"([ \t]*)(!!!|\?\?\?\+?|===\+?)[ \t]+(?:([\w-]+)[ \t]*)?(?:\"(.*)\")?[ \t]*(?:inline(?: end)?)?[ \t]*", lines[i])
            if not m or (m[2].startswith("===") and m[4] is None) or (not m[2].startswith("===") and not m[3]):
                out.append(lines[i])
                i += 1
                continue
            lead, j, body = m[1], i + 1, []
            while j < len(lines) and (not lines[j].strip() or re.match(re.escape(lead) + r"(?:    |\t)", lines[j])):
                body.append(re.sub("^" + re.escape(lead) + r"(?:    |\t)", "", lines[j]) if lines[j].strip() else "")
                j += 1
            while body and not body[-1].strip():
                body.pop()
                j -= 1
            body = self.admonitions("\n".join(body)).split("\n")
            new = [f"**{m[4]}**", "", *body] if m[2].startswith("===") else quote_block(m[3], m[4] or "", body)
            out += ["", *(lead + l for l in new), ""]
            i = j
        return "\n".join(out)

    def alerts(self, text: str) -> str:
        """GitHub: "> [!NOTE]" on the first line of a quote."""
        lines: list[str | None] = list(text.split("\n"))
        for i, line in enumerate(lines):
            if line is not None and (m := re.fullmatch(r"([ \t]*(?:>[ \t]*)+)\[!(\w+)\][ \t]*(.*?)[ \t]*", line)):
                label = f"**{m[2].capitalize()}:**"
                nxt = re.fullmatch(re.escape(m[1].rstrip()) + r"[ \t]*(.*)", lines[i + 1]) if i + 1 < len(lines) else None
                said = re.sub(r"(?i)^(?:\\|<br\s*/?>)$", "", m[3])        # only a line break after the label
                if said:
                    lines[i] = f"{m[1]}{label} {said}"
                elif nxt and nxt[1] and re.match(r"[^\s#>|\-*+\x02]", nxt[1]):
                    lines[i], lines[i + 1] = f"{m[1]}{label} {nxt[1]}", None
                else:
                    lines[i] = f"{m[1]}{label}"
        return "\n".join(l for l in lines if l is not None)

    # HTML ------------------------------------------------------------------------------------------------------------

    def code_span(self, inner: str, table: bool = False) -> str:
        inner = html.unescape(re.sub(r"</?[a-zA-Z][^>]*>", "", self.put_back(inner)))
        inner = re.sub(r"\\([\\`*_{}\[\]()#+.!<>|\"'~%-])", r"\1", inner)
        inner = re.sub(r"\s+", " ", inner).strip()
        if (m := re.fullmatch(r"(`+)(.*?)\1", inner)) and TICK not in m[2]:
            inner = m[2].strip()
        if not inner:
            return ""
        ticks = TICK * (max((len(t) for t in re.findall(r"`+", inner)), default=0) + 1)
        pad = " " if inner[0] == TICK or inner[-1] == TICK else ""
        return self.keep(f"{ticks}{pad}{inner.replace('|', chr(92) + '|') if table else inner}{pad}{ticks}")

    def inline(self, text: str) -> str:
        """The tags that sit inside a line."""
        def wrap(mark: str):
            def one(m: re.Match) -> str:
                inner = m[3]
                if not inner.strip():
                    return inner
                if mark == "**" and re.fullmatch(r"\s*\*\*.*\*\*\s*", inner, re.S):
                    return inner
                left, right = inner[: len(inner) - len(inner.lstrip())], inner[len(inner.rstrip()):]
                return f"{left}{mark}{inner.strip()}{mark}{right}"
            return one

        def link(m: re.Match) -> str:
            given, inner = attrs(m[1]), re.sub(r"\s+", " ", m[2]).strip()
            name = given.get("name") or given.get("id")
            mark = self.keep(name, ID) if name else ""
            if "href" not in given or not inner:
                return mark + inner
            return f"{mark}[{inner}]({given['href'].strip().replace(' ', '%20')})"
        for _ in range(8):
            before = text
            # keys side by side: a modifier is held with the key after it; other keys stay apart, since they can be one of several
            text = re.sub(r"(?i)(<kbd\b[^>]*>\s*(?:" + MODIFIERS + r")\s*</kbd\s*>)(?=<kbd\b)", r"\1+", text)
            text = re.sub(r"(?i)</kbd\s*>(?=<kbd\b)", "</kbd> ", text)
            text = re.sub(r"<(code|kbd|tt|samp|var)\b([^>]*)>((?:(?!<\1\b).)*?)</\1\s*>", lambda m: self.code_span(m[3]), text, flags=re.S | re.I)
            text = re.sub(r"<(b|strong)\b([^>]*)>((?:(?!<\1\b).)*?)</\1\s*>", wrap("**"), text, flags=re.S | re.I)
            text = re.sub(r"<(i|em)\b([^>]*)>((?:(?!<\1\b).)*?)</\1\s*>", wrap("*"), text, flags=re.S | re.I)
            text = re.sub(r"<(s|del|strike)\b([^>]*)>((?:(?!<\1\b).)*?)</\1\s*>", wrap("~~"), text, flags=re.S | re.I)
            text = re.sub(r"<a\b([^>]*)>((?:(?!<a\b).)*?)</a\s*>", link, text, flags=re.S | re.I)
            text = re.sub(r"<a\b([^>]*)/>", lambda m: link(re.match(r"(.*)()", m[1], re.S)), text, flags=re.I)
            if text == before:
                break
        return text

    def flat(self, inner: str) -> str:
        """What is inside an HTML block, as one paragraph: line ends mean nothing there, <br> does."""
        inner = re.sub(r"</?(?:font|span|small|u|ins|mark|abbr|cite|sub|sup|big|nobr)\b[^>]*>", "", inner, flags=re.I)        # inside a word
        inner = re.sub(r"</?(?:" + WRAPPERS + r"|h[1-6])\b[^>]*>", " ", inner, flags=re.I)
        parts = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"<br\s*/?>", self.inline(inner), flags=re.I)]
        return "\\\n".join(p for p in parts if p)

    def table_cell(self, cell: str) -> str:
        """What a cell of an HTML table holds, as the one line that a pipe table has for it."""
        cell = re.sub(r"\x02B(\d+)\x03", lambda b: "<br>".join(self.code_span(l, True) for l in self.doc.kept[int(b[1])].split("\n")[1:-1] if l.strip()), cell)
        cell = re.sub(r"\x02I(\d+)\x03", lambda c: self.code_span(self.doc.kept[int(c[1])], True), cell)
        cell = re.sub(r"<pre\b[^>]*>(.*?)</pre\s*>", lambda p: "<br>".join(self.code_span(l, True) for l in p[1].strip("\n").split("\n") if l.strip()), cell, flags=re.S | re.I)
        cell = re.sub(r"<(code|kbd|tt|samp|var)\b([^>]*)>((?:(?!<\1\b).)*?)</\1\s*>", lambda c: self.code_span(c[3], True), cell, flags=re.S | re.I)
        cell = re.sub(r"<li\b[^>]*>", "<br>- ", cell, flags=re.I)
        cell = re.sub(r"</(?:p|div|li|ul|ol|h[1-6])\s*>|<(?:p|div|ul|ol|h[1-6])\b[^>]*>|\n[ \t]*\n", "<br>", cell, flags=re.I)
        parts = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"<br\s*/?>", self.inline(self.images_html(cell)), flags=re.I)]
        return "<br>".join(p for p in parts if p).replace("|", "\\|")

    def html_table(self, m: re.Match) -> str:
        """A table written in HTML, as a pipe table. A pipe table has no cells that span rows or columns: such a cell is written
        in every place it covers, and a header of several rows becomes one row, "Group: Column"."""
        def span(given: str, name: str) -> int:
            v = attrs(given).get(name, "")
            return min(int(v), 99) if v.isdigit() and int(v) else 1
        thead = re.search(r"(?i)</thead\s*>", m[1])
        grid: list[list[str]] = []
        hold: dict[int, tuple[int, str]] = {}       # column -> how many more rows a cell from above covers, and what it says
        heads = 0
        for r in re.finditer(r"<tr\b[^>]*>(.*?)(?=<tr\b|</tr\s*>|</table|\Z)", m[1], re.S | re.I):
            cells = re.findall(r"<(t[hd])\b([^>]*)>(.*?)(?=<t[hd]\b|</t[hd]\s*>|\Z)", r[1], re.S | re.I)
            if not cells:
                continue
            if heads == len(grid) and ((thead and r.start() < thead.start()) or (not grid and all(c[0].lower() == "th" for c in cells))):
                heads += 1
            row: list[str] = []
            while cells or any(c >= len(row) for c in hold):
                if len(row) in hold:
                    left, said = hold.pop(len(row))
                    if left > 1:
                        hold[len(row)] = (left - 1, said)
                    row.append(said)
                elif cells:
                    _, given, inner = cells.pop(0)
                    said, down = self.table_cell(inner), span(given, "rowspan")
                    for _ in range(span(given, "colspan")):
                        if down > 1:
                            hold[len(row)] = (down - 1, said)
                        row.append(said)
                else:
                    row.append("")
            grid.append(row)
        if not grid:
            return ""
        width = max(map(len, grid))
        grid = [r + [""] * (width - len(r)) for r in grid]
        head = [""] * width
        for row in grid[:heads]:
            # the name of a column under the name of its group; a cell that covers both rows says its text once
            head = [a if b in ("", a) else f"{a}: {b}" if a else b for a, b in zip(head, row)]
        lines = ["| " + " | ".join(r) + " |" for r in [head, *grid[heads:]]]
        lines.insert(1, "|" + " --- |" * width)
        return "\n\n" + "\n".join(lines) + "\n\n"

    def html_list(self, text: str) -> str:
        out, pos, depth = [], 0, []
        for m in re.finditer(r"<(/?)(ul|ol|li)\b[^>]*>", text, re.I):
            chunk, pos, tag = text[pos : m.start()], m.end(), m[2].lower()
            out.append(re.sub(r"\s*\n\s*", " ", chunk).strip() if depth else chunk)
            if tag == "li":
                out.append("" if m[1] else "\n" + "  " * max(len(depth) - 1, 0) + (depth[-1] if depth else "-") + " ")
            elif m[1]:
                depth and depth.pop()
                out.append("" if depth else "\n\n")
            else:
                out.append("" if depth else "\n\n")
                depth.append("1." if tag == "ol" else "-")
        return "".join(out) + text[pos:]

    def images_html(self, text: str) -> str:
        def one(m: re.Match) -> str:
            given = attrs(m[0])
            src = given.get("src") or given.get("data-src") or ""
            return f"![{given.get('alt', '').strip()}]({src.strip().replace(' ', '%20')})" if src else ""
        return re.sub(r"<img\b[^>]*>", one, text, flags=re.I)

    def html(self, text: str) -> str:
        text = re.sub(r"<(style|script|template)\b[^>]*>.*?</\1\s*>\n?", "", text, flags=re.S | re.I)

        def media(m: re.Match) -> str:
            src = attrs(m[2]).get("src") or next((attrs(s).get("src") for s in re.findall(r"<source\b[^>]*>", m[3], re.I) if attrs(s).get("src")), "")
            return f"\n\n[{posixpath.basename(urlsplit(src).path) or src}]({src})\n\n" if src else ""
        text = re.sub(r"<(video|audio|iframe)\b([^>]*)>(.*?)</\1\s*>", media, text, flags=re.S | re.I)

        def pre(m: re.Match) -> str:
            if re.search(r"<img\b", m[1], re.I) and not re.sub(r"<[^>]+>|\s", "", m[1]):
                return m[1]
            code = html.unescape(re.sub(r"<[^>]+>", "", self.put_back(m[1]))).strip("\n")
            lead = re.match(r"[ \t]*", text[text.rfind("\n", 0, m.start()) + 1 : m.start()])[0]
            fence = TICK * 3
            return "\n\n" + lead + self.keep(f"{fence}\n{code}\n{fence}", BLOCK) + "\n\n"
        text = re.sub(r"<table\b[^>]*>(.*?)</table\s*>", self.html_table, text, flags=re.S | re.I)
        text = re.sub(r"<pre\b[^>]*>(.*?)</pre\s*>", pre, text, flags=re.S | re.I)
        text = self.images_html(text)
        text = self.html_list(text)

        def summary(m: re.Match) -> str:
            given, inner = attrs(m[1]), self.flat(m[2]).replace("\\\n", " ")
            inner = re.sub(r"^\*\*(.*)\*\*$", r"\1", inner) if inner.count("**") == 2 else inner
            mark = self.keep(given["id"], ID) if given.get("id") else ""
            return f"\n\n{mark}**{inner}**\n\n" if inner else "\n\n"
        text = re.sub(r"[ \t]*<summary\b([^>]*)>(.*?)</summary\s*>", summary, text, flags=re.S | re.I)
        text = re.sub(r"[ \t]*</?details\b[^>]*>[ \t]*", "\n\n", text, flags=re.I)

        def block(m: re.Match) -> str:
            tag, given, inner = m[1].lower(), attrs(m[2]), m[3]
            if re.search(r"\n[ \t]*\n", inner.strip("\n")) or "\x02B" in inner:
                return f"\n\n{inner}\n\n"       # Markdown inside: only the wrapper goes
            flat = self.flat(inner)
            if tag[0] == "h" and tag[1:].isdigit() and "\n" not in flat and flat:
                mark = self.keep(given["id"], ID) if given.get("id") else ""
                return f"\n\n{'#' * int(tag[1])} {flat}{mark}\n\n"
            return f"\n\n{'> ' if tag == 'blockquote' else ''}{flat}\n\n"
        for _ in range(6):
            before = text
            text = re.sub(r"<(p|div|center|figure|figcaption|picture|h[1-6]|section|header|footer|blockquote)\b([^>]*)>((?:(?!<\1\b).)*?)</\1\s*>", block, text, flags=re.S | re.I)
            if text == before:
                break
        text = self.inline(text)

        table = self.table_lines(text)
        lines = text.split("\n")
        for i, line in enumerate(lines):
            if "<" not in line:
                continue
            if i in table:
                line = re.sub(r"\s*<br\s*/?>\s*", "<br>", line, flags=re.I)
            elif HEADING.match(line):
                line = re.sub(r"\s*<br\s*/?>\s*", " ", line, flags=re.I)
            else:
                lead = re.match(r"[ \t]*(?:>[ \t]?)*[ \t]*", line)[0]
                more = i + 1 < len(lines) and lines[i + 1].strip()
                if lead or re.match(r"(?:[-*+]|\d+[.)])[ \t]", line):
                    line = re.sub(r"[ \t]*<br\s*/?>[ \t]*$", "\\\\" if more else "", line, flags=re.I)
                    line = re.sub(r"[ \t]*<br\s*/?>[ \t]*", lambda m: "\\\n" + lead, line, flags=re.I)
                else:
                    # in a paragraph that isn't in a list or a quote, a line break becomes a new paragraph: no sign is left at the end of a line
                    line = re.sub(r"[ \t]*<br\s*/?>[ \t]*$", "\n" if more else "", line, flags=re.I)
                    line = re.sub(r"[ \t]*<br\s*/?>[ \t]*", "\n\n", line, flags=re.I)
            line = re.sub(r"^[ \t]*<hr\b[^>]*>[ \t]*$", "---", line, flags=re.I)
            lines[i] = re.sub(r"</?(?:" + WRAPPERS + r"|source|wbr|hr|summary|details|a|tr|td|th|table|li|ul|ol)\b[^>]*>", "", line, flags=re.I)
        return "\n".join(lines)

    def table_lines(self, text: str) -> set[int]:
        """The numbers of the lines that are rows of a pipe table."""
        lines, found = text.split("\n"), set()
        for i, line in enumerate(lines):
            if i and "-" in line and "|" in lines[i - 1] and TABLE_RULE.match(line) and ("|" in line or "|" not in lines[i - 1].strip().strip("|")):
                found |= {i - 1, i}
                j = i + 1
                while j < len(lines) and lines[j].strip() and "|" in lines[j]:
                    found.add(j)
                    j += 1
        return found

    # pictures ----------------------------------------------------------------------------------------------------

    def pictures(self, text: str) -> str:
        defs = {m[2].lower(): m[3].strip("<>") for m in DEFINITION.finditer(text)}
        text = re.sub(r"!\[((?:[^\[\]\\]|\\.)*)\]\[([^\]\n]*)\]", lambda m: f"![{m[1]}]({defs[(m[2] or m[1]).lower()]})" if (m[2] or m[1]).lower() in defs else m[0], text)
        text = re.sub(r"(?<!\\)\[(\s*" + IMAGE.pattern + r"\s*)\]\[([^\]\n]+)\]", lambda m: f"[{m[1]}]({defs[m[5].lower()]})" if m[5].lower() in defs else m[0], text)

        table: set[int] = set()

        def cell(m: re.Match) -> bool:
            return text.count("\n", 0, m.start()) in table

        def name(src: str) -> str:
            return unquote(posixpath.basename(urlsplit(src).path)) or "picture"

        def linked(m: re.Match) -> str:
            alt, src, href = plain(m[1]), m[2].strip("<>"), m[4].strip("<>")
            if (BADGE.search(src) or BADGE.search(href)) and not re.match(r"https?://repology\.org/project/", href):
                return GONE             # a badge. The one of Repology stays as a link: it leads to the list of packages that the text speaks of
            if DULL.match(alt):
                return f"[{name(src)}]({href})" if cell(m) else GONE
            return f"[{alt}]({href})"
        table = self.table_lines(text)
        text = re.sub(r"(?<!\\)\[\s*" + IMAGE.pattern + r"\s*\]" + TARGET, linked, text)

        def alone(m: re.Match) -> str:
            alt, src = plain(m[1]), m[2].strip("<>")
            file = posixpath.basename(src.split("?")[0]).lower()
            if not src or BADGE.search(src):
                return GONE
            if DULL.match(alt) or alt.lower() in (file, posixpath.splitext(file)[0]):
                # nothing says what it shows. In a table the picture is what the cell holds, so there it stays, as a link under the name of its file
                return f"[{name(src)}]({self.repo.absolute(self.doc, src)})" if cell(m) else GONE
            return f"[{alt}]({self.repo.absolute(self.doc, src)})"
        # a picture that is the text of a heading (a logo with the name in its alt text) leaves that text
        text = re.sub(r"(?m)^#{1,6}[ \t].*$", lambda h: IMAGE.sub(lambda m: GONE if BADGE.search(m[2]) or DULL.match(plain(m[1])) else plain(m[1]), h[0]) if "![" in h[0] else h[0], text)
        table = self.table_lines(text)
        text = IMAGE.sub(alone, text)
        if GONE not in text:
            return text
        table = self.table_lines(text)
        lines = []
        for i, line in enumerate(text.split("\n")):
            if GONE in line and i not in table:
                if not re.sub(r"[ \t>]|^[ \t]*(?:[-*+]|\d+[.)])[ \t]|\\$|\|", "", line.replace(GONE, "")):
                    continue                    # nothing else was on this line
                line = re.sub(r"^([ \t>]*(?:(?:[-*+]|\d+[.)])[ \t]+)?)((?:\x02X\x03[ \t]*)+)", r"\1", line)
                line = re.sub(r"[ \t]*\x02X\x03", "", line)
            lines.append(line.replace(GONE, ""))
        return "\n".join(lines)

    # headings ----------------------------------------------------------------------------------------------------

    def setext(self, text: str) -> str:
        """"Title" over "=====" or "-----" becomes "# Title": everything after this only knows headings that start with #."""
        lines: list[str | None] = list(text.split("\n"))
        for i in range(1, len(lines)):
            above = lines[i - 1]
            if above and above.strip() and (m := re.fullmatch(r"(={2,}|-{3,})[ \t]*", lines[i])) and (i < 2 or not (lines[i - 2] or "").strip()):
                if not re.match(r"[ \t]*(?:[#>|\-*+]|\d+[.)]|\x02B)|    |\t", above):
                    lines[i - 1], lines[i] = ("# " if m[1][0] == "=" else "## ") + above.strip(), None
        return "\n".join(l for l in lines if l is not None)

    def heading_ids(self, text: str) -> str:
        """"## Title {#name}" loses its {#name}; the name is remembered for the links that use it."""
        def one(m: re.Match) -> str:
            ids = re.findall(r"#([^\s#}]+)", m[3])
            return m[1] + m[2].rstrip() + (self.keep(ids[0], ID) if ids else "")
        text = re.sub(r"(?m)^(#{1,6}[ \t]+)(.*?)[ \t]*\{:?[ \t]*((?:[#.][^\s}]+[ \t]*|[\w-]+=\S+[ \t]*)+)\}[ \t]*$", one, text)
        # a heading with a link written as [text][label] gets it as [text](target): only then is its anchor what GitHub makes of it
        defs = {self.label(m[2]): m[3] for m in DEFINITION.finditer(text)}
        if defs:
            def use(m: re.Match) -> str:
                label = self.label(m[2] or m[1])
                return f"[{m[1]}]({defs[label]})" if label in defs else m[0]
            text = re.sub(r"(?m)^#{1,6}[ \t]+.*\[.*$", lambda h: REFERENCE.sub(use, h[0]), text)
        # an anchor on a line of its own, just before a heading, names that heading
        return re.sub(r"(?m)^[ \t]*((?:\x02H\d+\x03[ \t]*)+)\n+(#{1,6}[ \t]+.*)$", r"\2\1", text)

    def doubled(self, text: str) -> str:
        """The title of a collapsed section right above a heading that says the same goes. What only the title said, in brackets
        ("Via home-manager (Recommended)"), moves to the heading, which keeps its old anchor."""
        said = lambda s: re.sub(r"[^a-z0-9]+", " ", re.sub("['" + chr(0x2019) + r"]s\b", "", plain(self.put_back(s)).lower())).strip()

        def one(m: re.Match) -> str:
            marks, bold, hashes, head, ids = m[1], m[2], m[3], m[4], m[5]
            a, b = said(bold), said(head)
            if not b:
                return m[0]
            if a == b:
                return f"{hashes}{head}{ids}{marks}"
            extra = re.search(r"[ \t]*(\([^()]+\))[ \t]*$", bold)
            if not extra or said(bold[: extra.start()]) != b:
                return m[0]
            return f"{hashes}{head} {extra[1]}{self.keep(slug(plain(self.put_back(head))), ID)}{ids}{marks}"
        return re.sub(r"(?m)^((?:\x02H\d+\x03)*)\*\*((?:(?!\*\*).)+)\*\*[ \t]*\n(?:[ \t]*\n)*(#{1,6}[ \t]+)(.*?)((?:\x02H\d+\x03)*)[ \t]*$", one, text)

    def contents(self, text: str) -> str:
        """A table of contents that only repeats the headings of its own page goes, as do the marks that ask a site for one."""
        text = re.sub(r"(?mi)^[ \t]*(?:\[\[_?toc_?\]\]|\[toc\]|\$\{toc\})[ \t]*\n?", "", text)
        lines = text.split("\n")
        i = 0
        while i < len(lines):
            m = HEADING.match(lines[i])
            if m and re.fullmatch(r"(?i)(?:table of contents?|contents?|toc|outline|on this page)\W*", plain(HOLE.sub("", m[2]))):
                j, items = i + 1, 0
                while j < len(lines) and not HEADING.match(lines[j]):
                    if lines[j].strip():
                        if not re.fullmatch(r"[ \t]*(?:(?:[-*+]|\d+[.)])[ \t]+)?\[(?:[^\[\]]|\[[^\[\]]*\])*\]\(#[^)]*\)[ \t]*", lines[j]):
                            items = -1
                            break
                        items += 1
                    j += 1
                if items > 0:
                    del lines[i:j]
                    continue
            i += 1
        return "\n".join(lines)

    def title(self, text: str) -> str:
        """One title, as the first line. Sections that upstream wrote at the level of the title move one level down, with all below them."""
        doc = self.doc
        lines = text.strip("\n").split("\n")
        heads = [(i, len(m[1]), m[2]) for i, l in enumerate(lines) if (m := HEADING.match(l))]
        start = next((i for i, l in enumerate(lines) if l.strip()), 0)
        said = lambda h: plain(self.put_back(h[2]))
        wanted = doc.title or plain(doc.meta.get("title", ""))
        own = None
        if wanted:
            if heads and heads[0][0] == start and said(heads[0]).lower() == wanted.lower():
                own = heads[0]
        elif heads and heads[0][1] == 1 and sum(1 for l in lines[: heads[0][0]] if l.strip()) <= 12:
            own = heads[0]
        elif heads and heads[0][0] == start and sum(1 for h in heads if h[1] <= heads[0][1]) == 1:
            own = heads[0]              # the page starts with its only heading of the highest level: that is its title
        first = f"# {wanted or self.repo.name_of(doc)}"
        if own:
            first = "# " + own[2]
            wanted = wanted or said(own)
            up = own[1] - 1
            del lines[own[0]]
            heads = [(i - (i > own[0]), level, t) for i, level, t in heads if i != own[0]]
            if up and all(level > up for _, level, _ in heads):
                for i, _, _ in heads:
                    lines[i] = lines[i][up:]
                heads = [(i, level - up, t) for i, level, t in heads]
        doc.title = wanted or self.repo.name_of(doc)
        top = [h for h in heads if h[1] == 1]
        if len(top) == 1 and len([h for h in heads if h[1] == 2 and h[0] < top[0][0]]) >= 2:
            lines[top[0][0]] = "#" + lines[top[0][0]]          # one stray among smaller sections: only that one moves
        elif top:
            levels = sorted({h[1] for h in heads})
            new = {l: l + 1 for l in levels} if levels[-1] < 6 else {l: n + 2 for n, l in enumerate(levels)}
            for i, level, _ in heads:
                lines[i] = "#" * min(new[level], 6) + lines[i][level:]
        elif heads and min(h[1] for h in heads) > 2:
            up = min(h[1] for h in heads) - 2           # sections that upstream starts deeper than the level under the title
            for i, _, _ in heads:
                lines[i] = lines[i][up:]
        return first + "\n\n" + "\n".join(lines).strip("\n")

    # tables and tidying up -------------------------------------------------------------------------------------------

    def tables(self, text: str) -> str:
        """A wide table loses the spaces that only lined up its columns."""
        rows = sorted(self.table_lines(text))
        lines = text.split("\n")
        groups: list[list[int]] = []
        for i in rows:
            if groups and groups[-1][-1] == i - 1:
                groups[-1].append(i)
            else:
                groups.append([i])
        for group in groups:
            if max(len(lines[i]) for i in group) <= 160:
                continue
            for i in group:
                lead = re.match(r"[ \t]*(?:>[ \t]?)*", lines[i])[0]
                cells = [c.strip() for c in re.split(r"(?<!\\)\|", lines[i][len(lead):].strip())]
                if TABLE_RULE.match(lines[i]):
                    cells = [re.sub(r"-+", "---", c) for c in cells]
                if len(cells) > 2 and not cells[0] and not cells[-1]:
                    lines[i] = lead + "|" + "|".join(f" {c} " if c else " " for c in cells[1:-1]) + "|"
                else:
                    lines[i] = lead + " | ".join(cells).strip()
        return "\n".join(lines)

    def tidy(self, text: str) -> str:
        text = re.sub(r"(?m)^[ \t]*(?:&nbsp;[ \t]*)+$", "", text)      # a line of nothing but fixed spaces only makes room (pandoc puts one between two lists)
        rows = self.table_lines(text)
        lines = text.split("\n")
        for i, line in enumerate(lines):
            if i not in rows and re.search(r"\S {2,}$", line) and i + 1 < len(lines) and lines[i + 1].strip() and not HEADING.match(line):
                lines[i] = line.rstrip() + "\\"     # a line break written as two spaces, which wouldn't survive
            else:
                lines[i] = line.rstrip()
        text = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).replace("&nbsp;", " ")
        text = re.sub(r"(?<=\w)\\'(?=\w)", "'", text)       # an apostrophe needs no backslash
        # a named character such as &check; is written as the character, unless it is one that Markdown would read as markup
        text = re.sub(r"&(?:[a-zA-Z][a-zA-Z0-9]{1,30}|#\d{1,7}|#[xX][0-9a-fA-F]{1,6});", lambda m: m[0] if len(c := html.unescape(m[0])) != 1 or c in "|<>&`*_[]\\~#" or not c.isprintable() else c, text)
        text = re.sub(r"(\|[ \t]?)[ \t]*((?:\x02H\d+\x03)+)[ \t]*", r"\1\2", text)       # where an anchor stood at the start of a table cell
        text = re.sub(r"(?m)^([ \t]*(?:>[ \t]?)+)\n(?:\1\n)+", r"\1\n", text)
        text = re.sub(r"(?m)(?<=\S)[ \t]*\\\n(?=[ \t>]*(?:\n|$))", "\n", text)       # a line break with nothing after it
        text = re.sub(r"\A(# [^\n]*\n\n)(?:(?:-{3,}|\*{3,}|_{3,})[ \t]*\n+)+", r"\1", text.strip("\n") + "\n")     # a rule under a logo that went
        return text.strip("\n") + "\n"

    def unused_definitions(self, text: str) -> str:
        """Link definitions that nothing uses any more, such as those of pictures that went."""
        used = {self.label(part) for m in REFERENCE.finditer(text) if not defines(m) for part in (m[1], m[2]) if part}

        def one(m: re.Match) -> str:
            return m[0] if self.label(m[2]) in used or re.search(r"\[" + re.escape(m[2]) + r"\](?!:)", text, re.I) else "\x02DROP\x03"
        return re.sub(r"\x02DROP\x03\n?", "", DEFINITION.sub(one, text))

    def label(self, name: str) -> str:
        """The name of a link definition as Markdown compares it. Code in it is set aside under a number of its own, so it is put back first."""
        return re.sub(r"\s+", " ", self.put_back(name)).strip().lower()

    # the whole way -----------------------------------------------------------------------------------------------

    def convert(self, raw: str) -> None:
        repo, doc = self.repo, self.doc
        text = re.sub(r"[\x02\x03]", "", raw.replace("\r\n", "\n").replace("\r", "\n")).lstrip(chr(0xFEFF))
        if posixpath.splitext(doc.file)[1].lower() not in (".md", ".markdown", ".mdx", ""):       # a README without an ending is Markdown as well
            text = repo.foreign(doc, text)
        text = repo.before(self, text) if repo.before else text
        doc.meta, text = front_matter(text)
        if repo.flavour == "mdbook":
            text = self.includes(text)
        text = self.set_code_aside(text)
        text = self.comments(text)
        if repo.wiki:
            text = re.sub(r"(?<!\\)\[\[([^\[\]|\n]+)(?:\|([^\[\]\n]+))?\]\]", lambda m: f"[{m[1].strip()}]({(m[2] or m[1]).strip().replace(' ', '-')})", text)
        if repo.flavour == "hugo":
            text = self.shortcodes(text)
        if repo.flavour in ("vitepress", "mkdocs"):
            text = self.containers(text)
        if repo.flavour == "mkdocs":
            text = self.admonitions(text)
        if repo.flavour == "vitepress":
            text = re.sub(r"[ \t]*<Badge\b([^>]*)/>", lambda m: f" ({attrs(m[1]).get('text', '')})" if attrs(m[1]).get("text") else "", text)
        text = self.alerts(text)
        text = self.html(text)
        text = self.pictures(text)
        text = self.setext(text)
        text = self.heading_ids(text)
        text = self.doubled(text)
        text = self.contents(text)
        text = self.title(text)
        text = repo.after(self, text) if repo.after else text
        text = self.unused_definitions(text)
        text = self.tables(text)
        doc.text = self.tidy(text)
        for tag in sorted(set(re.findall(r"</?(div|span|table|tr|td|th|font|center|script|style|iframe|img|a|p|details|summary|ul|ol|li|h[1-6]|pre|code|kbd|b|i|em|strong|sub|sup|video|picture|figure)\b[^>\n]*>", doc.text, re.I))):
            repo.note(f"{doc.file}: <{tag}> is left")

    def anchors(self) -> None:
        """Which anchor of upstream is which heading of the page."""
        doc, upstream = self.doc, SLUGS[self.repo.flavour]
        ours, theirs = Counter(), Counter()
        for line in doc.text.split("\n"):
            names = [doc.kept[int(n)] for n in re.findall(r"\x02H(\d+)\x03", line)]
            if not (m := HEADING.match(line)):
                doc.lost |= set(names)          # an anchor that isn't on a heading: Markdown can't link to it
                continue
            text = self.put_back(m[2])
            a, b = slug(text), upstream(plain(text))
            final = a if not ours[a] else f"{a}-{ours[a]}"
            ours[a] += 1
            their = b if not theirs[b] else f"{b}-{theirs[b]}"
            theirs[b] += 1
            for name in [*names, their, final]:
                doc.anchors.setdefault(name, final)
                doc.anchors.setdefault(name.lower(), final)
            for name in names:
                doc.ids[name] = final
                self.repo.named.setdefault(plain(text), name)
        doc.lost -= set(doc.anchors)
        doc.long = len(self.put_back(doc.text)) > MAX_PAGE - 2000

    def links(self) -> str:
        repo, doc = self.repo, self.doc
        first = slug(self.put_back(doc.text.split("\n")[0][2:]))

        def target(link: str) -> str | None:
            """The new target, or None when the link can't point anywhere any more."""
            link = link.strip("<>").strip()
            if link.startswith("#") or not link:
                frag = unquote(link[1:]).removeprefix("user-content-")
                if not frag:
                    return link
                if frag not in doc.anchors and frag.lower() not in doc.anchors:
                    # a site that is one book knows the ids of all its files
                    others = [d for d in repo.docs if frag in d.ids]
                    if len(others) == 1:
                        return f"nixlib:{others[0].path}#{others[0].ids[frag]}"
                    if frag not in doc.lost and frag.lower() not in doc.lost:
                        repo.note(f"{doc.file}: no heading for #{frag}, the link to it is taken away")
                    return None
                frag = doc.anchors.get(frag) or doc.anchors[frag.lower()]
                if not doc.long:
                    return f"#{frag}"
                # a page that is cut in parts: common.py finds the part, but only for a heading below the title
                return f"nixlib:{doc.path}#{frag}" if frag != first else doc.url
            if re.match(r"(?i)(?:mailto|tel|irc|ircs|matrix|xmpp|magnet|data|javascript|nixlib):", link):
                return link
            path, _, frag = link.partition("#")
            other = repo.find(doc, path)
            if other is None:
                return repo.absolute(doc, link)
            frag = unquote(frag).removeprefix("user-content-")
            if frag and frag not in other.anchors and frag.lower() not in other.anchors:
                if frag not in other.lost and frag.lower() not in other.lost:
                    repo.note(f"{doc.file}: no heading for {other.file}#{frag}, the link goes to the page")
                frag = ""
            frag = other.anchors.get(frag) or other.anchors.get(frag.lower()) or ""
            if other is doc:
                return target("#" + frag) if frag else doc.url
            return f"nixlib:{other.path}" + (f"#{frag}" if frag else "")

        def inline(m: re.Match) -> str:
            new = target(m[2])
            if new is None:
                return m[1]
            return f"[{m[1]}]({'<' + new + '>' if ' ' in new else new}{m[3] or ''})"

        inside: dict[str, str] = {}

        def definition(m: re.Match) -> str:
            new = target(m[3])
            if new and (new.startswith("nixlib:") or doc.long):
                # common.py only knows "](nixlib:...)", and a page that is cut in parts would leave its definitions in the last part
                inside[self.label(m[2])] = "<" + new + ">" if " " in new else new
                return "\x02DROP\x03"
            return f"{m[1]}{new if new is not None else m[3]}{m[4]}"

        def use(m: re.Match) -> str:
            label = self.label(m[2] or m[1])
            return f"[{m[1]}]({inside[label]})" if label in inside and not defines(m) else m[0]

        text = re.sub(r"\x02DROP\x03\n?", "", DEFINITION.sub(definition, LINK.sub(inline, doc.text)))
        if inside:
            text = REFERENCE.sub(use, text)
        return self.put_back(text)


def packaged(package: str) -> str:
    """The version of a package in the pinned Nixpkgs, read from its file in pkgs/by-name, or "" when that doesn't say."""
    f = nixpkgs().path / "pkgs/by-name" / package[:2].lower() / package / "package.nix"
    m = re.search(r'(?m)^\s*version\s*=\s*"(\d[^"${}\s]*)"\s*;', f.read_text(encoding="utf-8")) if f.is_file() else None
    return m[1] if m else ""


def wiki_code(text: str) -> tuple[str, list[str]]:
    """MediaWiki text with its code taken out, and that code as Markdown. pandoc gets a word in place of each piece, and
    Repo.foreign puts the code back, so that pandoc can't change it.

    Code is: a run of lines that start with a space, which MediaWiki shows as they are; and lines between Markdown fences or
    words between backticks, which some authors write in wiki text although MediaWiki doesn't know them. Lines that start
    with a space right under a list item are the rest of that item."""
    kept: list[str] = []

    def keep(code: str) -> str:
        kept.append(html.unescape(re.sub(r"(?i)</?nowiki>", "", code)))
        return f"NIXLIBCODE{len(kept) - 1}X"
    lines, out, i, inside = text.split("\n"), [], 0, ""
    while i < len(lines):
        line = lines[i]
        if inside or (m := re.search(r"(?i)<(pre|syntaxhighlight|source|code)\b", line)):
            # what the author marked as code himself is pandoc's to convert
            inside = inside or m[1].lower()
            if re.search(rf"(?i)</{inside}\s*>", line):
                inside = ""
            out.append(line)
            i += 1
            continue
        if m := re.fullmatch(r"(`{3,})[ \t]*([\w+-]*)[ \t]*", line):
            j = next((k for k in range(i + 1, len(lines)) if lines[k].strip() == m[1]), None)
            if j is not None:
                out += ["", keep("\n".join([m[1] + m[2], *lines[i + 1 : j], m[1]])), ""]
                i = j + 1
                continue
        if line.startswith(" ") and line.strip():
            j = i
            while j < len(lines) and lines[j].startswith(" "):
                j += 1
            run = lines[i:j]
            while not run[-1].strip():
                run.pop()
            if out and re.match(r"[*#:;]", out[-1]) and not out[-1].rstrip().endswith(":") and not any("<nowiki" in l.lower() for l in run):
                out[-1] += " " + " ".join(l.strip() for l in run if l.strip())
            else:
                cut = min(len(l) - len(l.lstrip(" ")) for l in run if l.strip())
                out += ["", keep("\n".join([TICK * 3, *(l[cut:].rstrip() for l in run), TICK * 3])), ""]
            i = j
            continue
        out.append(line)
        i += 1
    return re.sub(r"(?<!`)`([^`\n]+)`(?!`)", lambda m: keep(m[0]), "\n".join(out)), kept


def fetched(name: str, ref: str, url: str) -> Checkout | None:
    """The checkout as an earlier run left it, when NIXLIB_OFFLINE is set and that run fetched the same branch, tag or commit.

    common.git_source asks upstream on every run. That is right for a build, and slow when only the conversion changed."""
    d = WORK / "git" / name
    head = d / ".git" / "FETCH_HEAD"
    if not os.environ.get("NIXLIB_OFFLINE") or not head.is_file():
        return None
    m = re.match(r"[0-9a-f]{40,64}\t[^\t\n]*\t(?:(?:tag|branch) )?'([^'\n]+)' of ", head.read_text(encoding="utf-8"))
    if not m or m[1] != ref:
        return None
    rev, date = run("git", "log", "-1", "--format=%H %cs", cwd=d).split()
    return Checkout(d, url, rev, date)


class Repo:
    """A git repository with documentation in it.

    name: the folder of the checkout. github: "owner/name". branch: the branch that links to files point to.
    ref: what is checked out, when that isn't the branch (a tag or commit).
    release: a tag or branch of upstream for the release this library describes. It is taken when upstream has it, and
    links to files then point to it; otherwise the branch is taken, and self.release stays empty.
    flavour: what the Markdown was written for: github, hugo, vitepress, mdbook or mkdocs.
    root: the folder that is the root of upstream's site, for links that start with "/".
    wiki: the wiki of the repository, not the repository itself.
    """

    def __init__(self, name: str, github: str, *, branch: str, ref: str = "", release: str = "", flavour: str = "github", root: str = "", paths: Iterable[str] = (), wiki: bool = False):
        assert flavour in SLUGS, flavour
        url = f"https://github.com/{github}{'.wiki' if wiki else ''}.git"
        self.release = ""
        got = fetched(name, release, url) if release else None
        if release and not got and not fetched(name, ref or branch, url):
            try:
                got = git_source(name, url, release, paths)
            except RuntimeError:
                print(f"  {github}: upstream has no {release}, so the newest state of {branch} is taken", file=sys.stderr)
        if got:
            self.release = branch = release
        self.checkout: Checkout = got or fetched(name, ref or branch, url) or git_source(name, url, ref or branch, paths)
        self.github, self.branch, self.flavour, self.root, self.wiki = github, branch, flavour, root.strip("/"), wiki
        self.docs: list[Doc] = []
        self.by_file: dict[str, Doc] = {}
        self.by_route: dict[str, Doc] = {}
        self.by_url: dict[str, Doc] = {}
        self.named: dict[str, str] = {}                # heading -> the id upstream gave it, for the URLs of parts
        self.shortcodes: dict[str, Callable[[Doc, dict[str, str]], str]] = {}
        self.changes = ""                              # what a collector changes beyond CHANGES, for the catalog entry of the source
        self.before: Callable[[Page, str], str] | None = None   # a collector's own step on the text of a file, before all others
        self.after: Callable[[Page, str], str] | None = None    # and on the page when it has its title, while code is still set aside
        self.page = Page
        self.notes: list[str] = []

    def note(self, text: str) -> None:
        if text not in self.notes:
            self.notes.append(text)
            print("  " + text, file=sys.stderr)

    # addresses ---------------------------------------------------------------------------------------------------

    def describes(self, version: str = "") -> str:
        """A sentence for the description of a source: which state of upstream its pages are."""
        if not self.release:
            return f"Describes the newest state of upstream, which can be ahead of NixOS {PINS['release']}."
        if version:
            return f"Describes version {version}, the one in NixOS {PINS['release']}."
        return f"Taken from upstream's branch for NixOS {PINS['release']}."

    def blob(self, file: str, at: str = "") -> str:
        """Where GitHub shows a file of the repository: at the commit that was collected, so that the address keeps showing
        the text that was copied. at: a branch or tag instead, to recognise the links that upstream writes itself."""
        if self.wiki:
            return f"https://github.com/{self.github}/wiki/{quote(posixpath.splitext(file)[0])}"
        kind = "tree" if (self.checkout.path / file).is_dir() else "blob"
        return f"https://github.com/{self.github}/{kind}/{at or self.checkout.revision}/{quote(file)}".rstrip("/")

    def files(self, *patterns: str, skip: Iterable[str] = ()) -> list[str]:
        """The files of the checkout that match one of the patterns (** for any folders), sorted."""
        found: set[str] = set()
        for p in patterns:
            found |= {f.relative_to(self.checkout.path).as_posix() for f in self.checkout.path.glob(p) if f.is_file() and ".git" not in f.relative_to(self.checkout.path).parts}
        skip = list(skip)
        return sorted(f for f in found if not any(fnmatch.fnmatch(f, s) for s in skip))

    def add(self, *patterns: str, skip: Iterable[str] = (), path: Callable[[str], str] | None = None, url: Callable[[str], str] | None = None, title: Callable[[str], str] | None = None, route: Callable[[str], str] | None = None) -> list[Doc]:
        """Files that become pages. path, url, title and route are worked out from the path of a file in the repository."""
        new = []
        for f in self.files(*patterns, skip=skip):
            if f in self.by_file:
                continue
            doc = Doc(file=f, path=re.sub(r"\s+", "_", (path or (lambda x: posixpath.splitext(x)[0]))(f)), url=(url or self.blob)(f), title=title(f) if title else "", route=route(f) if route else "")
            self.docs.append(doc)
            self.by_file[f] = doc
            self.by_url.setdefault(self.plain_url(doc.url), doc)
            for at in ("", self.branch, "master", "main", "HEAD"):       # upstream's own links name a branch
                self.by_url.setdefault(self.plain_url(self.blob(f, at)), doc)
            if doc.route:
                self.by_route[doc.route.strip("/").lower()] = doc
            new.append(doc)
        return new

    @staticmethod
    def plain_url(url: str) -> str:
        url = re.sub(r"^http:", "https:", url.split("#")[0].split("?")[0])
        return re.sub(r"(?:/index)?(?:\.html?|\.md)?/?$", "", url).lower()

    def name_of(self, doc: Doc) -> str:
        """A title for a file that has none: its path, without what every file has."""
        name = posixpath.splitext(doc.file)[0]
        name = name[len(self.root) + 1 :] if self.root and name.startswith(self.root + "/") else name
        name = re.sub(r"(?i)(?:^|/)(?:readme|index|_index)$", "", name)
        return name or self.github.split("/")[1]

    def is_file(self, doc: Doc, link: str) -> bool:
        """A link such as "Configuration:-Input.md" looks like one with a scheme, and is a file with a colon in its name."""
        if "://" in link or re.match(r"(?i)(?:mailto|tel|irc|ircs|matrix|xmpp|magnet|data|javascript|nixlib):", link):
            return False
        return (self.checkout.path / posixpath.dirname(doc.file) / unquote(link.split("#")[0].split("?")[0])).is_file()

    def find(self, doc: Doc, link: str) -> Doc | None:
        """The page a link in doc points to, if it points to one."""
        link = link.strip()
        if (SCHEME.match(link) and not self.is_file(doc, link)) or link.startswith("//"):
            return self.by_url.get(self.plain_url("https:" + link if link.startswith("//") else link))
        path = unquote(link.split("?")[0])
        if not path:
            return doc
        if self.flavour == "hugo" and doc.route:
            base = "/" + doc.route.strip("/") + "/"
            return self.by_route.get(posixpath.normpath(urljoin(base, path)).strip("/").lower())
        here = posixpath.dirname(doc.file)
        tries = [posixpath.join(self.root, path.lstrip("/")), path.lstrip("/")] if path.startswith("/") else [posixpath.join(here, path)]
        for t in tries:
            t = posixpath.normpath(t)
            if t.startswith(".."):
                continue
            stem = re.sub(r"\.html?$", "", t)
            for c in (t, t + ".md", stem + ".md", t + "/README.md", t + "/index.md", t + "/_index.md", t + "/readme.md", t + "/Readme.md", stem + "/index.md", t + ".org", t + ".rst", t + "/README.org", t + "/README.wiki", t + "/README"):
                if c in self.by_file:
                    return self.by_file[c]
            if self.wiki and (hit := next((d for f, d in sorted(self.by_file.items()) if posixpath.splitext(f)[0].lower() == t.lower()), None)):
                return hit
        return None

    def absolute(self, doc: Doc, link: str) -> str:
        """A link that leaves the pages, as a full URL: to the file in the repository when there is one, else next to the page upstream."""
        link = link.strip("<>").strip()
        if SCHEME.match(link) and not self.is_file(doc, link):
            return link
        if link.startswith("//"):
            return "https:" + link
        path, sep, frag = link.partition("#")
        path = unquote(path.split("?")[0])
        here = posixpath.dirname(doc.file)
        if path.startswith("/"):
            tries = [posixpath.join(self.root, path.lstrip("/")), posixpath.join(self.root, "public", path.lstrip("/")), posixpath.join(posixpath.dirname(self.root), "static", path.lstrip("/")), path.lstrip("/")]
        else:
            tries = [posixpath.join(here, path)]
        on_github = self.wiki or doc.url.startswith(f"https://github.com/{self.github}/")
        for t in tries if on_github or self.flavour != "hugo" else []:
            t = posixpath.normpath(t)
            if not t.startswith("..") and t != "." and (self.checkout.path / t).exists():
                return self.blob(t) + sep + frag
        if on_github:
            t = posixpath.normpath(posixpath.join(here, path)) if not path.startswith("/") else path.lstrip("/")
            if self.wiki:
                return f"https://github.com/{self.github}/wiki/{quote(t)}" + sep + frag
            return f"https://github.com/{self.github}/blob/{self.checkout.revision}/{quote(t)}" + sep + frag
        if path.lower().endswith(".md") and self.flavour in ("mdbook", "mkdocs", "vitepress"):
            # a page of the site that isn't a file here, because the site's build makes it
            path = path[:-3] if self.flavour == "vitepress" else re.sub(r"(?i)(^|/)readme$", r"\1index", path[:-3]) + ".html"
        return urljoin(doc.url.split("#")[0], quote(path)) + sep + frag

    # reading and writing -----------------------------------------------------------------------------------------

    def fence_info(self, info: str) -> tuple[str, str]:
        """The language of a code block, and the label a site shows over it. Line numbers and highlights go."""
        label = ""
        if m := re.match(r"\{\s*\.?([\w+#-]+)[^}]*\}$", info):
            info = m[1]
        if self.flavour != "github":
            if self.flavour == "vitepress" and (m := re.search(r"\[([^\]]+)\]", info)):
                label = m[1]
            if m := re.search(r"\b(?:title|filename)=\"([^\"]+)\"", info):
                label = m[1]
            info = re.sub(r"\{[^}]*\}|\[[^\]]*\]|:\S+|\b[\w-]+=(?:\"[^\"]*\"|\S+)", "", info)
            info = re.sub(r"\s*,.*", "", info.strip())
        info = info.strip()
        return (info.split()[0] if info else ""), label

    def foreign(self, doc: Doc, text: str) -> str:
        """A file that isn't Markdown, through pandoc."""
        kind = {".org": "org", ".rst": "rst", ".adoc": "asciidoc", ".textile": "textile", ".mediawiki": "mediawiki", ".wiki": "mediawiki"}.get(posixpath.splitext(doc.file)[1].lower())
        assert kind, doc.file
        if kind == "org" and (m := re.search(r"(?mi)^#\+title:[ \t]*(.+)$", text)):
            doc.title = doc.title or m[1].strip()
        if kind == "org":
            text = "#+OPTIONS: H:6\n" + text          # GitHub shows every level of an Org file as a heading; pandoc stops at three unless told
        if kind != "mediawiki":
            return pandoc(text, kind, "gfm-raw_html+pipe_tables")
        text, kept = wiki_code(text)
        text = re.sub(r"(?m)^- (?=\S)", "* ", text)                                 # a list written the Markdown way
        text = re.sub(r"\[\[(https?://[^\s\]|]+)[ |]*([^\]\n]*)\]\]", lambda m: f"[{m[1]} {m[2]}]" if m[2].strip() else m[1], text)     # a web address in two pairs of brackets
        text = re.sub(r"(?mi)^\[\[Category:[^\]\n]*\]\][ \t]*\n?", "", text)         # the categories of a wiki mean nothing outside it
        text = pandoc(text, kind, "gfm-raw_html+pipe_tables")
        text = re.sub(r"\\\[([^\[\]\\\n]*)\\\](?![(\[:])", r"[\1]", text)             # pandoc's backslashes before brackets that are no link
        text = re.sub(r"(?m)^([ \t]*)NIXLIBCODE(\d+)X[ \t]*$", lambda m: "\n".join(m[1] + l if l else "" for l in kept[int(m[2])].split("\n")), text)
        return re.sub(r"NIXLIBCODE(\d+)X", lambda m: kept[int(m[1])], text)

    def collect(self, source: Source, license_files: Iterable[str | Path], **more: object) -> None:
        """Converts all files that were added and writes the pages of the source."""
        pages = []
        for doc in self.docs:
            page = self.page(self, doc)
            page.convert((self.checkout.path / doc.file).read_text(encoding="utf-8", errors="replace"))
            pages.append(page)
        for page in list(pages):
            body = page.put_back(page.doc.text)
            if len(re.sub(r"\s+", "", body)) <= len(re.sub(r"\s+", "", body.split("\n")[0])):
                # a title and nothing under it: no page, and a link to it stays a link to upstream
                pages.remove(page)
                self.docs.remove(page.doc)
                for index in (self.by_file, self.by_route, self.by_url):
                    for key in [k for k, d in index.items() if d is page.doc]:
                        del index[key]
        for page in pages:
            page.anchors()
        upstream = SLUGS[self.flavour]
        if source.changes == Source.__dataclass_fields__["changes"].default:
            source.changes = f"{CHANGES} {self.changes}".strip()
        if all(d.url.startswith("https://github.com/") for d in self.docs):
            part = slug                 # the pages are read on GitHub, which makes its own anchors
        else:
            part = lambda text: self.named.get(text) or upstream(text)
        files: list[str | Path] = list(license_files)
        notices = [f"{d.file}:\n{n}" for d in self.docs for n in d.notices]
        if notices:
            # upstream's own copyright and licence lines stood in comments, which the pages don't have: they go on top of the licence text
            said = WORK / "notices" / f"{source.id}.txt"
            said.parent.mkdir(parents=True, exist_ok=True)
            said.write_text("\n\n".join(notices) + "\n", encoding="utf-8")
            files.insert(0, said)
        with collect(source, checkout=self.checkout, license_files=files, anchor=part, **more) as c:
            for page in pages:
                doc = page.doc
                c.page(doc.path, title=doc.title, body=page.links(), url=doc.url)
