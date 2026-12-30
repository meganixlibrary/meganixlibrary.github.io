"""Markdown as nixos-render-docs reads it, turned into plain GitHub Markdown.

NixOS and Home Manager write their option descriptions and manuals in CommonMark with a few additions: roles such as
{option}`name` and {manpage}`page(5)`, blocks such as "::: {.note}", definition lists, headings and spans with an {#id}, and links
to an id that may have no text of their own. convert() works those out. Pandoc reads the text and writes it again; the
changes in between are made here, on its syntax tree, so that nothing is done to code.
"""
from __future__ import annotations

import dataclasses
import json
import posixpath
import re
import subprocess
import textwrap
from collections.abc import Callable, Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor

READER = "commonmark+fenced_divs+definition_lists+pipe_tables+alerts"
MANUAL_READER = READER + "+attributes+bracketed_spans+footnotes"   # a manual also has {#id} on headings and spans
WRITER = "gfm-raw_html"
MARK = "NIXLIBSPLIT"
ROLES = ("command", "component", "description", "env", "file", "index", "manpage", "option", "system", "type", "var")   # of NixOS and of Home Manager
ROLE = re.compile(r"\{(" + "|".join(ROLES) + r")\}$")
LABELS = {"note": "Note", "tip": "Tip", "important": "Important", "warning": "Warning", "caution": "Caution", "info": "Note", "warn": "Warning"}
REFERENCE = re.compile(r"^ {0,3}\[[^\]\n]+\]:\s", re.M)   # "[label]: url" counts for a whole document, so such a text is converted alone
INLINES = {"Str", "Emph", "Underline", "Strong", "Strikeout", "Superscript", "Subscript", "SmallCaps", "Quoted", "Cite", "Code", "Space",
           "SoftBreak", "LineBreak", "Math", "RawInline", "Link", "Image", "Note", "Span"}
ID = re.compile(r"\s*\{\s*#([\w.-]+)\s*\}\s*$")
WORKERS = 4
SCHEMES = {"http", "https", "ftp", "ftps", "sftp", "mailto", "irc", "ircs", "git", "ssh", "file", "news", "xmpp", "magnet", "matrix", "tel", "gemini"}
OPENS = re.compile(r"^\s*:{3,}\s*\{[^{}]*\}\s*$")   # "::: {.note}"
CLOSES = re.compile(r"^\s*:{3,}\s*$")


@dataclasses.dataclass
class Dialect:
    """What the text refers to. Each function gives a link target, or None for "not known": then the text stays, without a link."""
    option: Callable[[str], str | None] = lambda name: None                         # {option}`name`
    anchor: Callable[[str], tuple[str, str] | None] = lambda ident: None            # (#id) -> (target, text for a link that has none)
    link: Callable[[str], str | None] = lambda url: None                            # any other link -> its new target
    manpages: Mapping[str, str] = dataclasses.field(default_factory=dict)           # "page(5)" -> URL
    reader: str = READER
    headings: int | None = None    # levels to add to every heading; None: a heading becomes a bold line (option descriptions)
    breaks: bool = False           # a line end in a paragraph stays a line end (values written line by line)
    unknown: set[str] = dataclasses.field(default_factory=set)                      # ids that anchor() didn't know, for a report


def pandoc(text: str, *args: str) -> str:
    r = subprocess.run(["pandoc", "--wrap=none", *args], input=text, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"pandoc {' '.join(args)}\n{r.stderr[-2000:]}")
    return r.stdout


def text_of(inlines: list) -> str:
    out = []
    for x in inlines:
        if x["t"] in ("Str", "Code", "RawInline"):
            out.append(x["c"] if x["t"] == "Str" else x["c"][1])
        elif x["t"] in ("Space", "SoftBreak", "LineBreak"):
            out.append(" ")
        elif isinstance(x.get("c"), list):
            out.append(text_of([y for y in (x["c"][1] if x["t"] in ("Link", "Image", "Span", "Quoted") else x["c"]) if isinstance(y, dict)]))
    return "".join(out)


def words(text: str) -> list:
    out = []
    for i, line in enumerate(text.strip("\n").split("\n")):
        if i:
            out.append({"t": "SoftBreak"})
        for j, w in enumerate(line.split(" ")):
            if j:
                out.append({"t": "Space"})
            if w:
                out.append({"t": "Str", "c": w})
    return out


def code(text: str) -> dict:
    return {"t": "Code", "c": [["", [], []], text]}


def fenced(text: str, language: str = "") -> str:
    """A code block whose fence is longer than any row of backticks in it."""
    ticks = max([3] + [len(m) + 1 for m in re.findall(r"`+", text)])
    return f"{'`' * ticks}{language}\n{text.rstrip(chr(10))}\n{'`' * ticks}"


