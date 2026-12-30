"""Documents through pandoc's syntax tree: read, change the tree, write as the Markdown of this library.

pandoc's own Markdown writer leaves a few things that this library doesn't want: a table with lists or several paragraphs
in a cell becomes the word [TABLE], code without a language is indented instead of fenced, notes become "[!NOTE]", and
definition lists have no form in GitHub's Markdown. tree() and markdown() see to those.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from collections.abc import Callable
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import FENCE, MAX_PAGE, headings, pandoc, slug  # noqa: E402

PLAIN = "nixlib-plain"   # marks code without a language until the Markdown is written
LANGUAGE = "language-"   # pandoc's writer leaves out a language that it doesn't know (console, text, none), unless it has this before it
NOTES = {"note": "Note", "warning": "Warning", "caution": "Caution", "important": "Important", "tip": "Tip", "hint": "Hint",
         "attention": "Attention", "danger": "Danger", "error": "Error", "seealso": "See also"}
NO_ATTR = ["", [], []]


def read(text: str, source: str) -> dict:
    return json.loads(pandoc(text, source, "json"))


def el(t: str, c: object = None) -> dict:
    return {"t": t} if c is None else {"t": t, "c": c}


def words(text: str) -> list[dict]:
    """A string as pandoc holds it: words with spaces in between."""
    out: list[dict] = []
    for part in re.split(r"(\s+)", text):
        if part:
            out.append(el("Space") if part.isspace() else el("Str", part))
    return out


def text_of(x: object) -> str:
    """The plain text of a piece of the tree."""
    if isinstance(x, list):
        return "".join(text_of(i) for i in x)
    if not isinstance(x, dict) or "t" not in x:
        return ""
    t, c = x["t"], x.get("c")
    if t == "Str":
        return c
    if t in ("Space", "SoftBreak", "LineBreak"):
        return " "
    if t in ("Code", "Math", "CodeBlock"):
        return c[1]
    if t in ("RawInline", "RawBlock", "Note"):
        return ""
    if t in ("Link", "Image"):
        return text_of(c[1])
    return text_of(c)


def walk(x: object, change: Callable[[dict], object]) -> object:
    """change(element) for every element, children before parents. It gives None to keep it, or what comes in its place:
    one element or a list of them."""
    if isinstance(x, list):
        out = []
        for item in x:
            item = walk(item, change)
            new = change(item) if isinstance(item, dict) and "t" in item else None
            out.extend(new) if isinstance(new, list) else out.append(item if new is None else new)
        return out
    if isinstance(x, dict):
        return {k: walk(v, change) for k, v in x.items()}
    return x


def flatten(blocks: list[dict]) -> list[dict]:
    """Blocks as one line of text, for a table cell: GitHub's tables have no room for more."""
    out: list[dict] = []

    def add(inlines: list[dict]) -> None:
        if out and inlines:
            out.append(el("Space"))
        out.extend(i if i.get("t") not in ("SoftBreak", "LineBreak") else el("Space") for i in inlines)

    for b in blocks:
        t, c = b["t"], b.get("c")
        if t in ("Para", "Plain"):
            add(c)
        elif t == "CodeBlock":
            add([el("Code", [NO_ATTR, " ".join(l.strip() for l in c[1].split("\n") if l.strip())])])
        elif t in ("BulletList", "OrderedList"):
            for n, item in enumerate(c if t == "BulletList" else c[1], 1):
                add([el("Str", "•" if t == "BulletList" else f"{n}."), el("Space"), *flatten(item)])
        elif t in ("BlockQuote", "Div", "Figure"):
            add(flatten(c if t == "BlockQuote" else c[-1]))
        elif t == "LineBlock":
            for line in c:
                add(line)
        elif t == "Header":
            add([el("Strong", c[2])])
        elif t != "HorizontalRule":
            add(words(text_of(b)))
    return out


def simple_table(table: dict) -> list[dict]:
    """A table that pandoc can write as a pipe table: every cell one line, no cell over several rows or columns.
    A cell over several rows is repeated in each of them; one over several columns stands in the first."""
    _, caption, _, head, bodies, foot = table["c"]
    rows, waiting = [], {}
    sources = [(r, True) for r in head[1]]
    for body in bodies:
        sources += [(r, not rows and not head[1]) for r in body[2]] + [(r, False) for r in body[3]]
    sources += [(r, False) for r in foot[1]]
    heads = 0
    for row, is_head in sources:
        cells: list[list[dict]] = []

        def carry() -> None:
            while len(cells) in waiting:
                left, content = waiting[len(cells)]
                if left > 1:
                    waiting[len(cells)] = (left - 1, content)
                else:
                    del waiting[len(cells)]
                cells.append(content)

        for _, _, rowspan, colspan, blocks in row[1]:
            carry()
            content = flatten(blocks)
            for k in range(max(colspan, 1)):
                if rowspan > 1:
                    waiting[len(cells)] = (rowspan - 1, content if k == 0 else [])
                cells.append(content if k == 0 else [])
        carry()
        rows.append(cells)
        heads += is_head and heads == len(rows) - 1
    if not rows:
        return []
    width = max(map(len, rows))
    cell = lambda inlines: [NO_ATTR, el("AlignDefault"), 1, 1, [el("Plain", inlines)] if inlines else []]
    made = [[NO_ATTR, [cell(c) for c in r + [[]] * (width - len(r))]] for r in rows]
    heads = min(heads, 1)
    new = el("Table", [NO_ATTR, [None, []], [[el("AlignDefault"), el("ColWidthDefault")]] * width, [NO_ATTR, made[:heads]],
                       [[NO_ATTR, 0, [], made[heads:]]], [NO_ATTR, []]])
    title = flatten(caption[1])
    return ([el("Para", [el("Strong", title)])] if title else []) + [new]


