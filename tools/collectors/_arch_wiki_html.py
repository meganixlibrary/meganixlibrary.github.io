"""The HTML of a wiki page from the arch-wiki-docs package, turned into Markdown.

Only the standard library. convert() gives the Markdown with a mark at every link to another wiki page, the list of those
links, the headings, and the ids upstream gave to headings and other places, so the collector can make links to a section work.
"""
from __future__ import annotations

import re
import sys
from html.parser import HTMLParser

SITE = "https://wiki.archlinux.org"
VOID = frozenset("area base br col embed hr img input link meta param source track wbr".split())
BLOCK = frozenset("address article blockquote caption center dd details div dl dt figcaption figure footer form h1 h2 h3 h4 h5 h6 header hr li "
                  "main nav ol p pre section summary table tbody td tfoot th thead tr ul".split())
BR, SPACE, OPEN, MID, CLOSE = "\x02", "\x03", "\x05", "\x06", "\x04"   # a line break, a space inside code, and the three marks of a link
CONTROL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
EDGE = BR + " "
LIST = re.compile(r"(?:[-+*]|\d+[.)])(?: |$)")
SPECIAL = re.compile(r"(?:[-+*] |\d+[.)] |`{3,}|>|\||#{1,6} )")   # a block that isn't a plain paragraph
SUPER = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
MAX_CODE_LINES_IN_CELL = 6


class Node:
    __slots__ = ("tag", "attrs", "children", "_block")

    def __init__(self, tag: str, attrs: dict[str, str]):
        self.tag, self.attrs, self.children, self._block = tag, attrs, [], None

    @property
    def classes(self) -> list[str]:
        return self.attrs.get("class", "").split()

    @property
    def style(self) -> str:
        return self.attrs.get("style", "").replace(" ", "")

    def text(self) -> str:
        return "".join(c if isinstance(c, str) else "\n" if c.tag == "br" else c.text() for c in self.children)

    def has_block(self) -> bool:
        if self._block is None:
            self._block = any(isinstance(c, Node) and (c.tag in BLOCK or c.has_block()) for c in self.children)
        return self._block

    def find(self, tag: str) -> list["Node"]:
        out = []
        for c in self.children:
            if isinstance(c, Node):
                out += [c] if c.tag == tag else c.find(tag)
        return out


