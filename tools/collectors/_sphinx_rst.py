"""reStructuredText as Sphinx reads it, to Markdown.

pandoc reads reStructuredText but doesn't know Sphinx. So what only Sphinx knows is worked out here: before pandoc the
directives (include, toctree, only, figures and the like), and after it, on pandoc's syntax tree, the roles
(:ref:, :doc: and the like) and the links between the documents.
"""
from __future__ import annotations

import posixpath
import re
import sys
import unicodedata
from collections.abc import Callable
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import slug  # noqa: E402
from _pandoc_ast import NO_ATTR, anchors, el, links_in_long_page, markdown, read, single_title, text_of, title_of, tree, walk, words  # noqa: E402

DIRECTIVE = re.compile(r"^( *)\.\. +([A-Za-z][\w:+.-]*)::(?:[ \t]+(.*?))?\s*$")
ADORNMENT = re.compile(r"([!-/:-@\[-`{-~])\1+\s*")   # two signs are enough under a title of two letters
TARGET = re.compile(r"^\s*\.\. _(`?)([^`:\n][^:\n]*?)\1:(?:\s|$)")
NOTE = re.compile(r"^\s*\.\. \[(\d+|#[\w.-]*|\*|[A-Za-z][\w.-]*)\](?:\s|$)")
LITERAL = ("code-block", "code", "sourcecode", "raw", "math", "productionlist", "graphviz", "kernel-render", "toctree", "highlight")
NAMED = re.compile(r"``.*?``|(?<![\w:`])`((?:[^`<\n]|\n(?!\s*\n))+?)\s*<(?:[^`>\n]|\n(?!\s*\n))*>`_(?!_)|(?<![\w\]])\[(?:\d+|#[\w.-]*|\*|[A-Za-z][\w.-]*)\]_(?![\w_])|(?<!\w)_`([^`\n]+)`", re.S)
META = re.compile(r"\A((?:(?:\.\.(?: (?!_|\[|\||[A-Za-z][\w:+.-]*::)[^\n]*)?\n(?:[ \t]+\S[^\n]*\n)*)|[ \t]*\n)*)(?::[\w-]+:[^\n]*\n(?:[ \t]+\S[^\n]*\n)*)+")
LABEL = re.compile(r"^\.\. _(`?)([^`:\n][^:\n]*?)\1:\s*$")
ADMONITIONS = ("note", "warning", "caution", "important", "tip", "hint", "attention", "danger", "error", "admonition")
OBJECTS = ("option", "cmdoption", "describe", "object", "envvar", "confval", "function", "data", "class", "method", "attribute")
DROPPED = ("contents", "tabularcolumns", "highlight", "index", "sectionauthor", "codeauthor", "default-domain", "module",
           "currentmodule", "program", "c:namespace", "c:namespace-push", "c:namespace-pop", "meta", "title", "cssclass",
           "rst-class", "class", "sidebar", "default-role")
ISONUM = {"copy": "©", "reg": "®", "trade": "™", "deg": "°", "plusmn": "±", "micro": "µ", "times": "×", "divide": "÷", "sect": "§",
          "para": "¶", "frac12": "½", "frac14": "¼", "frac34": "¾", "sup1": "¹", "sup2": "²", "sup3": "³", "middot": "·",
          "laquo": "«", "raquo": "»", "pound": "£", "yen": "¥", "cent": "¢", "nbsp": " ", "mdash": "—", "ndash": "–", "hellip": "…"}
VERSIONS = {"versionadded": "Added in version", "versionchanged": "Changed in version", "deprecated": "Deprecated since version",
            "versionremoved": "Removed in version"}


def sphinx_id(title: str) -> str:
    """The anchor that Sphinx gives to a section with this title."""
    text = unicodedata.normalize("NFKD", title.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"^[-0-9]+|-+$", "", re.sub(r"[^a-z0-9]+", "-", text))


def plain_title(title: str) -> str:
    """A section title without its inline markup."""
    title = re.sub(r":[\w:+.-]+:`([^`]*)`", r"\1", title)
    title = re.sub(r"``(.+?)``|`([^`<]+?)\s*(?:<[^>]*>)?`_*|\*\*(.+?)\*\*|\*(.+?)\*", lambda m: next(g for g in m.groups() if g is not None), title)
    return re.sub(r"\\(.)", r"\1", title).strip()