def join_lists(x: object) -> None:
    """Two definition lists with nothing between them are one list, and two lists with bullets too."""
    if isinstance(x, dict):
        for v in x.values():
            join_lists(v)
    elif isinstance(x, list):
        for v in x:
            join_lists(v)
        i = 0
        while i + 1 < len(x):
            a, b = x[i], x[i + 1]
            if isinstance(a, dict) and isinstance(b, dict) and a.get("t") == b.get("t") and a.get("t") in ("DefinitionList", "BulletList"):
                a["c"] += b["c"]
                del x[i + 1]
            else:
                i += 1


def term_of(term: list[dict]) -> list[dict]:
    """The term of a definition list, bold as in upstream's pages, unless it is code or has bold text of its own."""
    kinds = {i["t"] for i in term if i["t"] not in ("Space", "SoftBreak") and not (i["t"] == "Str" and not i["c"].strip(",|/"))}
    return term if "Strong" in kinds or kinds <= {"Code"} else [el("Strong", term)]


def tree(doc: dict, *, image: Callable[[str], str] | None = None) -> dict:
    """The changes that every source needs. image(url) gives the full address of a picture, which becomes a link."""

    def picture(c: list) -> list[dict]:
        label = c[1] or words(c[2][1])
        return [el("Link", [NO_ATTR, label, [image(c[2][0]) if image else c[2][0], ""]])] if label else []

    def change(e: dict) -> object:
        t, c = e["t"], e.get("c")
        if t == "CodeBlock" and not c[0][1]:
            return el("CodeBlock", [[c[0][0], [PLAIN], []], c[1]])
        if t == "CodeBlock":
            return el("CodeBlock", [[c[0][0], [LANGUAGE + c[0][1][0]], []], c[1]])
        if t in ("RawBlock", "RawInline"):
            return []
        if t == "Image":
            return picture(c)
        if t == "Figure":
            return [b for b in c[2] if text_of(b).strip()] + [b if b["t"] != "Plain" else el("Para", b["c"]) for b in c[1][1]]
        if t == "Table":
            return simple_table(e)
        if t == "DefinitionList":
            if all(len(defs) == 1 and len(defs[0]) == 1 and defs[0][0]["t"] == "Plain" for _, defs in c):   # a field list
                return el("BulletList", [[el("Plain", [el("Strong", [*term, el("Str", ":")]), el("Space"), *defs[0][0]["c"]])] for term, defs in c])
            para = lambda b: el("Para", b["c"]) if b["t"] == "Plain" else b
            return el("BulletList", [[el("Para", term_of(term)), *(para(b) for d in defs for b in d)] for term, defs in c])
        if t == "Div":
            classes, blocks = c[0][1], c[1]
            kind = next((k for k in classes if k in NOTES or k == "admonition"), None)
            if "title" in classes:
                return None   # the title of a note: the note itself takes it, below
            if not kind:
                return blocks
            label = NOTES.get(kind, "")
            if blocks and (blocks[0]["t"] == "Div" and "title" in blocks[0]["c"][0][1] or kind == "admonition"):
                label, blocks = text_of(blocks[0]).strip() or label, blocks[1:]
            mark = [el("Strong", [el("Str", label + ":")])] if label else []
            if blocks and blocks[0]["t"] in ("Para", "Plain"):
                blocks = [el("Para", [*mark, el("Space"), *blocks[0]["c"]]), *blocks[1:]]
            elif mark:
                blocks = [el("Para", mark), *blocks]
            return el("BlockQuote", blocks)
        if t == "Link":   # a link inside a link, which the changes above can make
            return el("Link", [c[0], walk(c[1], lambda i: i["c"][1] if i["t"] == "Link" else None), c[2]])
        return None

    doc["blocks"] = walk(doc["blocks"], lambda e: e["c"][1] if e["t"] == "Div" and not e["c"][0][1] else None)   # a label around a block
    join_lists(doc["blocks"])
    doc["blocks"] = walk(doc["blocks"], change)
    join_lists(doc["blocks"])   # once more: a definition list is a list with bullets now
    return doc


