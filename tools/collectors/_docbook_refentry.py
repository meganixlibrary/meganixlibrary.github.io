"""DocBook manual pages (refentry) to Markdown.

What it does to a page: XInclude is worked in (shared snippets, example files), the entities that the build of the
project fills in get their value, and the elements become Markdown. A section title and the term of an option or
directive become a heading, so that every setting has its own anchor and can be found by its name.
"""
from __future__ import annotations

import copy
import re
import urllib.parse
import xml.etree.ElementTree as ET
from collections import Counter
from collections.abc import Callable
from pathlib import Path

XI = "{http://www.w3.org/2001/XInclude}include"
CODE = {"literal", "filename", "command", "option", "varname", "constant", "function", "parameter", "type", "structname",
        "structfield", "classname", "interfacename", "token", "uri", "property", "method", "interface", "envar", "systemitem",
        "code", "userinput", "computeroutput", "errorcode", "errorname", "symbol", "markup", "sgmltag"}
VERBATIM = {"programlisting", "literallayout", "screen", "synopsis"}
NOTES = {"note": "Note", "warning": "Warning", "caution": "Caution", "important": "Important", "tip": "Tip"}
BLOCKS = VERBATIM | set(NOTES) | {"para", "simpara", "formalpara", "itemizedlist", "orderedlist", "variablelist", "table",
                                    "informaltable", "example", "informalexample", "cmdsynopsis", "funcsynopsis", "refsect1",
                                    "refsect2", "refsect3", "refsection", "blockquote", "title"}
LANGUAGES = {".c": "c", ".h": "c", ".sh": "sh", ".py": "python", ".json": "json", ".xml": "xml"}


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def esc(text: str) -> str:
    """Plain text as Markdown. Only what could be read as markup gets a backslash, so that names stay searchable."""
    text = re.sub(r"([\\`*<])", r"\\\1", text)
    text = re.sub(r"(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])", r"\\_", text)
    text = re.sub(r"\](?=[(\[:])", r"\\]", text)
    return re.sub(r"&(?=#?[A-Za-z0-9]+;)", "&amp;", text)


def code(text: str) -> str:
    text = norm(text)
    if not text:
        return ""
    fence = "`" * (max((len(m) for m in re.findall(r"`+", text)), default=0) + 1)
    pad = " " if text[0] == "`" or text[-1] == "`" else ""
    return f"{fence}{pad}{text}{pad}{fence}"


def fenced(text: str, language: str = "") -> str:
    lines = text.expandtabs(8).split("\n")
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    text = "\n".join(l.rstrip() for l in lines)
    fence = "`" * max(3, max((len(m) for m in re.findall(r"`+", text)), default=0) + 1)
    return f"{fence}{language}\n{text}\n{fence}"


def indent(block: str, by: int) -> str:
    return "\n".join(" " * by + l if l else l for l in block.split("\n"))


def first_line(text: str) -> str:
    """A paragraph that would start like a heading, a list or a quote gets a backslash."""
    return re.sub(r"^(#{1,6}(?=\s|$)|>|[-+](?=\s)|\d+(?=[.)]\s))", r"\\\1", text)


def quote_anchor(text: str) -> str:
    return urllib.parse.quote(text, safe="=-._~:@/$,;+!*'()?")


