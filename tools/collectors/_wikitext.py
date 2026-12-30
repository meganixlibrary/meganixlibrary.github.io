"""MediaWiki markup to Markdown, for a wiki that is read from its XML dump.

It goes the way MediaWiki goes. First the comments and the parts that are not markup (code, nowiki, references) are
taken out and a number is left in their place, so nothing touches them later. Then the templates are worked out: by
a function of the collector when a template is layout (a note, a code box), and from the template's own text in the
dump when there is no function. What is left becomes blocks line by line (headings, lists, tables, paragraphs),
and the text in them becomes Markdown.

A link to another page of the wiki is written as LA label LB number LC, with the target in Page.links under that
number: only the collector knows which pages exist. Page.markdown() gives the text, and the title that the page sets
for itself, its categories and its headings are on the Page afterwards.
"""
from __future__ import annotations

import html
import re
import textwrap
import urllib.parse
from collections.abc import Callable

TL, TR = "\ue000", "\ue001"                  # around the number of something that was taken out
BR, OPEN, SHUT = "\ue002", "\ue003", "\ue004"  # a line break; two braces that are text
LA, LB, LC = "\ue006", "\ue007", "\ue008"    # a link that the collector finishes
HEAD, REFS, EMPTY = "\ue00a", "\ue00b", "\ue00c"
I1, I0, B1, B0, S1, S0 = "\ue010", "\ue011", "\ue012", "\ue013", "\ue014", "\ue015"  # italic, bold, struck: start and end
TICK = "\x60"
TOKEN = re.compile(TL + r"(\d+)" + TR)
PRIVATE = re.compile("[\ue000-\ue0ff]")
BLOCKS = ("pre", "quote", "div", "list", "refs")
EXTENSION = ("nowiki", "pre", "syntaxhighlight", "source", "ref", "references", "math", "gallery", "templatedata")
STRIP = re.compile(r"<!--|<(/?)(nowiki|pre|syntaxhighlight|source|ref|references|math|gallery|templatedata|translate|languages|tvar"
                   r"|noinclude|includeonly|onlyinclude)\b([^<>]*?)(/?)>|<tvar\|[^<>]*>|</>", re.I)
BRACES = re.compile(r"\{\{+|\}\}+|\[\[|\]\]|\|")
ATTR = re.compile(r"""([\w:.-]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'<>=]+)))?""")
PROTOCOL = r"(?:https?://|ftps?://|ircs?://|git://|ssh://|sftp://|svn://|gopher://|telnet://|nntp://|mailto:|magnet:|matrix:|xmpp:|news:|tel:|//)"
SCAN = re.compile("(?P<token>" + TL + r"\d+" + TR + ")"
                  r"|(?P<link>\[\[)"
                  r"|(?P<ext>\[(?P<url>" + PROTOCOL + r"[^\s\[\]<>\"\ue000-\ue0ff]+)[ \t]*(?P<label>[^\]\n]*)\])"
                  r"|(?P<bare>(?<![\w/.])(?:https?|ftps?|ircs?|git|ssh)://[^\s\[\]<>\"\ue000-\ue0ff]+)"
                  r"|(?P<magic>__[A-Z]+__)"
                  "|(?P<mark>[\ue002-\ue004\ue010-\ue015])", re.I)
CODETAG = re.compile(r"<(code|tt|kbd|samp|var)\b[^<>]*>((?:(?!\n[ \t]*\n).)*?)</\1\s*>", re.I | re.S)
QUOTETAG = re.compile(r"<blockquote\b[^<>]*>((?:(?!<blockquote\b).)*?)</blockquote\s*>", re.I | re.S)
LISTTAG = re.compile(r"<(ol|ul)\b([^<>]*)>((?:(?!<(?:ol|ul)\b).)*?)</\1\s*>", re.I | re.S)
TABLE = re.compile(r"[ \t]*:*[ \t]*\{\|")
# what MediaWiki lets through as HTML; any other <word> is text
HTML = ("abbr|b|bdi|bdo|big|blockquote|br|caption|center|cite|code|data|dd|del|dfn|div|dl|dt|em|font|h[1-6]|hr|i|ins|kbd|li|mark|ol|p"
        "|q|rb|rp|rt|rtc|ruby|s|samp|small|span|strike|strong|sub|sup|table|tbody|td|th|thead|time|tr|tt|u|ul|var|wbr")
ANYTAG = re.compile(r"</?(?:" + HTML + r")\b[^<>]*>", re.I)
IMAGE_OPTION = re.compile(r"(?i)(thumb|thumbnail|frame|framed|frameless|border|right|left|center|centre|none|baseline|sub|super|top|text-top"
                          r"|middle|bottom|text-bottom|upright(=.*)?|\d*x?\d+ ?px|(link|alt|class|lang|page|thumbtime|start)=.*)$")
FUNCTIONS = {"lc", "uc", "lcfirst", "ucfirst", "urlencode", "anchorencode", "fullurl", "canonicalurl", "localurl", "ns", "nse", "int",
             "displaytitle", "defaultsort", "formatnum", "padleft", "padright", "plural", "pagename", "fullpagename", "basepagename",
             "subpagename", "rootpagename", "talkpagename", "pagenamee", "fullpagenamee", "filepath", "gender", "msg", "raw"}


def norm(title: str) -> str:
    """A page name as MediaWiki keeps it: spaces, and a capital first."""
    title = re.sub(r"[\s_]+", " ", title).strip()
    return title[:1].upper() + title[1:]


def anchor(text: str) -> str:
    """The anchor MediaWiki gives a heading, for a URL."""
    return urllib.parse.quote(re.sub(r"[\s_]+", "_", text.strip()), safe="!$&'*+,;=:@/?-._~")


def attributes(text: str) -> dict[str, str]:
    return {m[1].lower(): next((g for g in m.groups()[1:] if g is not None), "") for m in ATTR.finditer(text or "")}


def language(name: str) -> str:
    return re.sub(r"[^\w+#.-]", "", name.strip().lower())


def link_url(url: str) -> str:
    """A URL that can stand between the round brackets of a Markdown link."""
    return url.replace("\\", "%5C").replace(" ", "%20").replace("(", "%28").replace(")", "%29").replace("<", "%3C").replace(">", "%3E").replace("|", "%7C")


def esc(text: str, cell: bool = False) -> str:
    """Text in which nothing is Markdown."""
    text = text.replace("\u00a0", " ")
    text = re.sub(r"[\\\x60*\[\]<]", lambda m: "\\" + m[0], text)
    text = re.sub(r"(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])", r"\\_", text)
    text = re.sub(r"&(?=#?\w+;)", r"\\&", text)
    text = re.sub(r"~~|\{\{|\}\}", lambda m: "\\" + m[0][0] + "\\" + m[0][1], text)
    return text.replace("|", "\\|") if cell else text


def span(code: str, cell: bool = False) -> str:
    """Inline code."""
    code = " ".join(code.replace("\u00a0", " ").split("\n")).strip()
    if not code:
        return ""
    n = 1
    while TICK * n in re.findall(TICK + "+", code):
        n += 1
    if code[0] == TICK or code[-1] == TICK:
        code = f" {code} "
    return TICK * n + (code.replace("|", "\\|") if cell else code) + TICK * n