def anchors(doc: dict) -> dict[str, str]:
    """pandoc's name of every heading and every other target, and the anchor that the heading gets in the Markdown."""
    found: dict[str, str] = {}
    count: Counter[str] = Counter()
    here = [""]

    def visit(x: object) -> None:
        if isinstance(x, list):
            for i in x:
                visit(i)
        elif isinstance(x, dict):
            t, c = x.get("t"), x.get("c")
            if t == "Header":
                base = slug(text_of(c[2]))
                here[0] = base if not count[base] else f"{base}-{count[base]}"
                count[base] += 1
                found.setdefault(here[0], here[0])
                if c[1][0]:
                    found[c[1][0]] = here[0]
            elif t in ("Span", "Div", "Code", "CodeBlock", "Link") and c[0][0]:
                found.setdefault(c[0][0], here[0])
            visit(c)

    visit(doc["blocks"])
    return found


def title_of(doc: dict) -> str:
    first = next((b for b in doc["blocks"] if b["t"] == "Header"), None)
    return re.sub(r"\s+", " ", text_of(first["c"][2])).strip() if first else ""


def tidy(text: str) -> str:
    """pandoc's Markdown as this library writes it: the language right after the fence, and no backslash where the
    character can't be read as markup, so that a search for [KNL] or a|b finds it."""
    out, fence = [], None
    for line in text.split("\n"):
        m = FENCE.match(line)
        if m and fence is None:
            fence = m[1]
            line = re.sub(r"^(\s*`{3,}|\s*~{3,})\s*(\S*)$", lambda f: f[1] + ("" if f[2] == PLAIN else f[2]), line)
        elif m and m[1][0] == fence[0] and len(m[1]) >= len(fence) and not line.strip().strip(fence[0]):
            fence = None
        elif fence is None:
            table = line.lstrip().startswith("|")
            pieces = re.split(r"(`+[^`\n]*?`+)", line)
            for i in range(0, len(pieces), 2):
                p = pieces[i]
                p = re.sub(r"\\([\[~])", r"\1", p)
                p = re.sub(r"\\\](?![(\[:])", "]", p)
                p = re.sub(r"(?<!^)(?<!^[ >])\\([#>])", r"\1", p)
                p = re.sub(r"\\\$(?![^$]*\$)", "$", p)
                pieces[i] = p if table else re.sub(r"\\\|", "|", p)
            line = "".join(pieces)
            if not line.strip() and out and not out[-1].strip():
                continue   # one empty line is enough, outside code
        out.append(line)
    return "\n".join(out).strip("\n") + "\n"


def markdown(doc: dict) -> str:
    return tidy(pandoc(json.dumps(doc), "json"))


def single_title(title: str, body: str, first: bool) -> str:
    """A page starts with its title as its only level 1 heading. first says that the first heading of the text is that
    title: it moves to the top when other text stands above it. Without it the title is written above the text. Every
    other level 1 heading goes one level down, together with the headings that follow it."""
    lines = body.split("\n")
    found = headings(body)
    if first and found and found[0][1] == 1:
        top = lines.pop(found[0][0])
        if found[0][0] < len(lines) and not lines[found[0][0]].strip():
            lines.pop(found[0][0])   # the empty line that followed the heading
        while lines and not lines[0].strip():
            lines.pop(0)
        lines[:0] = [top, ""]
    elif not (found and found[0][0] == 0 and lines[0] == f"# {title}"):   # not there yet
        lines[:0] = [f"# {title}", ""]
    found = headings("\n".join(lines))
    start = next((h[0] for h in found[1:] if h[1] == 1), None)
    for at, level, _ in found[1:]:
        if start is not None and at >= start:
            lines[at] = "#" * min(6, level + 1) + lines[at].lstrip()[level:]
    return "\n".join(lines)


def links_in_long_page(doc: dict, key: str, text: str) -> str:
    """common.py cuts a long page in parts, and a link to a heading of the same page then has to say which page: it
    becomes a link with the key of the page, which common.py turns into a link to the right part."""
    if len(text) <= MAX_PAGE - 500:
        return text
    found = [h for h in headings(text) if h[0] > 0]
    level = next((l for l in range(1, 7) if sum(h[1] == l for h in found) >= 2), 0)
    if not level:
        return text
    first = next(i for i, h in enumerate(found) if h[1] <= level)
    known = {slug(h[2]) for h in found[first:]}

    def change(e: dict) -> object:
        if e["t"] == "Link" and e["c"][2][0].startswith("#"):
            frag = e["c"][2][0][1:]
            return el("Link", [e["c"][0], e["c"][1], [f"nixlib:{key}#{frag}", ""]]) if frag in known else e["c"][1]
        return None

    doc["blocks"] = walk(doc["blocks"], change)
    blocks, count = [], 0
    for block in doc["blocks"]:   # a footnote stays in the part that it belongs to: [1] in the text, and the note below that block
        notes: list[list[dict]] = []
        blocks += walk([block], lambda e: (notes.append(e["c"]), el("Str", f"[{count + len(notes)}]"))[1] if e["t"] == "Note" else None)
        for note in notes:
            count += 1
            first = note[0]["c"] if note and note[0]["t"] in ("Para", "Plain") else []
            blocks += [el("Para", [el("Str", f"[{count}]"), el("Space"), *first]), *note[1 if first else 0 :]]
    doc["blocks"] = blocks
    return markdown(doc)