class Folder:
    """The XML files of one folder, each parsed once, with the entities filled in."""

    def __init__(self, path: Path, entities: dict[str, str]):
        self.path, self.trees, self.by_id = path.resolve(), {}, {}
        self.missing: set[str] = set()   # included files that aren't there: upstream makes them when it builds
        value = lambda v: "".join(f"&#{ord(c)};" if c in '&<%"' else c for c in v)
        self.doctype = "<!DOCTYPE x [" + "".join(f'<!ENTITY {k} "{value(v)}">' for k, v in sorted(entities.items())) + "]>"

    def file(self, name: str) -> Path:
        f = (self.path / name).resolve()
        if self.path not in f.parents:
            raise ValueError(f"{name}: outside the folder")
        return f

    def raw(self, name: str) -> ET.Element:
        if name not in self.trees:
            text = self.file(name).read_text(encoding="utf-8")
            text = re.sub(r"^\s*<\?xml[^>]*\?>", "", text)
            text = re.sub(r"<!DOCTYPE[^\[>]*(?:\[.*?\]\s*)?>", "", text, count=1, flags=re.S)
            self.trees[name] = ET.fromstring(self.doctype + text)
            self.by_id[name] = {e.get("id"): e for e in self.trees[name].iter() if e.get("id")}
        return self.trees[name]

    def page(self, name: str) -> tuple[ET.Element, list[str]]:
        """A file with everything it includes worked in, and the names of the files that came in as text."""
        root, texts = copy.deepcopy(self.raw(name)), []
        self._resolve(root, name, texts, 0)
        return root, texts

    def _resolve(self, el: ET.Element, here: str, texts: list[str], depth: int) -> None:
        for child in list(el):
            if child.tag != XI:
                self._resolve(child, here, texts, depth)
                continue
            new = self._fetch(child, here, texts, depth, el)
            at, tail = list(el).index(child), child.tail or ""
            el.remove(child)
            if isinstance(new, str):
                new, tail = [], new + tail
            for k, n in enumerate(new):
                el.insert(at + k, n)
            if new:
                new[-1].tail = (new[-1].tail or "") + tail
            elif at:
                el[at - 1].tail = (el[at - 1].tail or "") + tail
            else:
                el.text = (el.text or "") + tail

    def _fetch(self, inc: ET.Element, here: str, texts: list[str], depth: int, parent: ET.Element) -> str | list[ET.Element]:
        href, pointer = inc.get("href") or here, inc.get("xpointer")   # without href it's a part of the same file
        if depth > 20:
            raise ValueError(f"{href}: includes itself")
        if not self.file(href).is_file():
            self.missing.add(href)
            gap = " [a list that upstream's build generates, not in this copy] "
            if parent.tag != "tgroup":
                return gap
            body = ET.Element("tbody")
            ET.SubElement(ET.SubElement(body, "row"), "entry").text = gap
            return [body]
        if inc.get("parse") == "text":
            texts.append(href)
            if lang := LANGUAGES.get(Path(href).suffix):
                parent.set("language", lang)
            return self.file(href).read_text(encoding="utf-8")
        root = self.raw(href)
        if not pointer:
            found = [root]
        elif m := re.fullmatch(r"xpointer\((.*)\)", pointer):
            path, last = m[1], "[position() < last()]"
            found = root.findall("." + path.removesuffix(last) if path.startswith("//") else path.removesuffix(last))
            found = found[:-1] if path.endswith(last) else found
        else:
            found = [self.by_id[href][pointer]]
        out = []
        for f in found:
            c = copy.deepcopy(f)
            c.tail = None
            self._resolve(c, href, texts, depth + 1)
            out.append(c)
        return out


def flat(el: ET.Element) -> str:
    """The text of an element as someone would type it: what goes into code."""
    out = [el.text or ""]
    for c in el:
        if c.tag == "optional":
            out.append(f"[{flat(c)}]")
        elif c.tag in ("arg", "group"):
            out.append(synopsis_part(c))
        elif c.tag == "citerefentry":
            out.append(f"{flat(c.find('refentrytitle'))}({flat(c.find('manvolnum'))})")
        elif c.tag != "footnote":
            out.append(flat(c))
        out.append(c.tail or "")
    return "".join(out)


def synopsis_part(el: ET.Element, in_group: bool = False) -> str:
    """An argument or a group of a command line, in the usual notation: [optional], {required}, a | b, repeated..."""
    if el.tag == "group":
        inner = " | ".join(synopsis_part(c, True) for c in el)
    else:
        parts = [el.text or ""]
        for c in el:
            parts += [synopsis_part(c) if c.tag in ("arg", "group") else flat(c), c.tail or ""]
        inner = norm("".join(parts))
    if el.get("rep") == "repeat":
        inner += "..."
    choice = "plain" if in_group and el.tag == "arg" else el.get("choice", "opt")
    return {"opt": f"[{inner}]", "req": f"{{{inner}}}"}.get(choice, inner)