def sections(text: str) -> list[tuple[int, str]]:
    """(line, title) of every section title."""
    lines, out = text.split("\n"), []
    for i in range(len(lines) - 1):
        title, under = lines[i], lines[i + 1]
        if (title.strip() and ADORNMENT.fullmatch(under) and not ADORNMENT.fullmatch(title) and len(under.rstrip()) >= len(title.rstrip())
                and (not title[0].isspace() or (i and ADORNMENT.fullmatch(lines[i - 1])))
                and (i == 0 or not lines[i - 1].strip() or ADORNMENT.fullmatch(lines[i - 1]) or LABEL.match(lines[i - 1]))):
            out.append((i, title.strip()))
    return out


def docutils_ids(text: str) -> list[tuple[str, str]]:
    """(the anchor a section title would get by itself, the anchor it has) of every section, in the order of the text.
    docutils gives one anchor to every name in a document: to a section, a label, a link that carries its address, a
    footnote. A name that is taken, or that has no letters, gets a number instead: id1, id2 and so on."""
    lines = text.split("\n")
    titles = dict(sections(text))
    used: set[str] = set()
    count = 0

    def number() -> str:
        nonlocal count
        while True:
            count += 1
            if f"id{count}" not in used:
                used.add(f"id{count}")
                return f"id{count}"

    def take(name: str) -> str:
        base = sphinx_id(" ".join(name.split()))
        if base and base not in used:
            used.add(base)
            return base
        return number()

    def inline(piece: str) -> None:
        for m in NAMED.finditer(piece):
            if m[0].startswith("``"):
                continue
            if m[1] is not None or m[2] is not None:
                take(m[1] if m[1] is not None else m[2])
            else:
                number()   # a reference to a footnote

    out, waiting, i = [], [], 0

    def flush() -> None:
        inline("\n".join(waiting))
        waiting.clear()

    while i < len(lines):
        line = lines[i]
        indent = len(line) - len(line.lstrip())
        directive = DIRECTIVE.match(line)
        skip = False
        if i in titles:
            waiting.append(line)
            flush()
            out.append((sphinx_id(plain_title(titles[i])), take(plain_title(titles[i]))))
            i += 2
            continue
        if not line.strip():
            flush()
        elif directive:
            flush()
            skip = directive[2].lower() in LITERAL
            if not skip:
                waiting.append(directive[3] or "")
        elif m := TARGET.match(line):
            flush()
            if m[2].strip("_"):
                take(m[2])
        elif m := NOTE.match(line):
            flush()
            label = m[1]
            take(label.lstrip("#")) if label.lstrip("#*") and not label.isdigit() else number()
            waiting.append(line[m.end():])
        elif re.match(r"\s*\.\.(\s|$)", line) and not re.match(r"\s*\.\. \|", line):
            flush()
            skip = True   # a comment
        else:
            waiting.append(line)
            skip = line.rstrip().endswith("::")
            if skip:
                flush()
        i += 1
        if skip:
            while i < len(lines) and (not lines[i].strip() or len(lines[i]) - len(lines[i].lstrip()) > indent):
                i += 1
    flush()
    return out


def dedent(lines: list[str]) -> list[str]:
    by = min((len(l) - len(l.lstrip()) for l in lines if l.strip()), default=0)
    return [l[by:] for l in lines]


def only(expression: str) -> bool:
    """A condition of ".. only::", with and, or, not and brackets: this is the HTML form of the documentation, nothing else."""
    tokens = re.findall(r"\(|\)|\w+", expression)

    def value(i: int) -> tuple[bool, int]:   # or
        left, i = both(i)
        while i < len(tokens) and tokens[i] == "or":
            right, i = both(i + 1)
            left = left or right
        return left, i

    def both(i: int) -> tuple[bool, int]:    # and
        left, i = one(i)
        while i < len(tokens) and tokens[i] == "and":
            right, i = one(i + 1)
            left = left and right
        return left, i

    def one(i: int) -> tuple[bool, int]:
        if i >= len(tokens):
            return True, i
        if tokens[i] == "not":
            v, i = one(i + 1)
            return not v, i
        if tokens[i] == "(":
            v, i = value(i + 1)
            return v, i + 1
        return tokens[i] == "html", i + 1

    return value(0)[0]