def inline_code(text: str) -> str:
    ticks = "`" * max([1] + [len(m) + 1 for m in re.findall(r"`+", text)])
    pad = " " if text.startswith("`") or text.endswith("`") or (text.startswith(" ") and text.endswith(" ") and text.strip()) else ""
    return f"{ticks}{pad}{text}{pad}{ticks}"


class Tree:
    def __init__(self, dialect: Dialect):
        self.d = dialect

    def walk(self, x):
        if isinstance(x, list):
            if x and all(isinstance(e, dict) and "t" in e for e in x):
                return self.inlines(x) if x[0]["t"] in INLINES else self.blocks(x)
            return [self.walk(e) for e in x]
        if isinstance(x, dict) and "c" in x:
            return {**x, "c": self.walk(x["c"])}
        return x

    def quote(self, label: str, blocks: list) -> dict:
        head = [{"t": "Strong", "c": [{"t": "Str", "c": label}]}]
        if blocks and blocks[0]["t"] in ("Para", "Plain"):
            blocks = [{"t": "Para", "c": head + [{"t": "Space"}] + blocks[0]["c"]}] + blocks[1:]
        else:
            blocks = [{"t": "Para", "c": head}] + blocks
        return {"t": "BlockQuote", "c": blocks}

    def blocks(self, blocks: list) -> list:
        out = []
        for b in blocks:
            t, c = b["t"], b.get("c")
            if t == "Div":
                (_, classes, _), inner = c
                kind = next((LABELS[k] for k in classes if k in LABELS), "")
                if inner and inner[0]["t"] == "Div" and "title" in inner[0]["c"][0][1]:   # "> [!NOTE]" comes with its own title
                    inner = inner[1:]
                titled = next((k for k in ("example", "figure") if k in classes), "")
                if titled and inner and inner[0]["t"] == "Header":
                    title = self.inlines(self.heading(inner[0]["c"][2]))
                    out.append({"t": "Para", "c": [{"t": "Strong", "c": [{"t": "Str", "c": titled.capitalize() + ":"}, {"t": "Space"}] + title}]})
                    inner = inner[1:]
                inner = self.blocks(inner)
                out.extend([self.quote(kind + ":", inner)] if kind else inner)
            elif t == "DefinitionList":
                out.append({"t": "BulletList", "c": [[{"t": "Para", "c": self.inlines(term)}] + [{"t": "Para", "c": x["c"]} if x["t"] == "Plain" else x for d in defs for x in self.blocks(d)]
                                                     for term, defs in c]})
            elif t == "CodeBlock":
                (_, classes, _), text = c
                out.append({"t": "RawBlock", "c": ["markdown", fenced(text, classes[0] if classes else "")]})
            elif t == "RawBlock":
                if c[0] == "html" and not c[1].lstrip().startswith("<!--"):   # upstream reads no HTML: there it's text
                    out.append({"t": "Para", "c": words(c[1])})
                elif c[0] != "html":
                    out.append(b)
            elif t == "Header":
                level, attr, inner = c
                inner = self.inlines(self.heading(inner))
                if self.d.headings is None:
                    out.append({"t": "Para", "c": [{"t": "Strong", "c": inner}]})
                else:
                    out.append({"t": "Header", "c": [min(6, level + self.d.headings), ["", [], []], inner]})
            else:
                out.append({**b, "c": self.walk(c)} if c is not None else b)
        return out

    @staticmethod
    def heading(inlines: list) -> list:
        """Without the {#id} at its end, for a reader that didn't take it as one."""
        if inlines and inlines[-1]["t"] == "Str" and (m := ID.search(inlines[-1]["c"])):
            rest = inlines[-1]["c"][: m.start()]
            inlines = inlines[:-1] + ([{"t": "Str", "c": rest}] if rest else [])
            while inlines and inlines[-1]["t"] == "Space":
                inlines = inlines[:-1]
        return inlines

    def inlines(self, inlines: list, linked: bool = False) -> list:
        """linked: this is the text of a link, where nothing can be a link itself."""
        out, i = [], 0
        while i < len(inlines):
            x = inlines[i]
            t, c = x["t"], x.get("c")
            nxt = inlines[i + 1] if i + 1 < len(inlines) else None
            if t == "Str" and nxt and nxt["t"] == "Code" and (m := ROLE.search(c)):
                if c[: m.start()]:
                    out.append({"t": "Str", "c": c[: m.start()]})
                out.append(code(nxt["c"][1]) if linked else self.role(m[1], nxt["c"][1]))
                i += 2
                continue
            i += 1
            if t == "Str":
                c = re.sub(r"\[\]\{#[\w.-]+\}", "", c)
                if c:
                    out.append({"t": "Str", "c": c})
            elif t == "RawInline":
                if c[0] == "html" and not c[1].startswith("<!--"):
                    out.append({"t": "Str", "c": c[1]})
                elif c[0] != "html":
                    out.append(x)
            elif t == "Span":
                (_, classes, _), inner = c
                inner = self.inlines(inner)
                out.extend([{"t": "Strong", "c": inner}] if "keycap" in classes and inner else inner)
            elif t == "Image":
                out.extend(self.inlines(c[1]))
            elif t == "Link":
                out.extend(self.inlines(c[1], True) if linked else self.link(x))
            elif t in ("Emph", "Strong", "Strikeout", "Underline", "Superscript", "Subscript", "SmallCaps"):
                out.append({**x, "c": self.inlines(c, linked)})
            elif t == "SoftBreak" and self.d.breaks:
                out.append({"t": "LineBreak"})
            else:
                out.append({**x, "c": self.walk(c)} if isinstance(c, list) else x)
        return out

    def role(self, name: str, text: str) -> dict:
        target = None
        if name == "option":
            target = self.d.option(text)
        elif name == "manpage":
            target = self.d.manpages.get(text)
        return {"t": "Link", "c": [["", [], []], [code(text)], [target, ""]]} if target else code(text)

    def link(self, x: dict) -> list:
        attr, inner, (url, title) = x["c"]
        inner = self.inlines(inner, True)
        if not url.startswith("#") and re.match(r"(nixos-|nix-darwin-)?opt-", url) and self.d.anchor(url):
            url = "#" + url   # upstream forgot the #
        if not url.startswith("#"):
            scheme = re.match(r"([A-Za-z][A-Za-z0-9+.-]*):", url)
            if scheme and scheme[1].lower() not in SCHEMES and text_of(inner) == url:
                return [{"t": "Str", "c": f"<{url}>"}]   # <domain:ipv4> is a placeholder, not an address
            url = self.d.link(url) or url
            return [{"t": "Link", "c": [["", [], []], inner or words(url), [url, title]]}]
        found = self.d.anchor(url[1:])
        if not found:
            self.d.unknown.add(url[1:])
            return inner or [code(url[1:])]
        target, text = found
        if not inner:
            inner = [code(text)] if re.match(r"(opt|nixos-opt|nix-darwin-opt)-", url[1:]) else spans(text)
        return [{"t": "Link", "c": [["", [], []], inner, [target, ""]]}]