class Page:
    """One refentry as Markdown. link(title, volume, project, url) gives the target of a reference to a manual page, or None."""

    def __init__(self, root: ET.Element, link: Callable[[str, str, str, str], str | None]):
        self.root, self.link = root, link
        self.examples = self.tables = self.footnotes = 0
        self.pending: list[list[str]] = []          # footnotes that wait for the end of their paragraph
        self.ids: list[str] = []                    # upstream's anchor of every heading, in order
        self.seen: Counter[str] = Counter()
        self.unknown: Counter[str] = Counter()
        meta = root.find("refmeta")
        self.name, self.volume = norm(flat(meta.find("refentrytitle"))), norm(flat(meta.find("manvolnum")))
        self.names = [norm(flat(n)) for n in root.findall("refnamediv/refname")]
        purpose = root.find("refnamediv/refpurpose")
        self.purpose = norm(flat(purpose)) if purpose is not None else ""

    # the text inside a paragraph

    def inline(self, el: ET.Element) -> str:
        out = [esc(el.text or "")]
        for c in el:
            out += [self.inline_element(c), esc(c.tail or "")]
        return "".join(out)

    def inline_element(self, el: ET.Element) -> str:
        tag = el.tag
        if tag in CODE:
            return code(flat(el))
        if tag in ("arg", "group"):
            return code(synopsis_part(el))
        if tag == "replaceable":
            return f"*{code(flat(el))}*" if norm(flat(el)) else ""
        if tag in ("emphasis", "firstterm"):
            inner, mark = norm(self.inline(el)), "**" if el.get("role") in ("bold", "strong") else "*"
            return f"{mark}{inner}{mark}" if inner else ""
        if tag == "citerefentry":
            title, volume = norm(flat(el.find("refentrytitle"))), norm(flat(el.find("manvolnum")))
            target = self.link(title, volume, el.get("project", ""), el.find("refentrytitle").get("url", ""))
            text = f"{title}({volume})"
            return f"[{esc(text)}]({target})" if target else esc(text)
        if tag == "ulink":
            url, text = el.get("url", "").strip().replace(" ", "%20"), norm(self.inline(el))
            return f"[{text}]({url})" if text and text != esc(url) else f"<{url}>"
        if tag == "footnote":
            self.footnotes += 1
            blocks = self.children(el, 6, False)
            self.pending.append([f"[{self.footnotes}] {blocks[0]}" if blocks else f"[{self.footnotes}]", *blocks[1:]])
            return f"[{self.footnotes}]"
        if tag == "keycombo":
            return "+".join(self.inline_element(c) for c in el)
        if tag == "keycap":
            return f"**{norm(self.inline(el))}**"
        if tag == "quote":
            return f"“{self.inline(el)}”"
        if tag == "optional":
            return f"[{self.inline(el)}\\]" if el.tail and el.tail[:1] in "([:" else f"[{self.inline(el)}]"
        if tag == "simplelist":
            return ", ".join(norm(self.inline(m)) for m in el.findall("member"))
        if tag in VERBATIM:
            return code(flat(el))
        if tag not in ("acronym", "inlineequation", "mathphrase", "productname", "phrase", "member", "term", "application", "abbrev", "trademark", "email"):
            self.unknown[tag] += 1
        return self.inline(el)

    def term(self, el: ET.Element) -> str:
        """An option with its argument is one piece of code, so that it can be searched as it is typed."""
        typed = all(c.tag in CODE or c.tag in ("replaceable", "optional", "arg", "group") for c in el) and len(el) and all(
            not re.search(r"[A-Za-z]{2}", t or "") for t in [el.text, *(c.tail for c in el)])
        return code(flat(el)) if typed else norm(self.inline(el))

    # blocks

    def mixed(self, el: ET.Element, level: int, top: bool) -> list[str]:
        """Text with blocks in between, as DocBook allows inside a paragraph, a list item and a table cell."""
        out, run = [], [esc(el.text or "")]

        def flush() -> None:
            text = norm("".join(run))
            run.clear()
            if text:
                out.append(first_line(text))
            for note in self.pending:
                out.extend(note)
            self.pending.clear()

        for c in el:
            if c.tag in BLOCKS or (c.tag == "simplelist" and c.get("type") != "inline" and not norm("".join(run))):
                flush()
                out += self.block(c, level, top)
            else:
                run.append(self.inline_element(c))
            run.append(esc(c.tail or ""))
        flush()
        return out

    def children(self, el: ET.Element, level: int, top: bool) -> list[str]:
        return self.mixed(el, level, top)

    def heading(self, level: int, text: str, anchor: str, key: str) -> str:
        count = self.seen[key]
        self.seen[key] += 1
        self.ids.append(quote_anchor(norm(anchor) + (str(count) if count else "")))
        return "#" * min(level, 6) + " " + re.sub(r"#+$", lambda m: "\\" + m[0], text)

    def block(self, el: ET.Element, level: int, top: bool) -> list[str]:
        tag = el.tag
        if tag in ("para", "simpara", "formalpara", "blockquote", "informalexample"):
            return self.mixed(el, level, top)
        if tag in ("refsect1", "refsect2", "refsect3", "refsection"):
            return self.section(el, {"refsect1": 2, "refsect2": 3, "refsect3": 4}.get(tag, level))
        if tag in VERBATIM:
            return [fenced(flat(el), el.get("language", ""))]
        if tag == "variablelist":
            return self.variablelist(el, level, top)
        if tag in ("itemizedlist", "orderedlist"):
            items = [self.mixed(i, level, False) for i in el.findall("listitem")]
            marks = [f"{n}. " if tag == "orderedlist" else "- " for n in range(1, len(items) + 1)]
            return self.title(el) + [self.list(marks, items)]
        if tag == "simplelist":
            return [self.list(["- "] * len(el), [[norm(self.inline(m))] for m in el.findall("member")])]
        if tag in ("table", "informaltable"):
            return self.table(el)
        if tag == "example":
            self.examples += 1
            title = el.find("title")
            name = f"Example {self.examples}. {norm(self.inline(title))}" if title is not None else f"Example {self.examples}"
            return [f"**{name.rstrip('. ')}**", *self.mixed(self.without_title(el), level, False)]
        if tag in NOTES:
            blocks = self.title(el) + self.mixed(self.without_title(el), level, False)
            if blocks and not blocks[0].startswith(("```", "- ", "|", "1. ")):
                blocks[0] = f"**{NOTES[tag]}:** {blocks[0]}"
            else:
                blocks.insert(0, f"**{NOTES[tag]}:**")
            return ["\n>\n".join("\n".join("> " + l if l else ">" for l in b.split("\n")) for b in blocks)]
        if tag == "cmdsynopsis":
            parts = [synopsis_part(c) if c.tag in ("arg", "group") else flat(c) for c in el]
            return [code(" ".join(parts))]
        if tag == "funcsynopsis":
            return [self.functions(el)]
        if tag == "title":
            text = norm(self.inline(el))
            return [f"**{text}**"] if text else []
        self.unknown[tag] += 1
        return self.mixed(el, level, top)

    def without_title(self, el: ET.Element) -> ET.Element:
        new = copy.copy(el)
        for t in new.findall("title"):
            new.remove(t)   # its tail is only white space
        return new

    def title(self, el: ET.Element) -> list[str]:
        t = el.find("title")
        text = norm(self.inline(t)) if t is not None else ""
        return [f"**{text}**"] if text else []

    def list(self, marks: list[str], items: list[list[str]]) -> str:
        loose = any(len(i) != 1 or "\n" in i[0] for i in items)
        out = []
        for mark, blocks in zip(marks, items):
            blocks = blocks or [""]
            out.append(mark + indent("\n\n".join(blocks), len(mark)).lstrip(" "))
        return ("\n\n" if loose else "\n").join(out)

    def section(self, el: ET.Element, level: int) -> list[str]:
        out, t = [], el.find("title")
        text = norm(self.inline(t)) if t is not None else ""
        if text:
            shown = "".join(f'"{flat(c)}"' if c.tag == "literal" else flat(c) for c in t)
            out.append(self.heading(level, text, (t.text or "") + shown + "".join(c.tail or "" for c in t) if len(t) > 1 else self.anchor_text(t), flat(t)))
        return out + self.mixed(self.without_title(el), level + 1, True)

    def anchor_text(self, t: ET.Element) -> str:
        out = [t.text or ""]
        for c in t:
            out += [f'"{flat(c)}"' if c.tag == "literal" else flat(c), c.tail or ""]
        return "".join(out)

    def variablelist(self, el: ET.Element, level: int, top: bool) -> list[str]:
        out, marks, items = self.title(el), [], []
        for entry in el.findall("varlistentry"):
            terms = [t for t in entry.findall("term") if norm(flat(t))]
            name = ", ".join(self.term(t) for t in terms)
            item = entry.find("listitem")
            if top and name:
                out.append(self.heading(level, name, flat(terms[0]), flat(terms[0])))
                out += self.mixed(item, level, False) if item is not None else []
            else:
                if terms:
                    self.seen[flat(terms[0])] += 1
                marks.append("- ")
                items.append(([name] if name else []) + (self.mixed(item, level, False) if item is not None else []))
        if items:
            out.append(self.list(marks, items))
        return out

    def table(self, el: ET.Element) -> list[str]:
        out = []
        if (t := el.find("title")) is not None and norm(flat(t)):
            self.tables += 1
            out.append(f"**Table {self.tables}. {norm(self.inline(t))}**")
        for group in el.findall("tgroup"):
            names = [c.get("colname") for c in group.findall("colspec")]
            head = group.findall("thead/row")
            rows, waiting = [], {}
            for row in head + group.findall("tbody/row") + group.findall("tfoot/row"):
                cells: list[str] = []

                def carry() -> None:
                    while len(cells) in waiting:
                        left, text = waiting[len(cells)]
                        if left > 1:
                            waiting[len(cells)] = (left - 1, text)
                        else:
                            del waiting[len(cells)]
                        cells.append(text)

                for entry in row.findall("entry"):
                    carry()
                    text = self.cell(entry)
                    first, last = entry.get("namest"), entry.get("nameend")
                    span = names.index(last) - names.index(first) + 1 if first in names and last in names else 1
                    if first in names:
                        while len(cells) < names.index(first):
                            cells.append("")
                    for k in range(max(span, 1)):
                        if more := int(entry.get("morerows", "0")):
                            waiting[len(cells)] = (more, text if k == 0 else "")
                        cells.append(text if k == 0 else "")
                carry()
                rows.append(cells)
            if not rows:
                continue
            width = max(map(len, rows))
            rows = [r + [""] * (width - len(r)) for r in rows]
            if not head:
                rows.insert(0, [""] * width)
            lines = ["| " + " | ".join(r) + " |" for r in rows]
            lines.insert(1, "|" + " --- |" * width)
            out.append("\n".join(lines))
        return out

    def cell(self, el: ET.Element) -> str:
        blocks = []
        for b in self.mixed(el, 6, False):
            if b.startswith("```"):
                b = " ".join(code(l) for l in b.split("\n")[1:-1] if l.strip())
            blocks.append(re.sub(r"\s*\n\s*", " ", b))
        return re.sub(r"(?<!\\)\|", r"\\|", " ".join(blocks))

    def functions(self, el: ET.Element) -> str:
        lines = []
        for c in el:
            if c.tag == "funcsynopsisinfo":
                text = "\n".join(l.rstrip() for l in flat(c).expandtabs(8).split("\n"))
                lines.append(text.strip("\n"))
            elif c.tag == "funcprototype":
                name = norm(flat(c.find("funcdef")))
                params = [norm(flat(p)) for p in c.findall("paramdef")] or ["void"]
                one = f"{name}({', '.join(params)});"
                lines.append(one if len(one) <= 100 else f"{name}(\n    " + ",\n    ".join(params) + ");")
        return fenced("\n\n".join(l for l in lines if l), "c")

    def markdown(self) -> str:
        """The page without its level 1 heading: name and purpose, synopsis, sections."""
        out = [f"{esc(', '.join(self.names))} — {norm(self.inline(self.root.find('refnamediv/refpurpose')))}"]
        for el in self.root:
            if el.tag == "refsynopsisdiv":
                out += self.mixed(self.without_title(el), 2, False)
            elif el.tag in ("refsect1", "refsection"):
                out += self.section(el, 2)
            elif el.tag not in ("refentryinfo", "refmeta", "refnamediv", "info"):
                self.unknown[el.tag] += 1
        for note in self.pending:
            out.extend(note)
        self.pending.clear()
        return "\n\n".join(b for b in out if b.strip()) + "\n"