def fence(code: str, lang: str = "") -> tuple[str, list[str]] | None:
    """A block of code."""
    lines = [l.rstrip() for l in code.replace("\r", "").replace("\u00a0", " ").split("\n")]
    while lines and not lines[0]:
        lines.pop(0)
    while lines and not lines[-1]:
        lines.pop()
    if not lines:
        return None
    n = max([3] + [len(m[1]) + 1 for l in lines if (m := re.match(r"\s*(\x60{3,})", l))])
    return "code", [TICK * n + language(lang), *lines, TICK * n]


def line_start(line: str) -> str:
    """A line of a paragraph that must not start a heading, a list, a quote or a rule."""
    if re.match(r"#{1,6}(\s|$)|[-+](\s|$)|>|(-{3,}|={3,})\s*$|~{3,}", line):
        return "\\" + line
    if m := re.match(r"(\d{1,9})[.)](\s|$)", line):
        return m[1] + "\\" + line[len(m[1]):]
    return line


def pipes(text: str) -> str:
    """Text for the cell of a table: on one line, and no bar that would end the cell."""
    return re.sub(r"\\.|\|", lambda m: m[0] if len(m[0]) == 2 else "\\|", text.replace("\n", " "))


def join(blocks: list[tuple[str, list[str]]], tight: bool = False) -> list[str]:
    """The lines of some blocks, an empty line between them. tight: a list follows its paragraph directly, as in a list item."""
    lines: list[str] = []
    for k, (kind, body) in enumerate(blocks):
        if lines and not (tight and kind == "list" and blocks[k - 1][0] in ("para", "list")):
            lines.append("")
        lines.extend(body)
    return lines


def quotes(line: str) -> str:
    """'' and ''' of one line, as MediaWiki reads them (Parser::doQuotes)."""
    parts = re.split(r"(''+)", line)
    if len(parts) == 1:
        return line
    italics = bolds = 0
    for i in range(1, len(parts), 2):
        n = len(parts[i])
        if n == 4:
            parts[i - 1] += "'"
            parts[i] = "'''"
        elif n > 5:
            parts[i - 1] += "'" * (n - 5)
            parts[i] = "'''''"
        n = len(parts[i])
        italics += n in (2, 5)
        bolds += n in (3, 5)
    if italics % 2 and bolds % 2:  # one ''' is an apostrophe and ''
        single = multi = space = -1
        for i in range(1, len(parts), 2):
            if len(parts[i]) == 3:
                before = parts[i - 1]
                if before[-1:] == " ":
                    space = i if space < 0 else space
                elif before[-2:-1] == " ":
                    single = i
                    break
                else:
                    multi = i if multi < 0 else multi
        i = single if single > 0 else multi if multi > 0 else space
        if i > 0:
            parts[i] = "''"
            parts[i - 1] += "'"
    out, state, buffer = [], "", ""
    for i, p in enumerate(parts):
        if i % 2 == 0:
            if state == "both":
                buffer += p
            else:
                out.append(p)
        elif len(p) == 2:
            if state == "i":
                out.append(I0); state = ""
            elif state == "bi":
                out.append(I0); state = "b"
            elif state == "ib":
                out.append(B0 + I0 + B1); state = "b"
            elif state == "both":
                out.append(B1 + I1 + buffer + I0); state = "b"
            else:
                out.append(I1); state += "i"
        elif len(p) == 3:
            if state == "b":
                out.append(B0); state = ""
            elif state == "bi":
                out.append(I0 + B0 + I1); state = "i"
            elif state == "ib":
                out.append(B0); state = "i"
            elif state == "both":
                out.append(I1 + B1 + buffer + B0); state = "i"
            else:
                out.append(B1); state += "b"
        else:
            if state == "b":
                out.append(B0 + I1); state = "i"
            elif state == "i":
                out.append(I0 + B1); state = "b"
            elif state == "bi":
                out.append(I0 + B0); state = ""
            elif state == "ib":
                out.append(B0 + I0); state = ""
            elif state == "both":
                out.append(I1 + B1 + buffer + B0 + I0); state = ""
            else:
                state, buffer = "both", ""
    if state in ("b", "ib"):
        out.append(B0)
    if state in ("i", "bi", "ib"):
        out.append(I0)
    if state == "bi":
        out.append(B0)
    if state == "both" and buffer:
        out.append(B1 + I1 + buffer + I0 + B0)
    return "".join(out)


def emphasis(text: str, plain: bool = False) -> str:
    """The marks of bold, italic and struck text become Markdown. Spaces go outside the marks, or Markdown doesn't see them."""
    if not re.search("[\ue010-\ue015]", text):
        return text
    sign = {I1: "*", B1: "**", S1: "~~"}

    def wrap(kind: str, body: str) -> str:
        core = body.strip(" \t" + BR)
        if not core or (plain and kind != S1):
            return body
        return body[: len(body) - len(body.lstrip(" \t" + BR))] + sign[kind] + core + sign[kind] + body[len(body.rstrip(" \t" + BR)):]

    stack: list[tuple[str, list[str]]] = [("", [])]
    for piece in re.split("([\ue010-\ue015])", text):
        if piece in sign:
            if not any(k == piece for k, _ in stack):
                stack.append((piece, []))
        elif piece in (I0, B0, S0):
            opener = chr(ord(piece) - 1)
            if any(k == opener for k, _ in stack):
                while True:
                    kind, body = stack.pop()
                    stack[-1][1].append(wrap(kind, "".join(body)))
                    if kind == opener:
                        break
        else:
            stack[-1][1].append(piece)
    while len(stack) > 1:
        kind, body = stack.pop()
        stack[-1][1].append(wrap(kind, "".join(body)))
    return "".join(stack[0][1])


def parse(text: str) -> list:
    """The braces of a text as a tree: text, ("tpl", parts), ("arg", parts) and ("lnk", content). As MediaWiki's preprocessor."""
    root: list[list] = [[]]
    stack: list[list] = []  # [kind, braces still open, parts]

    def cur() -> list:
        return (stack[-1][2] if stack else root)[-1]

    pos = 0
    for m in BRACES.finditer(text):
        if m.start() > pos:
            cur().append(text[pos:m.start()])
        pos, t = m.end(), m[0]
        if t[0] == "{":
            stack.append(["{", len(t), [[]]])
        elif t == "[[":
            stack.append(["[", 2, [[]]])
        elif t == "|":
            if stack and stack[-1][0] == "{":
                stack[-1][2].append([])
            else:
                cur().append("|")
        elif t == "]]":
            if stack and stack[-1][0] == "[":
                el = stack.pop()
                cur().append(("lnk", el[2][0]))
            else:
                cur().append("]]")
        else:
            count = len(t)
            while count >= 2 and stack and stack[-1][0] == "{":
                el = stack[-1]
                n = 3 if min(count, el[1]) >= 3 else 2
                node = ("arg" if n == 3 else "tpl", el[2])
                el[1] -= n
                count -= n
                if el[1] >= 2:
                    el[2] = [[node]]
                else:
                    stack.pop()
                    if el[1]:
                        cur().append("{")
                    cur().append(node)
            if count:
                cur().append("}" * count)
    if pos < len(text):
        cur().append(text[pos:])
    while stack:  # never closed: it was text
        el = stack.pop()
        cur().append("{" * el[1] if el[0] == "{" else "[[")
        for k, part in enumerate(el[2]):
            if k:
                cur().append("|")
            cur().extend(part)
    return root[0]