def prepare(text: str) -> str:
    """What nixos-render-docs reads differently from pandoc, made the same before pandoc gets it. Code blocks stay as they are.

    - A ":::" line right under a line of text, and a link whose target is on a line of its own.
    - A line that starts with a tag such as <option>: HTML is off upstream, so it is text and doesn't end the paragraph.
    - A line that starts with ":::" and is no fence is text, and a block that is still open at the end ends there.
    And what upstream gets wrong itself: "::: {.note}" at the end of a line of text, where it was meant to start a note,
    and a text of which every line is indented, which would make all of it a code block."""
    out, prose = [], []
    fence, opened = "", 0

    def flush() -> None:
        out.append(re.sub(r"\]\(\s*\n\s*(\S+)\s*\n?\s*\)|\]\([ \t]+(\S+)[ \t]+\)", lambda m: f"]({m[1] or m[2]})", "\n".join(prose)))
        prose.clear()

    def feed(line: str) -> None:
        nonlocal fence, opened
        m = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence:
            out.append(line)
            if m and m[1][0] == fence[0] and len(m[1]) >= len(fence) and not line.strip().strip(fence[0]):
                fence = ""
        elif m:
            flush()
            fence = m[1]
            out.append(line)
        else:
            if late := re.fullmatch(r"(\s*)(\S.*?)\s+(:{3,}\s*\{\.[a-z]+\})\s*", line):
                prose.append(late[1] + late[2])
                line = late[1] + late[3]
            if OPENS.match(line):
                opened += 1
            elif CLOSES.match(line):
                opened = max(0, opened - 1)
            elif re.match(r"^\s*:{3,}", line):
                line = re.sub(r"^(\s*):", r"\1\\:", line)
            elif (tag := re.match(r"^(\s*)<(?=/?[A-Za-z][A-Za-z0-9-]*(?:\s|/?>|$))", line)) and (len(tag[1]) < 4 or prose and prose[-1].strip()):
                line = f"{tag[1]}\\{line[len(tag[1]):]}"
            div = re.match(r"^\s*:{3,}", line)
            if prose and prose[-1].strip() and (div or re.fullmatch(r"\s*:{3,}\s*", prose[-1])) and line.strip() and not (div and re.match(r"^\s*:{3,}", prose[-1])):
                prose.append("")
            prose.append(line)

    for line in textwrap.dedent(text).split("\n"):
        feed(line)
    while opened and not fence:
        feed(":::")
    flush()
    return "\n".join(out)