class Tree(HTMLParser):
    """The package's HTML is written by a serializer, so every element that has an end tag gets one."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", {})
        self.open = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, {k: v or "" for k, v in attrs})
        self.open[-1].children.append(node)
        if tag not in VOID:
            self.open.append(node)

    def handle_startendtag(self, tag, attrs):
        self.open[-1].children.append(Node(tag, {k: v or "" for k, v in attrs}))

    def handle_endtag(self, tag):
        for i in range(len(self.open) - 1, 0, -1):
            if self.open[i].tag == tag:
                del self.open[i:]
                return

    def handle_data(self, data):
        self.open[-1].children.append(CONTROL.sub("", data))


def escape(text: str) -> str:
    """As little as Markdown needs, so that the words can still be found with grep."""
    text = re.sub(r"\\(?=[!-/:-@\[-`{-~]|$)", r"\\\\", text)
    text = re.sub(r"[*`\[\]<]", r"\\\g<0>", text)
    text = re.sub(r"(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])", r"\\_", text)
    text = text.replace("~~", r"\~\~").replace("{{", r"\{\{").replace("}}", r"\}\}")
    return re.sub(r"&(?=#?\w+;)", r"\\&", text)


def guard(text: str) -> str:
    """A paragraph whose line starts like a heading, a list, a quote or a rule keeps being a paragraph."""
    def line(l: str) -> str:
        if re.match(r"(#{1,6}|[-+>])(\s|$)|>|(=+|-+)\s*$", l):
            return "\\" + l
        return re.sub(r"^(\d+)([.)])(?=\s|$)", r"\1\\\2", l)
    return "\n".join(line(l) for l in text.split("\n"))


def edges(text: str) -> tuple[str, str, str]:
    core = text.strip(EDGE)
    if not core:
        return text, "", ""
    start = text.index(core[0])
    return text[:start], core, text[start + len(core):]


def wrap(mark: str, text: str) -> str:
    lead, core, trail = edges(text)
    return f"{lead}{mark}{core}{mark}{trail}" if core else text


def tidy(text: str, br: str) -> str:
    text = re.sub(r" *\x02 *", BR, text)
    text = re.sub(r" {2,}", " ", text).strip(EDGE)
    return text.replace(BR, br).replace(SPACE, " ")


def codespan(text: str) -> str:
    lead, core, trail = edges(re.sub(r"\s", " ", text).replace(BR, " "))
    if not core:
        return " " if text else ""
    ticks = "`" * (max((len(r) for r in re.findall(r"`+", core)), default=0) + 1)
    pad = " " if core[0] == "`" or core[-1] == "`" else ""
    return lead + (ticks + pad + core + pad + ticks).replace(" ", SPACE) + trail


def fenced(text: str) -> str:
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    if not lines:
        return ""
    fence = "`" * max(3, max((len(r) for r in re.findall(r"`{3,}", "\n".join(lines))), default=0) + 1)
    return "\n".join([fence, *lines, fence])


def indent(text: str, n: int) -> str:
    first, *rest = text.split("\n")
    return "\n".join([first, *((" " * n + l) if l else "" for l in rest)])


def quote(text: str) -> str:
    return "\n".join("> " + l if l else ">" for l in text.split("\n"))


def join(blocks: list[str], tight: bool = False) -> str:
    """tight: inside a list item or a note, a list or code block follows the text above it without an empty line."""
    out = ""
    for b in blocks:
        out += ("" if not out else "\n" if tight and re.match(r"(?:[-+*] |\d+[.)] |`{3,})", b) else "\n\n") + b
    return out


def url(address: str) -> str:
    address = re.sub(r"\s+", "%20", address.strip())
    for a, b in (("\\", "%5C"), ("(", "%28"), (")", "%29"), ("<", "%3C"), (">", "%3E")):
        address = address.replace(a, b)
    return address


class Converter:
    def __init__(self):
        self.links: list[tuple[str, str, bool]] = []   # (href, title attribute, is a redirect upstream)
        self.heads: list[str | None] = []              # the Markdown text of every heading, in order
        self.ids: dict[str, int] = {}                  # an id upstream gave -> the heading it is under, -1 above the first
        self.bold = self.italic = 0

    def note(self, n: Node) -> None:
        if n.attrs.get("id"):
            self.ids.setdefault(n.attrs["id"], len(self.heads) - 1)

    # text inside a paragraph

    def inline(self, nodes: list) -> str:
        out, last = [], None
        for n in nodes:
            if isinstance(n, str):
                out.append(escape(re.sub(r"\s+", " ", n.replace("\xa0", " "))))
                last = None if n.strip() else last
                continue
            kind = "b" if n.tag in ("b", "strong") else "i" if n.tag in ("i", "em") else None
            piece = self.span(n)
            if kind and kind == last and out and piece:   # <b>a</b><b>b</b> is one bold text
                mark = "**" if kind == "b" else "*"
                if out[-1].endswith(mark) and piece.startswith(mark):
                    out[-1], piece = out[-1][: -len(mark)], piece[len(mark):]
            out.append(piece)
            last = kind if piece else last
        return "".join(out)

    def span(self, n: Node) -> str:
        self.note(n)
        tag = n.tag
        if tag == "a":
            return self.link(n)
        if tag in ("code", "tt", "kbd", "samp", "pre"):
            inner = [c for c in n.children if not (isinstance(c, str) and not c.strip())]
            if len(inner) == 1 and isinstance(inner[0], Node) and inner[0].tag == "a":
                return self.link(inner[0], code=True)
            return codespan(n.text())
        if tag in ("b", "strong"):
            return self.mark("**", n, "bold")
        if tag in ("i", "em", "var", "dfn", "cite"):
            return self.mark("*", n, "italic")
        if tag in ("s", "strike", "del"):
            return wrap("~~", self.inline(n.children))
        if tag == "br":
            return BR
        if tag in ("sup", "sub"):
            lead, core, trail = edges(self.inline(n.children))
            if not core:
                return lead
            if tag == "sup" and core.isdigit():
                return lead + core.translate(SUPER) + trail
            if tag == "sub":
                return lead + core + trail       # a tilde on each side would strike the text through
            if core == "AUR":
                return f"{lead} (AUR){trail}"     # the mark behind the name of a package of the Arch User Repository
            if re.fullmatch(r"[\w+,-]{1,6}", core):
                return f"{lead}^{core}{trail}"    # a power or an ordinal
            return f"{lead or ' '}{core}{trail}"  # a remark set small and high, such as the wiki's "[dead link]": plain text behind what it is about
        if tag == "q":
            return wrap('"', self.inline(n.children))
        if tag in ("img", "meta", "link", "style", "script", "wbr", "input", "button", "hr") or "display:none" in n.style:
            return ""
        return self.inline(n.children)

    def mark(self, mark: str, n: Node, state: str) -> str:
        if getattr(self, state):
            return self.inline(n.children)
        setattr(self, state, 1)
        text = self.inline(n.children)
        setattr(self, state, 0)
        return wrap(mark, text)

    def link(self, n: Node, code: bool = False) -> str:
        text = codespan(n.text()) if code else self.inline(n.children).replace(BR, " ")
        lead, core, trail = edges(text)
        href = n.attrs.get("href", "").strip()
        if not href or not core or "new" in n.classes:
            return text
        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", href):
            href = "https:" + href if href.startswith("//") else href
            if not code and n.text().strip() == href and re.fullmatch(r"[^\s<>()\[\]|]+", href):
                return f"{lead}<{href}>{trail}"
            return f"{lead}[{core}]({url(href)}){trail}"
        if href.startswith("/"):
            return f"{lead}[{core}]({url(SITE + href)}){trail}"
        self.links.append((href, n.attrs.get("title", ""), "mw-redirect" in n.classes))
        return f"{lead}{OPEN}{core}{MID}{len(self.links) - 1}{CLOSE}{trail}"

    # blocks

    def blocks(self, nodes: list) -> list[str]:
        out, run, i, listed = [], [], 0, -1   # listed: how many blocks there were when a list was the last of them

        def flush() -> None:
            text = tidy(self.inline(run), "\\\n")
            run.clear()
            if text:
                out.append(guard(text))

        while i < len(nodes):
            n = nodes[i]
            i += 1
            if isinstance(n, str) or not (n.tag in BLOCK or n.has_block()):
                run.append(n)
                continue
            flush()
            if n.tag == "dl" and listed == len(out) and not any(isinstance(c, Node) and c.tag != "dd" for c in n.children):
                # an indented line right under a list belongs to the last item of that list: "* item" and then ": more" upstream
                more = join(self.definitions(n), tight=True)
                if more:
                    marker = re.findall(r"^(?:[-+*]|\d+[.)]) ", out[-1], re.M)[-1]
                    out[-1] += "\n" + " " * len(marker) + indent(more, len(marker))
                continue
            if n.tag == "pre" and "border-bottom:none" in n.style:   # a code block with its file name or command above it
                j = i
                while j < len(nodes) and isinstance(nodes[j], str) and not nodes[j].strip():
                    j += 1
                if j < len(nodes) and isinstance(nodes[j], Node) and nodes[j].tag == "pre" and "border-top" in nodes[j].style:
                    out.extend(self.titled_code(n, nodes[j]))
                    i = j + 1
                    continue
            made = self.block(n)
            out.extend(made)
            if n.tag in ("ul", "ol") and made:
                listed = len(out)
        flush()
        return out

    def block(self, n: Node) -> list[str]:
        self.note(n)
        tag, classes = n.tag, n.classes
        if "display:none" in n.style:
            return []
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            return self.heading(n)
        if tag == "pre":
            code = fenced(n.text())
            return [code] if code else []
        if tag in ("ul", "ol"):
            return self.list(n)
        if tag == "dl":
            return self.definitions(n)
        if tag == "table":
            return self.table(n)
        if tag == "blockquote":
            inner = join(self.blocks(n.children))
            return [quote(inner)] if inner else []
        if tag == "hr":
            return ["---"]
        if tag == "div":
            if "archwiki-template-box" in classes:
                return [] if "archwiki-template-box-highlight" in classes else self.box(n)   # highlight: a notice for editors
            if "archwiki-template-message" in classes:
                return self.message(n)
            if "archwiki-template-meta-related-articles" in classes:
                parts = self.blocks(n.children)
                if parts and not SPECIAL.match(parts[0]) and "*" not in parts[0]:
                    parts[0] = f"**{parts[0]}**"
                return parts
            if n.attrs.get("id") == "toc" or "toc" in classes:
                return []
            if "archwiki-template-navigation" in classes:   # the subpages of a page, such as the lists of laptops per vendor
                return self.blocks([c for c in n.children if isinstance(c, str) or c.tag != "hr"])
            if "mw-category" in classes:   # the members of a category, upstream under one heading per first letter
                items = Node("ul", {})
                items.children = n.find("li")
                return self.list(items)
        return self.blocks(n.children)

    def heading(self, n: Node) -> list[str]:
        self.heads.append(None)
        at = len(self.heads) - 1
        if n.attrs.get("id"):
            self.ids[n.attrs["id"]] = at
        text = tidy(self.inline(n.children), " ")
        if not text:
            return []
        self.heads[at] = text
        return ["#" * max(2, int(n.tag[1])) + " " + text]

    def titled_code(self, head: Node, body: Node) -> list[str]:
        title, code = head.text().strip(), fenced(body.text())
        if "\n" in title:
            return [b for b in (fenced(title), code) if b]
        name = tidy(codespan(title), " ")
        return [name + "\n" + code if name and code else name or code] if name or code else []

    def list(self, n: Node) -> list[str]:
        ordered = n.tag == "ol"
        try:
            number = int(n.attrs.get("start", "1"))
        except ValueError:
            number = 1
        items = []
        for li in n.children:
            if isinstance(li, str):
                continue
            self.note(li)
            body = join(self.blocks(li.children) if li.tag == "li" else self.block(li), tight=True)
            if not body:
                continue
            marker = f"{number}. " if ordered else "- "
            items.append(marker + indent(body, len(marker)))
            number += 1
        return ["\n".join(items)] if items else []

    def definitions(self, n: Node) -> list[str]:
        """A term with its explanation becomes a list item; a lone term is a bold line; a lone explanation was only indented."""
        out, items = [], []
        kids = [c for c in n.children if isinstance(c, Node)]

        def flush() -> None:
            if items:
                out.append("\n".join(items))
                items.clear()

        i = 0
        while i < len(kids):
            c = kids[i]
            i += 1
            if c.tag == "dt":
                self.note(c)
                self.bold += 1
                term = tidy(self.inline(c.children), " ")
                self.bold -= 1
                parts = []
                while i < len(kids) and kids[i].tag == "dd":
                    self.note(kids[i])
                    parts.extend(self.blocks(kids[i].children))
                    i += 1
                term = f"**{term}**" if term else ""
                if not parts:
                    flush()
                    out.extend([term] if term else [])
                elif len(parts) == 1 and "\n" not in parts[0] and not SPECIAL.match(parts[0]):
                    items.append("- " + (f"{term}: " if term else "") + parts[0])
                else:
                    items.append("- " + indent(join(([term] if term else []) + parts, tight=True), 2))
            else:
                flush()
                out.extend(self.blocks(c.children) if c.tag == "dd" else self.block(c))
        flush()
        return out

    def box(self, n: Node) -> list[str]:
        """A note, tip or warning."""
        kids = list(n.children)
        label = next((c for c in kids if isinstance(c, Node) and c.tag == "strong"), None)
        if label is not None:
            kids.remove(label)
        name = (label.text().strip() if label is not None else "") or "Note"
        parts = self.blocks(kids)
        if not parts:
            return []
        if SPECIAL.match(parts[0]):
            parts.insert(0, f"**{name}:**")
        else:
            parts[0] = f"**{name}:** {parts[0]}"
        return [quote(join(parts, tight=True))]

    def message(self, n: Node) -> list[str]:
        """The status of an article: out of date, disputed, to be merged. Notices that are only about the wiki's style are left out."""
        if re.search(r"Laptop page guidelines|style improvements|needs to be translated|bad translation", re.sub(r"\s+", " ", n.text())[:160]):
            return []
        parts = self.blocks(n.children)
        if not parts:
            return []
        return [quote(" ".join(parts) if all("\n" not in p and not SPECIAL.match(p) for p in parts) else join(parts, tight=True))]

    # tables

    def cell(self, c: Node) -> tuple[str | None, str, bool]:
        """(the text for a pipe table or None when it doesn't fit in one, the same as blocks, is a header cell)"""
        self.note(c)
        parts = self.blocks(c.children)
        flat, simple = [], True
        for p in parts:
            if p.startswith("```"):
                lines = p.split("\n")[1:-1]
                simple = simple and len(lines) <= MAX_CODE_LINES_IN_CELL
                flat.append("<br>".join(tidy(codespan(l), " ") for l in lines if l.strip()))
            elif p.startswith("|") or p.startswith("#"):
                simple = False
            else:
                flat.append(re.sub(r"\\?\n", "<br>", p))
        return ("<br>".join(flat).replace("|", "\\|") if simple else None), join(parts, tight=True), c.tag == "th"

    def table(self, n: Node) -> list[str]:
        if n.attrs.get("id") == "wiki-scripts-toc-table":
            return self.outline(n)
        rows, captions = [], []
        for c in n.children:
            if isinstance(c, Node):
                if c.tag == "caption":
                    text = tidy(self.inline(c.children), " ")
                    captions.append((f"**{text}**" if "*" not in text else text, "caption-side:bottom" in c.style))
                rows += [c] if c.tag == "tr" else [r for r in c.children if isinstance(r, Node) and r.tag == "tr"] if c.tag in ("thead", "tbody", "tfoot") else []
        grid, held = [], {}   # held: column -> (cell, rows it still covers)
        for tr in rows:
            self.note(tr)
            row, col = [], 0

            def carry() -> None:
                nonlocal col
                while col in held:
                    cell, left = held[col]
                    row.append(cell)
                    if left > 1:
                        held[col] = (cell, left - 1)
                    else:
                        del held[col]
                    col += 1

            cells = [c for c in tr.children if isinstance(c, Node) and c.tag in ("td", "th")]
            heading_row = bool(cells) and all(c.tag == "th" for c in cells)
            for c in cells:
                carry()
                cell = self.cell(c)
                wide, high = (min(max(int(c.attrs.get(k, "1")) if c.attrs.get(k, "1").isdigit() else 1, 1), 200) for k in ("colspan", "rowspan"))
                for k in range(wide):
                    piece = cell if k == 0 or (heading_row and wide < 40 and len(cells) > 1) else ("", "", cell[2])
                    row.append(piece)
                    if high > 1:
                        held[col] = (piece, high - 1)
                    col += 1
            carry()
            if row:
                grid.append((row, heading_row))
        if not grid:
            return [c[0] for c in captions]
        width = max(len(r) for r, _ in grid)
        for r, _ in grid:
            r.extend([("", "", False)] * (width - len(r)))
        head = grid[0][0] if grid[0][1] and len(grid) > 1 else None
        body = grid[1:] if head else grid
        if all(c[0] is not None for r, _ in grid for c in r):
            def line(r, bold: bool) -> str:
                return "| " + " | ".join(f"**{c[0]}**" if bold and c[2] and c[0] and "*" not in c[0] and "<br>" not in c[0] else c[0] for c in r) + " |"
            lines = [line(head, False) if head else "|" + "  |" * width, "|" + "---|" * width] + [line(r, True) for r, _ in body]
            out = ["\n".join(lines)]
        else:   # a table with long code or a table inside it: one list item per row, one line or block per cell
            labels = [c[1].replace("\n", " ") for c in head] if head else [""] * width
            items = []
            for r, _ in body:
                fields = []
                for label, c in zip(labels, r):
                    if c[1]:
                        label = f"**{label}:**" if label else ""
                        own_line = "\n" in c[1] or SPECIAL.match(c[1])
                        fields.append((label + ("\n" if own_line else " ") + c[1]) if label else c[1])
                if fields:
                    items.append("- " + indent(fields[0] + "".join("\n- " + indent(f, 2) for f in fields[1:]), 2))
            out = ["\n".join(items)] if items else []
        return [c[0] for c in captions if not c[1]] + out + [c[0] for c in captions if c[1]]

    def outline(self, n: Node) -> list[str]:
        """The table of contents of the wiki: one row per category, indented with a margin."""
        lines = []
        for td in n.find("td"):
            margin = re.search(r"margin-left:([\d.]+)em", "".join(c.style for c in td.children if isinstance(c, Node)))
            text = tidy(self.inline(td.children), " ")
            if text:
                lines.append("  " * round(float(margin[1]) / 1.6 if margin else 0) + "- " + guard(text))
        return ["\n".join(lines)] if lines else []


def convert(html_text: str) -> dict:
    """html_text: what is inside the content element of the page."""
    tree = Tree()
    tree.feed(html_text)
    tree.close()
    c = Converter()
    text = join(c.blocks(tree.root.children))
    return {"markdown": text, "links": c.links, "heads": c.heads, "ids": c.ids}


def content(page: str) -> str:
    start, end = page.find('<div id="mw-content-text"'), page.find('<div id="catlinks"')
    return page[start : end if end > start else len(page)] if start >= 0 else ""


if __name__ == "__main__":   # for trying it on one file of the package
    result = convert(content(open(sys.argv[1], encoding="utf-8").read()))
    sys.stdout.write(re.sub(r"\x05([^\x05\x06]*)\x06(\d+)\x04", lambda m: f"[{m[1]}](-> {result['links'][int(m[2])][0]})", result["markdown"]) + "\n")