class Item:
    """Something that was taken out of the text."""
    __slots__ = ("kind", "text", "lang", "data")

    def __init__(self, kind: str, text: str | None = "", lang: str = "", data: object = None):
        self.kind, self.text, self.lang, self.data = kind, text, lang, data


class Site:
    """What has to be known about a wiki to read its pages."""

    def __init__(self, *, base: str, namespaces: dict[str, str], interwiki: dict[str, str], templates: dict[str, str],
                 pages: dict[str, str], handlers: dict[str, Callable[[Page, dict], str]], variables: dict[str, str],
                 exists: Callable[[str], bool], special: Callable[[Page, str, dict], str] | None = None):
        self.base = base              # the URL of a page, without its name
        self.namespaces = namespaces  # lower case name or alias -> name; the main one has no name
        self.interwiki = interwiki    # lower case prefix -> URL with %s
        self.templates = templates    # name without "Template:" -> markup, redirects followed
        self.pages = pages            # full name -> markup, for a page that is included in another
        self.handlers = handlers      # template name -> function(page, arguments) that gives markup
        self.variables = variables    # {{SERVERNAME}} and the like
        self.exists = exists
        self.special = special        # {{Special:...}}

    def url(self, title: str, fragment: str = "") -> str:
        return self.base + urllib.parse.quote(title.replace(" ", "_"), safe="/:@!$()*,;~-._") + (f"#{anchor(fragment)}" if fragment else "")

    def namespace(self, title: str) -> tuple[str, str]:
        head, colon, rest = title.partition(":")
        ns = self.namespaces.get(norm(head).lower()) if colon else None
        return (ns, norm(rest)) if ns else ("", norm(title))