def _parse(text: str, reader: str) -> dict:
    return json.loads(pandoc(text, "-f", reader, "-t", "json", "--preserve-tabs"))


def _write(doc: dict) -> str:
    return pandoc(json.dumps(doc), "-f", "json", "-t", WRITER)


def _batch(texts: Sequence[str], d: Dialect) -> list[str]:
    """Several texts in one run of pandoc, with a marked paragraph after each. None when a text ran over its mark: then each goes alone."""
    doc = _parse("".join(f"{prepare(t)}\n\n{MARK}{i:06d}\n\n" for i, t in enumerate(texts)), d.reader)
    parts, now = [], []
    for b in doc["blocks"]:
        if b["t"] == "Para" and len(b["c"]) == 1 and b["c"][0]["t"] == "Str" and b["c"][0]["c"] == f"{MARK}{len(parts):06d}":
            parts.append(now)
            now = []
        else:
            now.append(b)
    if len(parts) != len(texts) or now:
        return []
    tree = Tree(d)
    blocks = []
    for i, p in enumerate(parts):
        blocks += tree.blocks(p) + [{"t": "Para", "c": [{"t": "Str", "c": f"{MARK}{i:06d}"}]}]
    out = re.split(rf"^{MARK}\d{{6}}$", _write({**doc, "blocks": blocks}), flags=re.M)
    return [o.strip("\n") for o in out[:-1]] if len(out) == len(texts) + 1 else []


def parse(text: str, reader: str = MANUAL_READER) -> dict:
    """A whole document, for outline() and render()."""
    return _parse(prepare(text), reader)


def marked(inlines: list) -> str:
    """The text of inlines, with `code` marked."""
    return "".join(f"`{x['c'][1]}`" if x["t"] == "Code" else text_of([x]) for x in inlines)


def spans(text: str) -> list:
    """The inlines of such a text."""
    out: list = []
    for i, part in enumerate(text.split("`")):
        if part:
            out += [code(part)] if i % 2 else words(part)
    return out


def outline(doc: dict) -> tuple[list[str], dict[str, int]]:
    """The text of every heading that render() keeps (see marked), and for every {#id} the number of the heading it is on or under."""
    heads: list[str] = []
    ids: dict[str, int] = {}

    def walk(x, titled: bool = False) -> None:
        if isinstance(x, list):
            for i, e in enumerate(x):
                walk(e, titled and i == 0)
        elif isinstance(x, dict):
            t, c = x.get("t"), x.get("c")
            if t == "Header":
                inner = Tree.heading(c[2])
                m = ID.search(c[2][-1]["c"]) if c[2] and c[2][-1]["t"] == "Str" else None
                if not titled:
                    heads.append(marked(inner))
                if ident := c[1][0] or (m[1] if m else ""):
                    ids.setdefault(ident, max(0, len(heads) - 1))
            elif t in ("Div", "Span"):
                if c[0][0]:
                    ids.setdefault(c[0][0], max(0, len(heads) - 1))
                if t == "Div" and ("example" in c[0][1] or "figure" in c[0][1]):
                    walk(c[1][:1], True)
                    walk(c[1][1:])
                else:
                    walk(c[1])
            elif t == "Str":
                for m in re.finditer(r"\[\]\{#([\w.-]+)\}", c):
                    ids.setdefault(m[1], max(0, len(heads) - 1))
            else:
                walk(c)

    walk(doc["blocks"])
    return heads, ids


def render(doc: dict, d: Dialect) -> str:
    return _write({**doc, "blocks": Tree(d).blocks(doc["blocks"])}).strip("\n") + "\n"


def relative(to: str, here: str) -> str:
    """The link from the page "here" to the page "to", both as the paths given to page()."""
    return posixpath.relpath(to + ".md", posixpath.dirname(here) or ".")


def one(text: str, d: Dialect) -> str:
    doc = _parse(prepare(text), d.reader)
    return _write({**doc, "blocks": Tree(d).blocks(doc["blocks"])}).strip("\n")


def convert(texts: Sequence[str], d: Dialect, size: int = 300) -> dict[str, str]:
    """Every text, converted. Equal texts are done once."""
    todo = sorted({t for t in texts if t.strip()})
    alone = [t for t in todo if REFERENCE.search(t) or MARK in t or "[^" in t]
    rest = sorted(set(todo) - set(alone))
    groups = [rest[i : i + size] for i in range(0, len(rest), size)]

    def group(g: list[str]) -> list[str]:
        return _batch(g, d) or [one(t, d) for t in g]

    done = {"": ""}
    with ThreadPoolExecutor(WORKERS) as pool:
        for g, r in zip(groups, pool.map(group, groups)):
            done.update(zip(g, r))
        done.update(zip(alone, pool.map(lambda t: one(t, d), alone)))
    return {t: done[t] if t.strip() else "" for t in texts}