def as_docutils(x: object) -> None:
    """Where pandoc reads reStructuredText in another way than docutils, which upstream uses: _word_ is plain text and no
    target, word_ without a target stays as it is, and a literal may end with a backtick."""
    if isinstance(x, dict):
        as_docutils(x.get("c"))
    elif isinstance(x, list):
        for v in x:
            as_docutils(v)
        i = 0
        while i < len(x):
            a, b = x[i], x[i + 1] if i + 1 < len(x) else None
            kind = a.get("t") if isinstance(a, dict) else None
            after = b["c"] if isinstance(b, dict) and b.get("t") == "Str" else ""
            if kind == "Span" and a["c"][0][0] and not a["c"][0][1] and re.match(r"\W?_", after):
                x[i : i + 1] = [el("Str", "_"), *a["c"][1]]
            elif kind == "Link" and not a["c"][2][0]:
                x[i : i + 1] = [*a["c"][1], *([el("Str", "_")] if len(a["c"][1]) == 1 else [])]
            elif kind == "Code" and not a["c"][0][1] and after.startswith("`"):
                ticks = len(after) - len(after.lstrip("`"))
                a["c"][1] += "`" * ticks
                b["c"] = after[ticks:]
            i += 1


class Sphinx:
    """A folder of documents. root is where Sphinx starts (the folder with conf.py); an include may reach up to top."""

    def __init__(self, root: Path, top: Path | None = None):
        self.root, self.top = root.resolve(), (top or root).resolve()
        self.pages: dict[str, Path] = {}                 # document name, as Sphinx has it: the path without .rst
        self.titles: dict[str, str] = {}
        self.labels: dict[str, tuple[str, str]] = {}     # label -> (document, title of the section, "" for the document itself)
        self.included: dict[str, list[Path]] = {}        # document -> files that came in with include
        self.missing: set[str] = set()
        self.tocs: list[list[tuple[str, str]]] = []
        self.substitutions: dict[str, str] = {}
        self.directives: dict[str, Callable[[str, dict[str, str], list[str]], list[str] | None]] = {}   # more directives: (argument, options, content) -> lines
        self.roles: dict[str, Callable[[str, str], object]] = {}                                        # more roles: (text, document) -> element(s)
        self.on_include: Callable[[Path, dict[str, str]], list[str] | None] = lambda path, options: None
        self.outside: Callable[[str], str | None] = lambda name: None      # the address of a document that isn't a page here
        self.picture: Callable[[Path], str] = lambda path: path.name       # the address of a picture
        self.change: Callable[[dict, str], object] = lambda element, name: None   # one more change to the tree
        self.source: Callable[[str], str] = lambda text: text              # a change to the text of a file, before anything else
        self.unknown: dict[str, int] = {}
        self.text = ("", "")   # the last document that was read, with what it includes

    def add(self, files: list[Path]) -> None:
        for f in files:
            if self.top in f.resolve().parents:   # a link in the checkout may point anywhere: only files inside it are read
                self.pages[f.absolute().relative_to(self.root).with_suffix("").as_posix()] = f.resolve()

    def without_included(self) -> None:
        """A file that other pages include is a part of them, not a page of its own."""
        for name in sorted(self.pages):
            self.expanded(name)
        parts = {p for paths in self.included.values() for p in paths}
        self.pages = {name: f for name, f in self.pages.items() if f not in parts}
        self.tocs.clear()

    def scan(self) -> None:
        """Titles and labels of every page, with what it includes. A label that several pages have goes to the last, as in Sphinx."""
        for name in sorted(self.pages):
            text = self.expanded(name)
            found = sections(text)
            folder, last = posixpath.split(name)
            self.titles[name] = plain_title(found[0][1]) if found else posixpath.basename(folder) if last == "index" and folder else last
            lines = text.split("\n")
            for i, line in enumerate(lines):
                if m := LABEL.match(line):
                    j = i + 1
                    while j < len(lines) and (not lines[j].strip() or LABEL.match(lines[j]) or ADORNMENT.fullmatch(lines[j])):
                        j += 1
                    title = next((t for n, t in found if n == j), None)
                    first = found and title is not None and found[0][0] == j
                    self.labels[" ".join(m[2].lower().split())] = (name, "" if first else plain_title(title) if title else None)
        self.tocs.clear()

    # before pandoc: the directives

    def expanded(self, name: str) -> str:
        self.included[name] = []
        text = self.expand(self.source(self.pages[name].read_text(encoding="utf-8", errors="replace")), name, self.pages[name].parent, 0)
        for key, value in {**ISONUM, **self.substitutions}.items():
            text = text.replace(f"|{key}|", value)
        text = META.sub(lambda m: m[1], text, count=1)   # fields above everything else are settings for Sphinx (orphan, tocdepth), not text
        self.text = (name, text)
        return text

    def anchor(self, name: str) -> Callable[[str], str]:
        """For the parts of a long page: gives, heading after heading in the order of the page, the anchor that the
        section has in upstream's HTML."""
        waiting: dict[str, list[str]] | None = None

        def one(heading: str) -> str:
            nonlocal waiting
            if waiting is None:
                waiting = {}
                first = len(self.tocs)
                text = self.text[1] if self.text[0] == name else self.expanded(name)
                del self.tocs[first:]
                for base, given in docutils_ids(text)[1:]:   # the first section is the title of the page
                    waiting.setdefault(base, []).append(given)
            base = sphinx_id(heading)
            return waiting[base].pop(0) if waiting.get(base) else base

        return one

    def file(self, arg: str, folder: Path) -> Path | None:
        path = (self.root / arg.lstrip("/") if arg.startswith("/") else folder / arg).resolve()
        return path if self.top in path.parents else None

    def document(self, arg: str, name: str) -> str:
        """The document that a page means with a path of its own."""
        arg = arg.strip().removesuffix(".rst")
        return posixpath.normpath(arg.lstrip("/") if arg.startswith("/") else posixpath.join(posixpath.dirname(name), arg))

    def expand(self, text: str, name: str, folder: Path, depth: int) -> str:
        lines, out, i = text.expandtabs(8).split("\n"), [], 0
        while i < len(lines):
            m = DIRECTIVE.match(lines[i])
            if not m:
                out.append(lines[i])
                i += 1
                continue
            indent, kind, arg = len(m[1]), m[2], (m[3] or "").strip()
            j = i + 1
            while j < len(lines) and (not lines[j].strip() or len(lines[j]) - len(lines[j].lstrip()) > indent):
                j += 1
            while j > i + 1 and not lines[j - 1].strip():
                j -= 1
            body, options = lines[i + 1 : j], {}
            while body and (o := re.match(r"\s+:([\w-]+):\s*(.*)$", body[0])):
                options[o[1]] = o[2].strip()
                body.pop(0)
            content = dedent(body)
            while content and not content[0].strip():
                content.pop(0)
            new = self.directive(kind, arg, options, content, name, folder, depth)
            if new is None:
                out.append(lines[i])
                i += 1
                continue
            out += [""] + [" " * indent + l if l else l for l in new] + [""]
            i = j
        return "\n".join(out)

    def directive(self, kind: str, arg: str, options: dict[str, str], content: list[str], name: str, folder: Path, depth: int) -> list[str] | None:
        low = kind.lower()
        if low in self.directives:
            return self.directives[low](arg, options, content)
        inner = lambda: self.expand("\n".join(content), name, folder, depth).split("\n")
        if low in ("include", "literalinclude", "kernel-include"):
            if arg.startswith("<"):
                return []   # the standard character names: they are replaced at the end
            path = self.file(arg, folder)
            if path is None or not path.is_file() or depth > 10:
                self.missing.add(arg)
                return []
            if (custom := self.on_include(path, options)) is not None:
                return custom
            self.included[name].append(path)
            text = path.read_text(encoding="utf-8", errors="replace").expandtabs(8)
            if "start-after" in options and options["start-after"] in text:
                text = text.split(options["start-after"], 1)[1]
            if "end-before" in options and options["end-before"] in text:
                text = text.split(options["end-before"], 1)[0]
            if "start-line" in options or "end-line" in options:
                text = "\n".join(text.split("\n")[int(options.get("start-line") or 0) : int(options["end-line"]) if options.get("end-line") else None])
            if low == "literalinclude" or "literal" in options or "code" in options:
                language = options.get("language") or options.get("code") or ""
                return [f".. code-block:: {language}".rstrip() if language else "::", "", *("   " + l if l else l for l in text.strip("\n").split("\n"))]
            return self.expand(self.source(text), name, path.parent, depth + 1).split("\n")
        if low == "toctree":
            if "hidden" in options:
                return []
            entries = []
            for line in (l.strip() for l in content):
                m = re.fullmatch(r"(.*?)\s*<([^<>]+)>", line)
                title, target = (m[1], m[2]) if m else ("", line)
                if not target or target == "self":
                    continue
                if re.match(r"\w+://", target):
                    entries.append((title or target, target))
                elif "glob" in options and re.search(r"[*?\[]", target):
                    pattern = re.compile(re.escape(self.document(target, name)).replace(r"\*", "[^/]*").replace(r"\?", "[^/]"))
                    entries += [("", d) for d in sorted(self.pages) if pattern.fullmatch(d) and d != name]
                else:
                    entries.append((title, self.document(target, name)))
            self.tocs.append(entries)
            return ([f"**{options['caption']}**", ""] if options.get("caption") else []) + [f"NIXLIBTOCTREE{len(self.tocs) - 1}"]
        if low == "only":
            return inner() if only(arg) else []
        if low == "ifconfig":
            return inner()
        if low in DROPPED or low == "raw":
            return [] if low != "class" or not content else inner()
        if low in ("kernel-figure", "kernel-image"):
            return [f".. {low.removeprefix('kernel-')}:: {arg}", *(f"   :{k}: {v}" for k, v in options.items() if k == "alt"), "", *("   " + l if l else l for l in content)]
        if low == "flat-table":
            rows = [re.sub(r":[rc]span:`\d+`\s*", "", l) for l in content]
            return [f".. list-table:: {arg}".rstrip(), *(f"   :{k}: {v}" for k, v in options.items() if k in ("header-rows", "stub-columns")), "", *("   " + l if l else l for l in rows)]
        if low == "seealso":
            return [".. admonition:: See also", "", *("   " + l if l else l for l in ([arg, ""] if arg else []) + inner())]
        if low in VERSIONS:
            version, _, rest = arg.partition(" ")
            return [f".. admonition:: {VERSIONS[low]} {version}".rstrip(), "", *("   " + l if l else l for l in ([rest, ""] if rest else []) + inner())] if arg or content else []
        if low == "parsed-literal":   # fixed-width text with markup in it: the markup goes, the text of a role stays
            text = [re.sub(r":[\w:+.-]+:`([^`<]*?)\s*(?:<[^`>]*>)?`", r"\1", l) for l in content]
            return ["::", "", *("   " + l if l else l for l in text)]
        if low == "duplabel":
            return [f".. _{arg}:"]
        if low in OBJECTS or re.fullmatch(r"(c|py|js|cpp|std):\w+", low):
            return [f"``{arg}``", *("   " + l if l else l for l in (inner() if content else ["   .."]))] if arg else inner()
        if low in ADMONITIONS and kind != low:
            return [f".. {low}:: {arg}".rstrip(), "", *("   " + l if l else l for l in inner())]
        return None

    # after pandoc: roles and links

    def link(self, target: str, text: str, name: str) -> list[dict]:
        """A reference to a document, as :doc: writes it."""
        doc = self.document(target, name)
        if doc in self.pages:
            return [el("Link", [NO_ATTR, words(text or self.titles.get(doc, doc)), [f"nixlib:{doc}", ""]])]
        url = self.outside(doc)
        if not text and (there := self.file(f"/{doc}.rst", self.root)) and there.is_file():   # a document that isn't a page here
            text = next((plain_title(t) for _, t in sections(there.read_text(encoding="utf-8", errors="replace"))), "")
        text = text or posixpath.basename(doc)
        return [el("Link", [NO_ATTR, words(text), [url, ""]])] if url else words(text)

    def role(self, kind: str, text: str, name: str) -> object:
        m = re.fullmatch(r"(.*?)\s*<([^<>]+)>", text, re.S)
        title, target = (" ".join(m[1].split()), m[2].strip()) if m else ("", text.strip())
        if kind in self.roles:
            return self.roles[kind](text, name)
        if kind in ("ref", "std:ref", "numref"):
            doc, section = self.labels.get(" ".join(target.lower().split()), (None, None))
            if doc is None or (not title and section is None):
                return words(title or target)
            frag = f"#{slug(section)}" if section else ""
            if doc == name and not frag:
                return words(title or self.titles[doc])
            return el("Link", [NO_ATTR, words(title or section or self.titles[doc]), [f"nixlib:{doc}{frag}" if doc != name else frag, ""]])
        if kind in ("doc", "std:doc"):
            return self.link(target, title, name)
        if kind in ("menuselection", "guilabel", "term", "dfn"):
            return el("Emph", words(text.replace("-->", "‣")))
        if kind in ("abbr", "sub", "sup", "math", "emphasis", "strong", "title-reference"):
            return words(text)
        return el("Code", [NO_ATTR, " ".join((target if m and kind.startswith(("c:", "py:")) else text).lstrip("~!").split())])

    def markdown(self, name: str, source: str = "rst") -> tuple[str, str]:
        """(title, Markdown) of a page."""
        first = len(self.tocs)
        doc = read(self.expanded(name), source)
        as_docutils(doc["blocks"])
        doc = tree(doc, image=lambda url: url if re.match(r"\w+:", url) else self.picture(self.file(url, self.pages[name].parent) or Path(url)))

        def change(e: dict) -> object:
            t, c = e["t"], e.get("c")
            if t == "Code" and (kind := dict(c[0][2]).get("role")):
                return self.role(kind, c[1], name)
            if t == "Code":
                return el("Code", [NO_ATTR, c[1]])
            if t == "Para" and len(c) == 1 and c[0]["t"] == "Str" and (m := re.fullmatch(r"NIXLIBTOCTREE(\d+)", c[0]["c"])):
                items = [[el("Plain", self.link("/" + target, title, name) if not re.match(r"\w+://", target) else [el("Link", [NO_ATTR, words(title), [target, ""]])])]
                         for title, target in self.tocs[int(m[1])] if re.match(r"\w+://", target) or target in self.pages or self.outside(target)]
                return el("BulletList", items) if items else []
            if t == "Span":
                return c[1]
            if t == "Link" and not re.match(r"[a-zA-Z][\w+.-]*:|#|//", c[2][0]):   # a link to another document, written as a path
                path, _, frag = c[2][0].partition("#")
                doc = self.document(re.sub(r"\.(rst|html)$", "", path), name)
                if doc in self.pages:
                    return el("Link", [c[0], c[1], [f"nixlib:{doc}" + (f"#{frag}" if frag else ""), ""]])
                return el("Link", [c[0], c[1], [self.outside(doc), ""]]) if self.outside(doc) else c[1]
            return self.change(e, name)

        doc["blocks"] = walk(doc["blocks"], change)
        ids = anchors(doc)

        def local(e: dict) -> object:
            """Links inside the page: to a heading that is there, or else plain text. A page doesn't link to itself."""
            if e["t"] != "Link":
                return None
            url = e["c"][2][0]
            if url == f"nixlib:{name}":
                return e["c"][1]
            if url.startswith(f"nixlib:{name}#"):
                url = url[len(name) + 7 :]
            if not url.startswith("#"):
                return None
            frag = ids.get(url[1:]) or ids.get(url[1:].lower())
            return el("Link", [e["c"][0], e["c"][1], [f"#{frag}", ""]]) if frag else e["c"][1]

        doc["blocks"] = walk(doc["blocks"], local)
        del self.tocs[first:]
        title = title_of(doc)
        text = single_title(title or self.titles.get(name, name), markdown(doc), bool(title))
        return title or self.titles.get(name, name), single_title(title or self.titles.get(name, name), links_in_long_page(doc, name, text), bool(title))