class Page:
    def __init__(self, site: Site, title: str):
        self.site, self.title = site, title
        self.items: list[Item] = []
        self.links: list[tuple[str, str, str]] = []  # namespace, page, fragment
        self.categories: list[str] = []
        self.flags: set[str] = set()
        self.unknown: set[str] = set()                # templates that don't exist
        self.display = ""                             # the title the page gives itself
        self.headings: list[tuple[int, str]] = []
        self.notes: dict[tuple, list] = {}            # footnotes: key -> [label, item]
        self.listed: dict[tuple, Item] = {}           # footnotes written inside <references>
        self.depth = self.nested = 0
        self.frame: dict | None = None

    def markdown(self, text: str) -> str:
        return self.finish(self.render(self.expand(parse(self.strip(text)), None)))

    @staticmethod
    def untranslated(text: str) -> str:
        """A page that is set up for translating, without the marks of that: as the wiki's Translate extension takes them out."""
        text = re.sub(r"<translate( nowrap)?>\n?", "", text)
        text = re.sub(r"\n?</translate>", "", text)
        text = re.sub(r"(?m)^(=.*=) <!--T:[^_/\n<>]+-->$", r"\1", text)
        return re.sub(r"<!--T:[^_/\n<>]+-->[\n ]?", "", text)

    # ---- taking out what is not markup

    def put(self, kind: str, text: str | None = "", lang: str = "", data: object = None) -> str:
        self.items.append(Item(kind, text, lang, data))
        return f"{TL}{len(self.items) - 1}{TR}"

    def strip(self, text: str, include: bool = False) -> str:
        """Comments go, and each extension tag becomes a number. include: the text is a template that is being used."""
        out: list[str] = []
        pos = 0
        text = self.untranslated(text)
        while m := STRIP.search(text, pos):
            out.append(text[pos:m.start()])
            pos = m.end()
            if m[0] == "<!--":
                end = text.find("-->", pos)
                end = len(text) if end < 0 else end + 3
                line = text.rfind("\n", 0, m.start()) + 1
                after = re.compile(r"[ \t]*\n").match(text, end)
                if after and not text[line:m.start()].strip(" \t") and len(out[-1]) >= m.start() - line:  # alone on its line: the line goes
                    out[-1] = out[-1][: len(out[-1]) - (m.start() - line)]
                    end = after.end()
                pos = end
                continue
            if m[2] is None:
                continue
            close, name, single = m[1], m[2].lower(), m[4]
            if name in ("translate", "languages", "tvar"):
                continue
            if name in ("noinclude", "includeonly", "onlyinclude"):
                if not close and name == ("noinclude" if include else "includeonly"):
                    e = re.compile(rf"</{name}\s*>", re.I).search(text, pos)
                    pos = e.end() if e else len(text)
                continue
            inner = None
            if close:
                out.append(self.put("nowiki", m[0]))
                continue
            if not single:
                e = re.compile(rf"</{name}\s*>", re.I).search(text, pos)
                if not e:
                    out.append(self.put("nowiki", m[0]))
                    continue
                inner, pos = text[pos:e.start()], e.end()
            out.append(self.tag(name, attributes(m[3]), inner, include))
        out.append(text[pos:])
        return "".join(out)

    def tag(self, name: str, a: dict[str, str], inner: str | None, include: bool = False) -> str:
        if name == "ref":
            return self.put("ref", inner, data=(a.get("name", "").strip(), a.get("group", "").strip(), self.frame, include))
        if name == "references":
            group = a.get("group", "").strip()
            for m in TOKEN.finditer(self.strip(inner or "", include)):
                it = self.items[int(m[1])]
                if it.kind == "ref" and it.data[0]:
                    self.listed[(it.data[1] or group, it.data[0])] = it
            return self.put("refs")
        inner = self.raw(inner or "")
        if name == "nowiki":
            return self.put("nowiki", html.unescape(inner))
        if name == "pre":
            return self.put("pre", html.unescape(re.sub(r"(?i)</?nowiki\s*/?>", "", inner)))
        if name in ("syntaxhighlight", "source"):
            if "inline" in a:
                return self.put("code", inner)
            return self.put("pre", inner, a.get("lang") or a.get("language") or "") if inner.strip() else ""
        if name == "math":
            return self.put("code", inner)
        if name == "gallery":
            return "\n" + "\n".join(f"[[{l.strip()}]]" for l in inner.split("\n") if l.strip()) + "\n"
        return ""

    def raw(self, text: str) -> str:
        """A piece of markup that is code: what was taken out of it is put back as it was written."""
        def back(m: re.Match) -> str:
            it = self.items[int(m[1])]
            return self.raw(it.text or "") if it.kind in ("nowiki", "code", "pre") else ""
        return TOKEN.sub(back, text).replace(OPEN, "{{").replace(SHUT, "}}")

    def plain(self, text: str) -> str:
        """Markup that is shown as code (<code>, a line that starts with a space): the characters a reader sees."""
        text = re.sub(r"(?i)<br\b[^<>]*>|" + BR, "\n", text)
        text = re.sub("[\ue010-\ue015]", "", ANYTAG.sub("", text))
        text = re.sub(r"\[\[(?!\s)(?:[^\[\]|]*\|)?([^\[\]]*)\]\]", r"\1", text)  # not [[ -f file ]] of a shell
        text = re.sub(r"\[" + PROTOCOL + r"[^\s\[\]]*[ \t]+([^\]\n]+)\]", r"\1", text)
        text = re.sub(r"'''(.+?)'''", r"\1", text)
        text = re.sub(r"''(.+?)''", r"\1", text)
        parts = TOKEN.split(text)
        return self.raw("".join(TL + p + TR if i % 2 else html.unescape(p) for i, p in enumerate(parts))).replace("\u00a0", " ")

    # ---- templates

    def expand(self, nodes: list, frame: dict | None) -> str:
        out: list[str] = []
        for nd in nodes:
            if isinstance(nd, str):
                out.append(nd)
            elif nd[0] == "lnk":
                out.append("[[" + self.expand(nd[1], frame) + "]]")
            elif nd[0] == "arg":
                out.append(self.argument(nd[1], frame))
            else:
                s = self.template(nd[1], frame)
                if s[:1] in ("*", "#", ":", ";") or s.startswith("{|"):  # a list or table of a template starts on its own line
                    before = next((o for o in reversed(out) if o), "")
                    if before and not before.endswith("\n"):
                        s = "\n" + s
                out.append(s)
        return "".join(out)

    def argument(self, parts: list, frame: dict | None) -> str:
        name = self.expand(parts[0], frame).strip()
        if frame is not None and name in frame:
            return frame[name]
        if len(parts) > 1:
            return self.expand(parts[1], frame)
        return OPEN + "{" + name + "}" + SHUT

    def named(self, part: list, frame: dict | None) -> tuple[str | None, str, str]:
        """name=value of a template: the name, the value, and both as they were written. A = in a heading line isn't one."""
        for i, nd in enumerate(part):
            if not isinstance(nd, str):
                continue
            k = nd.find("=")
            while k >= 0:
                line = nd.rfind("\n", 0, k) + 1
                end = nd.find("\n", k)
                end = len(nd) if end < 0 else end
                if k == line and line > 0 and re.fullmatch(r"=+[^\n]*=+[ \t]*", nd[line:end]):
                    k = nd.find("=", end)
                    continue
                name, value = self.expand([*part[:i], nd[:k]], frame), self.expand([nd[k + 1:], *part[i + 1:]], frame)
                return name.strip(), value, f"{name}={value}"
        value = self.expand(part, frame)
        return None, value, value

    def template(self, parts: list, frame: dict | None) -> str:
        self.depth += 1
        try:
            if self.depth > 40:
                return ""
            written = self.expand(parts[0], frame)
            head = written.strip()
            if len(parts) == 1 and (v := self.variable(head)) is not None:
                return v
            name, colon, first = head.partition(":")
            if colon and name.strip().lower() in ("subst", "safesubst"):
                head = first.strip()
                name, colon, first = head.partition(":")
            key = name.strip().lower()
            if colon and (key in FUNCTIONS or key.startswith("#")):
                return self.function(key, first.strip(), parts[1:], frame)
            args: dict = {"\0": {}}  # under "\0": each named argument as it was written
            n = 0
            for part in parts[1:]:
                k, v, written_so = self.named(part, frame)
                if k is None:
                    n += 1
                    args[str(n)] = v
                else:
                    args[k] = v.strip()
                    args["\0"][k] = written_so
            return self.call(head, written, args)
        finally:
            self.depth -= 1

    def variable(self, name: str) -> str | None:
        t = self.title
        if name in ("!", "="):
            return "|" if name == "!" else "="
        own = {"PAGENAME": t, "FULLPAGENAME": t, "BASEPAGENAME": t.rpartition("/")[0] or t, "SUBPAGENAME": t.rpartition("/")[2],
               "ROOTPAGENAME": t.partition("/")[0], "NAMESPACE": "", "TALKPAGENAME": "Talk:" + t,
               "PAGENAMEE": urllib.parse.quote(t.replace(" ", "_")), "FULLPAGENAMEE": urllib.parse.quote(t.replace(" ", "_"))}
        return own.get(name, self.site.variables.get(name))

    def function(self, key: str, first: str, parts: list, frame: dict | None) -> str:
        """{{#if:...}} and the other functions of MediaWiki that the templates of a wiki use."""
        def arg(i: int) -> str:
            return self.expand(parts[i], frame).strip() if i < len(parts) else ""

        if key == "#if":
            return arg(0) if first else arg(1)
        if key == "#ifeq":
            return arg(1) if first == arg(0) else arg(2)
        if key == "#ifexist":
            return arg(0) if self.site.exists(norm(first)) else arg(1)
        if key in ("#ifexpr", "#iferror"):
            return arg(1)
        if key == "#switch":
            found, default, last = False, None, ""
            for part in parts:
                k, v, _ = self.named(part, frame)
                if k is None:
                    last = v.strip()
                    found = found or last == first
                    continue
                last = ""
                if found or k == first:
                    return v.strip()
                if k == "#default":
                    default = v.strip()
            return default if default is not None else last
        if key == "#tag":
            attrs = {}
            for part in parts[1:]:
                k, v, _ = self.named(part, frame)
                if k:
                    attrs[k.lower()] = v.strip().strip("\"'")
            inner = self.expand(parts[0], frame) if parts else None
            name = first.lower()
            if name in EXTENSION:
                return self.tag(name, attrs, inner)
            return f"<{name}" + "".join(f' {k}="{v}"' for k, v in attrs.items()) + f">{inner or ''}</{name}>"
        if key == "#mermaid":
            return self.put("pre", self.raw(first), "mermaid")
        if key in ("lc", "uc"):
            return first.lower() if key == "lc" else first.upper()
        if key in ("lcfirst", "ucfirst"):
            return (first[:1].lower() if key == "lcfirst" else first[:1].upper()) + first[1:]
        if key in ("urlencode", "anchorencode"):
            return urllib.parse.quote_plus(first) if key == "urlencode" else anchor(first)
        if key in ("fullurl", "canonicalurl", "localurl"):
            return self.site.url(norm(first)) + (f"?{arg(0)}" if parts else "")
        if key in ("ns", "nse"):
            return self.site.namespaces.get(first.strip().lower(), "")
        if key == "displaytitle":
            self.display = first
            return ""
        if key in ("pagename", "fullpagename", "pagenamee", "fullpagenamee"):
            return norm(first)
        if key in ("basepagename", "subpagename", "rootpagename"):
            t = norm(first)
            return {"basepagename": t.rpartition("/")[0] or t, "subpagename": t.rpartition("/")[2], "rootpagename": t.partition("/")[0]}[key]
        if key == "talkpagename":
            return "Talk:" + norm(first)
        if key in ("int", "formatnum", "padleft", "padright", "plural", "msg", "raw", "#titleparts", "#language"):
            return first
        return ""  # #translation, #expr, #time, DEFAULTSORT and what else gives no text here

    def call(self, head: str, written: str, args: dict) -> str:
        """A template, or a page that is included in this one."""
        if head.startswith(":"):
            return self.other(norm(head[1:]), written, args)
        ns, name = self.site.namespace(head)
        if ns == "Special":
            return self.site.special(self, name, args) if self.site.special else ""
        if ns and ns != "Template":
            return self.other(f"{ns}:{name}", written, args)
        if name in self.site.handlers:
            return self.site.handlers[name](self, args)
        return self.include(self.site.templates.get(name), written, args)

    def other(self, title: str, written: str, args: dict) -> str:
        """Another page inside this one. The title that it gives itself is not the title of this page."""
        display = self.display
        try:
            return self.include(self.site.pages.get(title), written, args)
        finally:
            self.display = display

    def include(self, source: str | None, written: str, args: dict) -> str:
        if source is None:  # no such template: MediaWiki shows a red link, and what was written is the better text
            self.unknown.add(written.strip())
            return OPEN + written + "".join("|" + (args["\0"].get(k) or v) for k, v in args.items() if k != "\0") + SHUT
        only = re.findall(r"(?is)<onlyinclude>(.*?)</onlyinclude>", source)
        old, self.frame = self.frame, args
        try:
            text = self.strip("".join(only) if only else source, include=True)
        finally:
            self.frame = old
        return self.expand(parse(text), args)

    # ---- HTML in the markup

    def html(self, text: str) -> str:
        """The HTML that MediaWiki allows becomes markup or marks; tags of layout go."""
        text = CODETAG.sub(lambda m: self.code(m[2]), text)
        while True:
            new = LISTTAG.sub(self.list_tag, QUOTETAG.sub(lambda m: self.put("quote", m[1]), text))
            if new == text:
                break
            text = new
        text = re.sub(r"(?is)<dt\b[^<>]*>(.*?)(?=</dt\s*>|<d[dt]\b|</dl\s*>|$)", lambda m: f"\n\n{B1}{m[1].strip()}{B0}\n\n", text)
        text = re.sub(r"(?i)</?(?:dl|dd|dt|p)\b[^<>]*>", "\n\n", text)
        text = re.sub(r"(?i)<hr\b[^<>]*>", "\n----\n", text)
        text = re.sub(r"(?is)<h([1-6])\b[^<>]*>(.*?)</h\1\s*>", lambda m: "\n{0} {1} {0}\n".format("=" * int(m[1]), " ".join(m[2].split())), text)
        text = re.sub(r"(?i)<br\b[^<>]*>", BR, text)
        text = re.sub(r"(?is)<abbr\b([^<>]*)>(.*?)</abbr\s*>",
                      lambda m: m[2] + (f" ({t})" if (t := attributes(m[1]).get("title", "")) and t != m[2] else ""), text)
        for tags, start, end in (("b|strong", B1, B0), ("i|em|dfn", I1, I0), ("s|strike|del", S1, S0)):
            text = re.sub(rf"(?i)<(?:{tags})\b[^<>]*>", start, text)
            text = re.sub(rf"(?i)</(?:{tags})\s*>", end, text)
        text = re.sub(r"(?is)<q\b[^<>]*>(.*?)</q\s*>", r'"\1"', text)
        return ANYTAG.sub("", text)

    def code(self, inner: str) -> str:
        """What stands between <code> and </code>."""
        if any(self.items[int(t[1])].kind in BLOCKS for t in TOKEN.finditer(inner)):
            return inner
        if link := re.fullmatch(r"\s*\[\[([^\[\]|]+)(?:\|([^\[\]]*))?\]\]\s*", inner):  # a link that is code: code that is a link
            return f"[[{link[1]}|" + self.put("code", self.plain(link[2] or link[1])) + "]]"
        if link := re.fullmatch(r"\s*\[(" + PROTOCOL + r"[^\s\[\]]+)[ \t]+([^\]\n]+)\]\s*", inner):
            return f"[{link[1]} " + self.put("code", self.plain(link[2])) + "]"
        code = self.plain(inner)
        if "\n" in code.strip():
            return self.put("pre", textwrap.dedent(code))
        return self.put("code", code)

    def list_tag(self, m: re.Match) -> str:
        items = [re.sub(r"(?i)</li\s*>", "", x).strip("\n") for x in re.split(r"(?i)<li\b[^<>]*>", m[3])[1:]]
        if not items:
            return m[3]
        start = attributes(m[2]).get("start", "")
        return self.put("list", data=(m[1].lower() == "ol", int(start) if start.isdigit() else 1, items))

    # ---- blocks

    def render(self, text: str, pre: bool = True) -> list[tuple[str, list[str]]]:
        """Markup as blocks: (kind, lines of Markdown). pre: a line that starts with a space is code."""
        self.nested += 1
        try:
            return self.blocks(self.html(text), pre)
        finally:
            self.nested -= 1

    def blocks(self, text: str, pre: bool) -> list[tuple[str, list[str]]]:
        out: list[tuple[str, list[str]]] = []
        para: list[str] = []
        lines = text.split("\n")

        def flush() -> None:
            if para:
                self.paragraph("\n".join(para), out)
                para.clear()

        i = 0
        while i < len(lines):
            line = lines[i]
            s = line.strip()
            if not s:
                flush()
                i += 1
            elif TABLE.match(line):
                flush()
                j, depth = i, 0
                while j < len(lines):
                    t = lines[j].strip().lstrip(":").strip()
                    depth += t.startswith("{|") - t.startswith("|}")
                    if depth == 0:
                        break
                    j += 1
                out.extend(self.table(lines[i + 1:j]))
                i = j + 1
            elif line[0] == "=" and s[-1] == "=" and self.heading(s, out, flush):
                i += 1
            elif line.startswith("----"):
                flush()
                out.append(("hr", ["---"]))
                if rest := line.lstrip("-").strip():
                    para.append(rest)
                i += 1
            elif line[0] in "*#:;":
                flush()
                j = i
                while j < len(lines) and lines[j][:1] in ("*", "#", ":", ";") and not TABLE.match(lines[j]):
                    j += 1
                out.extend(self.lists(lines[i:j]))
                i = j
            elif pre and line[0] == " " and not self.only_blocks(s):
                flush()
                code = []
                while i < len(lines) and lines[i].startswith(" ") and (
                        lines[i].strip() or (i + 1 < len(lines) and lines[i + 1].startswith(" ") and lines[i + 1].strip())):
                    code.append(lines[i][1:])
                    i += 1
                if self.sentences(code):
                    self.paragraph(BR.join(l.strip() for l in code if l.strip()), out)
                elif block := fence(self.plain("\n".join(code))):
                    out.append(block)
            else:
                para.append(s)
                i += 1
        flush()
        return self.together(out)

    @staticmethod
    def together(blocks: list[tuple[str, list[str]]]) -> list[tuple[str, list[str]]]:
        """Bullet lists with only an empty line between them are one list: that is how they look on the wiki too."""
        out: list[tuple[str, list[str]]] = []
        for kind, lines in blocks:
            if kind == "list" and out and out[-1][0] == "list" and lines[0].startswith("- ") and out[-1][1][0].startswith("- "):
                before = out.pop()[1]
                lines = [*before, *([""] if "" in before or "" in lines else []), *lines]
            elif kind == "list" and lines[0].startswith("1. "):
                k = len(out)
                while k and out[k - 1][0] in ("code", "quote"):
                    k -= 1
                if 0 < k < len(out) and out[k - 1][0] == "list" and re.match(r"\d+\. ", out[k - 1][1][0]):
                    # numbered steps with only code or a note between them: the steps go on, and the code belongs to its step
                    merged = list(out[k - 1][1])
                    last = max(int(m[1]) for l in merged if (m := re.match(r"(\d+)\. ", l)))
                    pad = " " * (len(str(last)) + 2)
                    for _, inner in out[k:]:
                        merged += ["", *(pad + l if l else "" for l in inner)]
                    merged.append("")
                    extra = ""
                    for l in lines:
                        if m := re.match(r"(\d+)\. ", l):
                            number = str(int(m[1]) + last)
                            extra = " " * (len(number) - len(m[1]))
                            merged.append(number + l[len(m[1]):])
                        else:
                            merged.append(extra + l if l else "")
                    del out[k - 1:]
                    lines = merged
            out.append((kind, lines))
        return out

    def sentences(self, lines: list[str]) -> bool:
        """Lines that start with a space are code on a wiki. Is this text that got such a space, with things in it that code can't hold?"""
        text = "\n".join(lines)
        kinds = {self.items[int(m[1])].kind for m in TOKEN.finditer(text)}
        return bool(kinds & {"link", "ref", *BLOCKS} or re.search(r"\[\[(?!\s)[^\[\]]+\]\]|\[" + PROTOCOL + r"[^\s\[\]]+[ \t]+[^\]\n]+\]", text))

    def only_blocks(self, text: str) -> bool:
        return not TOKEN.sub("", text).strip() and all(self.items[int(m[1])].kind in BLOCKS for m in TOKEN.finditer(text))

    def paragraph(self, text: str, out: list) -> None:
        """Text that can hold blocks (code, a note): they come between the paragraphs."""
        pos = 0
        for m in TOKEN.finditer(text):
            it = self.items[int(m[1])]
            if it.kind in BLOCKS:
                self.words(text[pos:m.start()], out)
                out.extend(self.block(it))
                pos = m.end()
        self.words(text[pos:], out)

    def words(self, text: str, out: list) -> None:
        md = self.inline(text)
        for chunk in re.split(r"(?:\s*" + BR + r"\s*){2,}", md):  # two line breaks: a new paragraph
            chunk = re.sub(r"\s*" + BR + r"\s*", BR, chunk).strip(BR + " ")
            if chunk:
                out.append(("para", [line_start(l) for l in chunk.replace(BR, "\\\n").split("\n")]))

    def block(self, it: Item) -> list[tuple[str, list[str]]]:
        if it.kind == "pre":
            b = fence(it.text or "", it.lang)
            name = span(str(it.data)) if it.data else ""  # the file that the code is in
            if b and name:
                return [("code", [name, *b[1]])]
            return [b] if b else [("para", [name])] if name else []
        if it.kind == "quote":
            lines = join(self.render(it.text or ""))
            return [("quote", [f"> {l}" if l else ">" for l in lines])] if lines else []
        if it.kind == "div":
            return self.render(it.text or "")
        if it.kind == "list":
            ordered, start, items = it.data
            return [("list", self.listing(ordered, start, [self.render(x, pre=False) for x in items]))]
        return [("refs", [REFS])]

    def heading(self, line: str, out: list, flush: Callable[[], None]) -> bool:
        level = min(len(line) - len(line.lstrip("=")), len(line) - len(line.rstrip("=")), 6)
        text = line[level:len(line) - level].strip()
        if not text:
            return False
        flush()
        md = " ".join(self.inline(text, heading=True).replace(BR, " ").split())
        if md and self.nested > 1:  # inside a note or a cell there are no headings
            out.append(("para", [f"**{md}**"]))
        elif md:
            self.headings.append((level, md))
            out.append(("heading", [f"{HEAD}{level}{HEAD}{md}"]))
        return True

    def lists(self, lines: list[str]) -> list[tuple[str, list[str]]]:
        """Lines that start with * # : ; as MediaWiki nests them."""
        kinds = {"*": "ul", "#": "ol", ":": "dl", ";": "dl"}
        roots: list[tuple[str, list]] = []
        stack: list[tuple[str, list]] = []  # the open lists: (kind, items); an item is [tag, text, lists in it]
        before = ""
        for line in lines:
            prefix = re.match(r"[*#:;]+", line)[0]
            text = line[len(prefix):].strip()
            same = 0
            while same < min(len(prefix), len(before)) and kinds[prefix[same]] == kinds[before[same]]:
                same += 1
            del stack[same:]
            for k in range(same, len(prefix)):
                new = (kinds[prefix[k]], [])
                if k == 0:
                    roots.append(new)
                else:
                    if not stack[-1][1]:
                        stack[-1][1].append(["li", "", []])
                    stack[-1][1][-1][2].append(new)
                stack.append(new)
            items = stack[-1][1]
            if prefix[-1] == ";":
                term, colon, rest = text, "", ""
                if m := re.search(r":(?!//)", TOKEN.sub(lambda t: "\ue0ff" * len(t[0]), re.sub(r"\[\[.*?\]\]|\[[^\]]*\]", lambda t: "\ue0ff" * len(t[0]), text))):
                    term, colon, rest = text[:m.start()].strip(), ":", text[m.end():].strip()
                items.append(["dt", term, []])
                if colon and rest:
                    items.append(["dd", rest, []])
            else:
                items.append(["dd" if prefix[-1] == ":" else "li", text, []])
            before = prefix
        out = []
        for kind, items in roots:
            out.extend(self.tree(kind, items))
        return out

    def tree(self, kind: str, items: list) -> list[tuple[str, list[str]]]:
        if kind == "dl":  # indented text and terms: Markdown has neither, they are paragraphs
            out: list[tuple[str, list[str]]] = []
            for tag, text, inside in items:
                if text:
                    self.paragraph(B1 + text + B0 if tag == "dt" else text, out)
                for k, sub in inside:
                    out.extend(self.tree(k, sub))
            return out
        rendered = []
        for _, text, inside in items:
            blocks: list[tuple[str, list[str]]] = []
            if text:
                self.paragraph(text, blocks)
            for k, sub in inside:
                blocks.extend(self.tree(k, sub))
            rendered.append(blocks)
        return [("list", self.listing(kind == "ol", 1, rendered))]

    def listing(self, ordered: bool, start: int, items: list[list[tuple[str, list[str]]]]) -> list[str]:
        lines: list[str] = []
        loose_before = False
        for n, blocks in enumerate(items, start):
            marker = f"{n}. " if ordered else "- "
            body = join(blocks, tight=True) or [""]
            loose = "" in body
            if lines and (loose or loose_before):
                lines.append("")
            lines.append((marker + body[0]).rstrip())
            lines.extend(" " * len(marker) + l if l else "" for l in body[1:])
            loose_before = loose
        return lines

    def table(self, lines: list[str]) -> list[tuple[str, list[str]]]:
        """The lines between {| and |}."""
        rows: list[list] = []
        row = cell = caption = None
        depth = 0
        for line in lines:
            s = line.strip()
            if depth or (s.startswith("{|") and cell is not None):  # a table in a cell
                depth += s.startswith("{|") - s.startswith("|}")
                cell[2].append(line)
            elif s.startswith("|}"):
                break
            elif s.startswith("|+"):
                cell = caption = [False, {}, [self.cell_start(s[2:])[1]]]
            elif s.startswith("|-"):
                row = cell = None
            elif s[:1] in ("|", "!"):
                if row is None:
                    row = []
                    rows.append(row)
                for part in re.split(r"\|\||!!" if s[0] == "!" else r"\|\|", s[1:]):
                    attrs, text = self.cell_start(part)
                    cell = [s[0] == "!", attrs, [text]]
                    row.append(cell)
            elif cell is not None:
                cell[2].append(line)
        rows = [r for r in rows if r]
        if len(rows) == 1 and len(rows[0]) == 1 and not caption:  # one cell is a box, not a table
            return self.render("\n".join(rows[0][0][2]))
        out: list[tuple[str, list[str]]] = []
        if caption and (text := self.cell("\n".join(caption[2]))):
            out.append(("para", [text if "*" in text else f"*{text}*"]))
        if rows and all(len(r) == 1 and not r[0][0] for r in rows):  # one column and no heading: a list
            items = [b for r in rows if (b := self.render("\n".join(r[0][2]), pre=False))]
            return out + ([("list", self.listing(False, 1, items))] if items else [])
        grid: list[list[tuple[bool, str]]] = []
        hanging: dict[int, list] = {}  # column -> [rows it still spans, the cell]
        for r in rows:
            cells: list[tuple[bool, str]] = []

            def carry() -> None:
                while len(cells) in hanging:
                    left = hanging[len(cells)]
                    left[0] -= 1
                    if not left[0]:
                        del hanging[len(cells)]
                    cells.append(left[1])

            for head, attrs, body in r:
                carry()
                text = self.cell("\n".join(body))
                wide, high = (int(v) if (v := attrs.get(k, "")).isdigit() else 1 for k in ("colspan", "rowspan"))
                for k in range(max(wide, 1)):
                    one = (head, "" if k else text)
                    if high > 1:
                        hanging[len(cells)] = [high - 1, one]
                    cells.append(one)
            carry()
            grid.append(cells)
        grid = [cells for cells in grid if any(t for _, t in cells)]
        if not grid:
            return out
        width = max(map(len, grid))
        grid = [cells + [(False, "")] * (width - len(cells)) for cells in grid]
        keep = [k for k in range(width) if any(cells[k][1] for cells in grid)]  # a column with nothing in it goes
        grid, width = [[cells[k] for k in keep] for cells in grid], len(keep)
        top = [t for _, t in grid.pop(0)] if all(h for h, _ in grid[0]) else []
        def line(texts: list[str]) -> str:
            return "|" + "".join(f" {t} |" if t else " |" for t in texts + [""] * (width - len(texts)))

        md = [line(top), "|" + "---|" * width]
        md.extend(line([f"**{t}**" if h and t else t for h, t in cells]) for cells in grid)
        out.append(("table", md))
        return out

    def cell_start(self, part: str) -> tuple[dict[str, str], str]:
        """attributes | text of a cell."""
        a, bar, b = part.partition("|")
        return (attributes(a), b) if bar and "[[" not in a else ({}, part)  # as MediaWiki: whatever stands before the first bar

    def cell(self, text: str) -> str:
        """What is in a cell, on one line. Markdown has no lists or code blocks in a table: lines are kept apart with <br>."""
        apart = text.lstrip(" \t").startswith("\n")  # the cell starts on a line of its own: it can be a heading or a list
        text = self.html(text.strip())
        if not text:
            return ""
        if "\n" not in text and not (apart and re.match(r"=|[*#:;]|----", text)) and not any(self.items[int(m[1])].kind in BLOCKS for m in TOKEN.finditer(text)):
            md = self.inline(text, cell=True)
            return re.sub(r"\s*" + BR + r"\s*", "<br>", md.strip(BR + " "))
        self.nested += 1
        try:
            blocks = self.blocks(text, False)
        finally:
            self.nested -= 1
        parts = []
        for kind, lines in blocks:
            if kind == "code":
                k = next(n for n, l in enumerate(lines) if l.startswith(TICK * 3))
                parts.append("<br>".join([*lines[:k], *(span(l) for l in lines[k + 1:-1] if l.strip())]))
            elif kind == "quote":
                parts.append("<br>".join(l[1:].strip() for l in lines if l.strip("> ")))
            else:
                parts.append("<br>".join(l.strip()[:-1] if l.endswith("\\") and not l.endswith("\\\\") else l.strip() for l in lines if l.strip()))
        return pipes("<br>".join(p for p in parts if p))

    # ---- the text of a line

    def inline(self, text: str, cell: bool = False, heading: bool = False, label: bool = False) -> str:
        text = " ".join(quotes(l.strip()) for l in text.split("\n"))
        return emphasis(self.scan(text, cell, heading, label), plain=heading)

    def scan(self, text: str, cell: bool, heading: bool, label: bool) -> str:
        out: list[str] = []
        pos = 0

        def words(to: int) -> None:
            if to > pos:
                out.append(esc(html.unescape(text[pos:to]), cell))

        while m := SCAN.search(text, pos):
            words(m.start())
            pos = m.end()
            if m["token"]:
                out.append(self.token(self.items[int(m[0][1:-1])], cell, heading, label))
            elif m["link"]:
                end = text.find("]]", pos)
                inner = text[pos:end] if end >= 0 else ""
                if "[[" in inner and self.site.namespace(inner.partition("|")[0].strip())[0] in ("File", "Image"):  # links in the words under a picture
                    depth, k = 1, pos
                    while depth and (n := re.compile(r"\[\[|\]\]").search(text, k)):
                        depth += 1 if n[0] == "[[" else -1
                        k = n.end()
                    end = k - 2 if not depth else -1
                    inner = text[pos:end] if end >= 0 else ""
                if end < 0 or "[[" in inner and not inner.lstrip(": ").lower().startswith(("file:", "image:")) or not inner.strip():
                    out.append("\\[\\[")
                    continue
                pos = end + 2
                if text[pos:pos + 1] == "]" and inner.count("[") > inner.count("]"):  # [[page|[words]]]: the first ] is of the words
                    inner, pos = inner + "]", pos + 1
                trail = re.compile(r"[a-z]+").match(text, pos)
                md, used = self.wikilink(inner, trail[0] if trail else "", cell, heading, label)
                out.append(md)
                if used and trail:
                    pos = trail.end()
            elif m["ext"]:
                url = html.unescape(m["url"])
                url = "https:" + url if url.startswith("//") else re.sub(r"^[A-Za-z][A-Za-z0-9+.-]*:", lambda s: s[0].lower(), url)
                words_of_link = m["label"].strip()
                if not label and url.startswith(self.site.base) and "?" not in url:  # a page of the wiki, written as its address
                    title, _, fragment = urllib.parse.unquote(url[len(self.site.base):]).partition("#")
                    ns, name = self.site.namespace(title)
                    self.links.append((ns, name, " ".join(fragment.replace("_", " ").split())))
                    out.append(LA + (self.scan(words_of_link, cell, heading, True) if words_of_link else esc(url, cell)) + f"{LB}{len(self.links) - 1}{LC}")
                elif label:
                    out.append(self.scan(words_of_link, cell, heading, True) if words_of_link else esc(url, cell))
                elif words_of_link:
                    out.append("[" + self.scan(words_of_link, cell, heading, True) + "](" + link_url(url) + ")")
                else:
                    out.append(f"<{link_url(url)}>")
            elif m["bare"]:
                url = html.unescape(m[0])
                cut = len(url.rstrip(".,;:!?'" if "(" in url else ".,;:!?')"))
                url, rest = url[:cut], url[cut:]
                out.append(esc(url, cell) if label else f"<{link_url(url)}>")
                out.append(esc(rest, cell))
            elif m["mark"]:
                c = m[0]
                out.append("\\{\\{" if c == OPEN else "\\}\\}" if c == SHUT else " " if c == BR and (heading or label) else c)
        words(len(text))
        return "".join(out)

    def token(self, it: Item, cell: bool, heading: bool, label: bool) -> str:
        if it.kind == "nowiki":
            return esc(it.text or "", cell)
        if it.kind == "code":
            return span(it.text or "", cell)
        if it.kind == "link":
            code = span(it.text or "", cell)
            return code if label or heading or not code else f"[{code}]({link_url(str(it.data))})"
        if it.kind == "ref":
            return "" if heading else self.note(it)
        if it.kind == "pre":  # a block where only a line can be
            return ("<br>" if cell else " ").join(span(l, cell) for l in (it.text or "").split("\n") if l.strip())
        if it.kind in ("quote", "div"):
            return self.inline(self.html(it.text or ""), cell, heading, label)
        if it.kind == "list":
            return "; ".join(self.inline(self.html(x), cell, heading, label) for x in it.data[2])
        return ""

    def wikilink(self, inner: str, trail: str, cell: bool, heading: bool, label: bool) -> tuple[str, bool]:
        """[[target|words]]. Gives the Markdown, and whether the letters right after it belong to it."""
        target, bar, words = inner.partition("|")
        target = urllib.parse.unquote(html.unescape(PRIVATE.sub("", target))).strip()
        shown = target.lstrip(":").strip()
        if not shown or re.search(r"[\[\]{}<>\n]", shown):
            return esc("[[" + PRIVATE.sub("", inner) + "]]", cell), False
        ns, name = self.site.namespace(shown)
        if ns == "Special" and name.lower().startswith("mylanguage/"):  # the page in the reader's language: here, the page
            ns, name = self.site.namespace(name[len("mylanguage/"):])
        if ns in ("File", "Image", "Media") and not target.startswith(":"):
            return ("" if heading or label else self.image(name, words, cell)), False
        if ns == "Category" and not target.startswith(":"):
            if name not in self.categories:
                self.categories.append(name.partition("#")[0].strip())
            return "", False
        md = (self.scan(words, cell, heading, True) if words.strip() else esc(shown, cell)) + esc(trail, cell)
        if label:
            return md, True
        prefix, colon, rest = shown.partition(":")
        if colon and not ns and prefix.strip().lower() in self.site.interwiki:
            page, _, fragment = rest.strip().partition("#")
            url = self.site.interwiki[prefix.strip().lower()] % urllib.parse.quote(page.strip().replace(" ", "_"), safe="/:@!$*,;~-._")
            return f"[{md}]({link_url(url)}{'#' + anchor(fragment) if fragment else ''})", True
        page, _, fragment = name.partition("#")
        self.links.append((ns, norm(page), fragment.strip()))
        return f"{LA}{md}{LB}{len(self.links) - 1}{LC}", True

    def image(self, name: str, options: str, cell: bool) -> str:
        """No pictures: a link to the picture's page on the wiki, and the words under it."""
        alt = words = ""
        for part in re.split(r"\|(?![^\[]*\]\])", options):
            part = part.strip()
            if re.match(r"(?i)link\s*=", part):  # a picture that is a button: an icon
                return ""
            if m := re.match(r"(?i)alt\s*=(.*)", part):
                alt = m[1].strip()
            elif part and not IMAGE_OPTION.match(part):
                words = part
        if re.search(r"(?i)logo", name):  # a logo says nothing
            return ""
        plain = words and not re.search(r"\[|" + TL, words)
        shown = self.scan(words if plain else alt or name, cell, False, True)
        md = f"[Image: {shown}]({link_url(self.site.url('File:' + name))})"
        if words and not plain:
            md += " " + self.scan(words, cell, False, False)
        return BR + md + BR if cell else BR + BR + md + BR + BR  # it stands apart from the text around it

    def note(self, it: Item) -> str:
        """A footnote: [^1], and its text at the end of the page."""
        name, group = it.data[0], it.data[1]
        key = (group, name) if name else (group, "", len(self.notes))
        if key not in self.notes:
            n = sum(k[0] == group for k in self.notes) + 1
            self.notes[key] = [(re.sub(r"\W+", "", group) + "-" if group else "") + str(n), None]
        if it.text and it.text.strip() and self.notes[key][1] is None:
            self.notes[key][1] = it
        return f"[^{self.notes[key][0]}]"

    # ---- the whole page

    def finish(self, blocks: list[tuple[str, list[str]]]) -> str:
        text = "\n".join(join(blocks))
        done: dict[str, str] = {}
        while len(done) < len(self.notes):  # a footnote can hold another one
            for key, (label, it) in list(self.notes.items()):
                if label not in done:
                    it = it or self.listed.get(key[:2])
                    done[label] = ""
                    if it is not None:
                        src = self.expand(parse(self.strip(it.text or "", it.data[3])), it.data[2])
                        done[label] = " ".join(self.inline(self.html(src)).replace(BR, " ").split())
        notes = "\n".join(f"[^{label}]: {md}" for label, md in done.items() if md)
        for label, md in done.items():
            if not md:
                text = text.replace(f"[^{label}]", "")
        if REFS in text:
            text = text.replace(REFS, notes or EMPTY, 1).replace(REFS, EMPTY)
        elif notes:
            text += "\n\n" + notes
        lines = text.split("\n")
        for i, line in enumerate(lines):  # a heading over nothing but what was taken away goes too
            if line == EMPTY:
                above = next((j for j in range(i - 1, -1, -1) if lines[j].strip()), None)
                below = next((l for l in lines[i + 1:] if l.strip()), HEAD)
                if above is not None and lines[above].startswith(HEAD) and below.startswith(HEAD):
                    lines[above] = EMPTY
        lines = [l for l in lines if l != EMPTY]
        while True:  # a heading with nothing under it says nothing, unless it is a link itself
            heads = [(i, int(l[1:].split(HEAD, 1)[0])) for i, l in enumerate(lines) if l.startswith(HEAD)]
            drop = set()
            for k, (i, level) in enumerate(heads):
                end, below = (heads[k + 1][0], heads[k + 1][1]) if k + 1 < len(heads) else (len(lines), 0)
                if below <= level and not any(l.strip() for l in lines[i + 1:end]) and "](" not in lines[i] and LA not in lines[i]:
                    number = re.match(r"\d+(?=\.? )", lines[i][1:].split(HEAD, 1)[1])  # "2 Setup" stays above "2.1 First step"
                    if not (number and below == level and lines[end][1:].split(HEAD, 1)[1].startswith(number[0] + ".")):
                        drop.add(i)
            if not drop:
                break
            lines = [l for i, l in enumerate(lines) if i not in drop]
        shift = 2 - min((level for level, _ in self.headings), default=2)
        for i, line in enumerate(lines):
            if line.startswith(HEAD):
                level, md = line[1:].split(HEAD, 1)
                lines[i] = "#" * max(2, min(6, int(level) + shift)) + " " + md
        return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip("\n") + "\n"
