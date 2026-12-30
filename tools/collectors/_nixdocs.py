"""Shared by the collectors nix-manual, nix-dev and nix-pills.

Most of it is pandoc's document tree as plain lists and dicts: read a text into it, change it, write GitHub-flavoured
Markdown. A tree is what "pandoc -t json" gives: {"blocks": [...]}, where every node is {"t": type, "c": content}.
Text is a whole page that upstream wrote in Markdown, on its way through such a tree.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from collections.abc import Callable, Iterator
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import MAX_PAGE, headings, pandoc, slug  # noqa: E402

NO_ATTR = ["", [], []]
NO_LANGUAGE = "nixlib-no-language"  # pandoc indents a code block that has no class: with this one it gets a fence
WITH_ID = {"Header": 1, "Div": 0, "Span": 0, "Link": 0, "Image": 0, "Code": 0, "CodeBlock": 0}  # where the attributes are
FENCE = re.compile(r"^([ >]*)(\x60{3,}|~{3,})(.*)$")
ITEM_FENCE = re.compile(r"^((?:[ >]*(?:[-*+]|\d+[.)]) +)+)((?:\x60{3,}|~{3,}).*)$")
LABELS = ("Note", "Warning", "Tip", "Important", "Caution")
# CommonMark with what MyST and mdBook add to it; quotes and dashes stay as they were typed
MARKDOWN = "commonmark+pipe_tables+footnotes+bracketed_spans+task_lists+strikeout+autolink_bare_uris"


def read(text: str, source: str) -> dict:
    return json.loads(pandoc(text, source, "json", "--preserve-tabs"))


def Str(s: str) -> dict:
    return {"t": "Str", "c": s}


def words(s: str) -> list[dict]:
    out: list[dict] = []
    for w in s.split():
        out += [{"t": "Space"}, Str(w)]
    return out[1:]


def node(t: str, *c: object) -> dict:
    return {"t": t, "c": list(c) if len(c) != 1 else c[0]}


def walk(x: object, f: Callable[[dict], object]) -> object:
    """From the leaves up. f gets a node and returns it, another one, a list of nodes to put in its place, or None to drop it."""
    if isinstance(x, list):
        out = []
        for i in x:
            r = walk(i, f)
            if isinstance(i, dict) and "t" in i and (r is None or isinstance(r, list)):
                out.extend(r or [])
            else:
                out.append(r)
        return out
    if isinstance(x, dict):
        if "t" not in x:
            return {k: walk(v, f) for k, v in x.items()}
        return f({"t": x["t"], "c": walk(x["c"], f)} if "c" in x else x)
    return x


def nodes(x: object) -> Iterator[dict]:
    """Every node, in the order of the text."""
    if isinstance(x, list):
        for i in x:
            yield from nodes(i)
    elif isinstance(x, dict):
        if "t" in x:
            yield x
        yield from nodes(x.get("c") if "t" in x else list(x.values()))


def text(x: object) -> str:
    """The plain text of a node or a list of nodes."""
    out = []
    for n in nodes(x):
        t = n["t"]
        if t == "Str":
            out.append(n["c"])
        elif t in ("Code", "Math"):
            out.append(n["c"][1])
        elif t in ("Space", "SoftBreak", "LineBreak"):
            out.append(" ")
    return "".join(out)


def ids(x: object) -> list[str]:
    """Every id in a node, in the order of the text."""
    return [n["c"][WITH_ID[n["t"]]][0] for n in nodes(x) if n["t"] in WITH_ID and n["c"][WITH_ID[n["t"]]][0]]


def trim(inlines: list[dict]) -> list[dict]:
    """Without the spaces and line breaks at both ends."""
    a, b = 0, len(inlines)
    while a < b and inlines[a]["t"] in ("Space", "SoftBreak", "LineBreak"):
        a += 1
    while b > a and inlines[b - 1]["t"] in ("Space", "SoftBreak", "LineBreak"):
        b -= 1
    return inlines[a:b]


def join_lists(x: object) -> object:
    """Two bullet lists in a row become one: Markdown has nothing to keep them apart."""
    if isinstance(x, dict):
        return {k: join_lists(v) for k, v in x.items()}
    if not isinstance(x, list):
        return x
    out: list = []
    for i in map(join_lists, x):
        if out and all(isinstance(j, dict) and j.get("t") == "BulletList" for j in (i, out[-1])):
            out[-1] = node("BulletList", out[-1]["c"] + i["c"])
        else:
            out.append(i)
    return out


def code_block(n: dict) -> dict:
    """A code block that keeps only its language."""
    classes = [c for c in n["c"][0][1] if re.fullmatch(r"[A-Za-z0-9_+#.-]+", c) and c.lower() not in ("nohighlight", "sourcecode", "hljs")]
    return node("CodeBlock", ["", [classes[0] if classes else NO_LANGUAGE], []], n["c"][1])


def admonition(n: dict, labels: tuple[str, ...] = LABELS) -> dict:
    """A quote that starts with a line of its own saying **Note** or **Warning** becomes "> **Note:** text"."""
    blocks = n["c"]
    if not blocks or blocks[0]["t"] not in ("Para", "Plain"):
        return n
    first = trim(blocks[0]["c"])
    if not first or first[0]["t"] != "Strong" or text(first[0]).rstrip(":") not in labels:
        return n
    label, rest = node("Strong", [Str(text(first[0]).rstrip(":") + ":")]), first[1:]
    if rest and rest[0]["t"] == "Str" and rest[0]["c"] == ":":
        rest = rest[1:]
    elif rest and not any(i["t"] in ("LineBreak", "SoftBreak") for i in rest[:2]):
        return n  # "**Note** that ..." is a sentence, and "**Note:** text" is as it should be
    rest = trim(rest)
    if rest:
        return node("BlockQuote", [node("Para", [label, {"t": "Space"}, *rest]), *blocks[1:]])
    if len(blocks) > 1 and blocks[1]["t"] in ("Para", "Plain"):
        return node("BlockQuote", [node("Para", [label, {"t": "Space"}, *blocks[1]["c"]]), *blocks[2:]])
    return node("BlockQuote", [node("Para", [label]), *blocks[1:]])


def table(n: dict) -> list[dict]:
    """A table that Markdown can hold stays one. One with code blocks, lists or several paragraphs in a cell becomes a
    list with an item for each row, where every cell starts with the heading of its column. A row with only its first
    cell filled in is a heading inside the table, and has no such start."""
    attr, caption, cols, head, bodies, foot = n["c"]
    simple = True

    def cell(c: list) -> list:
        nonlocal simple
        blocks = []
        for b in c[4]:
            if b["t"] in ("Para", "Plain"):
                inl = trim(b["c"])
                if any(i["t"] == "LineBreak" for i in inl):
                    simple = False
                if inl:
                    blocks.append(node("Plain", inl))
            else:
                blocks.append(b)
        if len(blocks) > 1 or (blocks and blocks[0]["t"] != "Plain") or c[2] != 1 or c[3] != 1:
            simple = False
        return [c[0], c[1], c[2], c[3], blocks]

    def rows(rs: list) -> list:
        return [[r[0], [cell(c) for c in r[1]]] for r in rs]

    head = [head[0], rows(head[1])]
    bodies = [[b[0], b[1], rows(b[2]), rows(b[3])] for b in bodies]
    foot = [foot[0], rows(foot[1])]
    if simple:
        return [node("Table", attr, caption, cols, head, bodies, foot)]
    names = [c[4][0]["c"] if c[4] else [] for c in head[1][-1][1]] if head[1] else []
    items = []
    for r in [r for b in bodies for r in b[2] + b[3]] + foot[1]:
        item = []
        alone = len(r[1]) > 1 and not any(c[4] for c in r[1][1:])
        for i, c in enumerate(r[1]):
            if not c[4]:
                continue
            label = [node("Strong", [*names[i], Str(":")])] if i < len(names) and names[i] and not alone else []
            if c[4][0]["t"] == "Plain":
                item.append(node("Para", [*label, *([{"t": "Space"}] if label else []), *c[4][0]["c"]]))
                item += [node("Para", b["c"]) if b["t"] == "Plain" else b for b in c[4][1:]]
            else:
                item += ([node("Para", label)] if label else []) + [node("Para", b["c"]) if b["t"] == "Plain" else b for b in c[4]]
        if item:
            items.append(item)
    return [node("BulletList", items)] if items else []


def write(blocks: list[dict]) -> str:
    """GitHub-flavoured Markdown without HTML: fenced code with the language right after the fence, a pipe inside code
    in a table escaped, and "$" around mathematics. A list item that starts with code gets its fence on a line of its
    own, below the bullet: a reader that goes line by line (common.py is one) sees where that code starts and ends."""
    md = pandoc(json.dumps({"pandoc-api-version": [1, 23, 1], "meta": {}, "blocks": blocks}), "json", "gfm-raw_html-tex_math_gfm+attributes")
    assert "[TABLE]" not in md, "a table that pandoc can't write"
    out, fence, before = [], None, ""
    for line in md.split("\n"):
        m = ITEM_FENCE.match(line) if fence is None else None
        if m:
            out.append(m[1].rstrip())
            line = re.sub(r"[^>]", " ", m[1]) + m[2]
        m = FENCE.match(line)
        if m and fence is None:
            before, fence, info = m[1], m[2], m[3].strip()
            line = before + fence + ("" if info == NO_LANGUAGE else info)
        elif m and m[1] == before and m[2][0] == fence[0] and len(m[2]) >= len(fence) and not m[3].strip():
            fence = None
        elif fence is None and line.startswith("|"):
            line = re.sub(r"(\x60+)(.+?)\1", lambda c: c[1] + re.sub(r"(?<!\\)\|", r"\\|", c[2]) + c[1], line)
        out.append(line)
    return "\n".join(out)


class Text:
    """A page that upstream wrote in Markdown, read into a tree and written again as the Markdown of this library.

    where(address) says what a link is to: a full address, or (key, anchor) for a page of the same source. An anchor
    upstream is a name that was put in the text as []{#name}, or the one a heading gets from its words. A name in a
    paragraph of its own belongs to the heading that follows it.
    """

    def __init__(self, key: str, markdown: str, where: Callable[[str], str | tuple[str, str]], labels: tuple[str, ...] = LABELS):
        self.key, self.where, self.labels = key, where, labels
        self.links: list[tuple[str, str]] = []  # (page, anchor upstream) of every link to a page of the source
        blocks = walk(read(markdown, MARKDOWN)["blocks"], self._clean)
        first = [i for i, b in enumerate(blocks) if b["t"] == "Header" and b["c"][0] == 1]
        assert first, "a page without a title"
        self.title = text(blocks[first[0]]["c"][2]).strip()
        if len(first) > 1:  # one title for a page: what comes from the second one on goes a level down
            blocks = blocks[: first[1]] + [node("Header", min(b["c"][0] + 1, 6), *b["c"][1:]) if b["t"] == "Header" else b for b in blocks[first[1] :]]
        self.top: list[str] = []          # the names before the first heading
        self.heads: list[list[str]] = []  # and for every heading its own ones and the ones in the text below it
        kept, waiting = [], []
        for b in blocks:
            if b["t"] == "Para" and all(i["t"] == "Span" and not i["c"][1] or i["t"] in ("Space", "SoftBreak") for i in b["c"]):
                waiting += ids(b)
                continue
            if b["t"] == "Header":
                self.heads.append([])
            (self.heads[-1] if self.heads else self.top).extend(waiting + ids(b))
            kept.append(b)
            waiting = []
        (self.heads[-1] if self.heads else self.top).extend(waiting)
        self.text = write(join_lists(walk(kept, self._finish)))
        self.lines = headings(self.text)
        assert len(self.lines) == len(self.heads), f"{self.title}: {len(self.lines)} headings written, {len(self.heads)} expected"

    @staticmethod
    def _clean(n: dict) -> object:
        t = n["t"]
        if t in ("RawBlock", "RawInline"):
            return None
        if t == "Div":
            return n["c"][1]
        if t == "Code":
            return node("Code", NO_ATTR, n["c"][1])
        if t == "CodeBlock":
            return code_block(n)
        if t == "Image":  # no pictures in this library: a link to the picture
            return node("Link", NO_ATTR, n["c"][1] or [Str(n["c"][2][0].rsplit("/", 1)[-1])], [n["c"][2][0], ""])
        if t == "Link":
            return node("Link", NO_ATTR, n["c"][1], [n["c"][2][0], ""])
        if t == "Span" and not n["c"][0][0]:
            return n["c"][1]
        return n

    def _finish(self, n: dict) -> object:
        t = n["t"]
        if t == "Span":
            return n["c"][1]
        if t == "Header":
            return node("Header", n["c"][0], NO_ATTR, trim(n["c"][2]))
        if t in ("Para", "Plain"):
            return node(t, trim(n["c"])) if trim(n["c"]) else None
        if t == "BlockQuote":
            return admonition(n, self.labels)
        if t == "Table":
            return table(n)
        if t == "Link":
            to = self.where(n["c"][2][0])
            if not isinstance(to, str):
                self.links.append(to)
                to = f"nixlib-link:{len(self.links) - 1}"
            return node("Link", NO_ATTR, n["c"][1], [to, ""])
        return n

    def anchors(self) -> dict[str, str]:
        """For every anchor upstream the anchor here: the one of its heading, "" for the title and the top of the page."""
        out, seen, own = {a: "" for a in self.top}, Counter(), {}
        for (line, _, words_), names in zip(self.lines, self.heads):
            here = slug(words_) + (f"-{seen[slug(words_)]}" if seen[slug(words_)] else "")
            seen[slug(words_)] += 1
            own[here] = "" if line == 0 else here
            for a in names:
                out.setdefault(a, own[here])
        return {**own, **out}

    def body(self, anchors: dict[str, dict[str, str]]) -> str:
        def link(m: re.Match, short: bool) -> str:
            to, anchor = self.links[int(m[1])]
            known = anchors.get(to, {})
            here = known.get(anchor) or known.get(anchor.lower(), "") if anchor else ""
            return f"](#{here})" if short and to == self.key and here else f"](nixlib:{to}{'#' + here if here else ''})"

        long = re.sub(r"\]\(nixlib-link:(\d+)\)", lambda m: link(m, False), self.text)
        # a link inside a page is short, unless the page is cut in parts: then common.py has to find the part
        return long if len(long) > MAX_PAGE else re.sub(r"\]\(nixlib-link:(\d+)\)", lambda m: link(m, True), self.text)
