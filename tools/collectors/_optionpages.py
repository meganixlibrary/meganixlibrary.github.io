"""Pages for the options of a module system (NixOS, Home Manager), made from the options.json of Nixpkgs' nixosOptionsDoc.

There is one page for each group of options that belong together, such as everything of one service, and on it one
heading for each option, which is the option's full name in backticks, so that <name> and * show as they are. Under the heading, always in this order and form:
the description, the type, the default, the example, related packages, and the files that declare the option.

An option is on the page of the longest start of its name that has a page: services.openssh.settings.Ciphers is in
services/openssh.md. A part of a name like <name> or * is not in that path.
"""
from __future__ import annotations

import dataclasses
import re
from collections import Counter
from collections.abc import Callable, Collection, Iterable

from common import MAX_PAGE, Collector, safe_path, slug

from _nixbuild import nix_build  # noqa: F401  (the collectors take it from here)
from _renderdocs import Dialect, convert, fenced, inline_code, relative

LIMIT = MAX_PAGE - 3000   # room for the title and the list of parts
PLACEHOLDER = re.compile(r"<[^<>]*>|\*")
MODULAR = re.compile(r"<imports = \[ (.+) \]>")   # a "modular service": its options exist where the service is imported
MODULAR_FOLDER = "modular-services"
REF = re.compile(r"\[((?:[^\]\\]|\\.)*)\]\(OPTREF(\d{6})\)")


@dataclasses.dataclass
class Option:
    name: str
    loc: tuple[str, ...]
    data: dict
    ident: str                      # the id of the option in upstream's manual, such as opt-users.users._name_.shell
    path: tuple[str, ...] = ()      # what the pages are made of: loc without <name> and *
    text: str = ""
    size: int = 0                   # of the text, once its links are written out
    page: str = ""
    anchor: str = ""


@dataclasses.dataclass
class Page:
    prefix: tuple[str, ...]
    options: list[Option]
    below: list["Page"] = dataclasses.field(default_factory=list)
    part: bool = False              # cut off from the page above, because that one was too long

    @property
    def title(self) -> str:
        """The start of the names of the options on this page, with <name> and * where the names have them."""
        prefix, lead = self.prefix, []
        if prefix[0] == MODULAR_FOLDER:
            if len(prefix) == 1:
                return "modular services"
            lead, prefix = [f"<imports = [ {prefix[1]} ]>"], prefix[2:]
        parts, taken = list(prefix), []
        for p in self.options[0].loc[len(lead) :] if self.options else ():
            if sum(not PLACEHOLDER.fullmatch(t) for t in taken) == len(prefix):
                break
            taken.append(p)
        if tuple(t for t in taken if not PLACEHOLDER.fullmatch(t)) == tuple(prefix):
            parts = taken
        return ".".join(lead + [p if PLACEHOLDER.fullmatch(p) or re.fullmatch(r"[\w'+-]+", p) else '"' + p + '"' for p in parts])

    @property
    def path(self) -> str:
        return safe_path("/".join(re.sub(r"[/\s]+", "-", p) for p in self.prefix))

    def all(self) -> Iterable["Page"]:
        yield self
        for b in self.below:
            yield from b.all()


def xml_id(name: str) -> str:
    """The id nixos-render-docs gives an option in a manual, without its prefix."""
    return re.sub(r'[*<> \[\]:"]', "_", name)


def options_of(data: dict[str, dict], prefix: str = "opt-") -> list[Option]:
    return [Option(name, tuple(o["loc"]), o, prefix + xml_id(name)) for name, o in data.items()]


def order(o: Option) -> list:
    """As in upstream's manual: enable first, then package, then by name."""
    return [(0 if p.startswith("enable") else 1 if p.startswith("package") else 2, p) for p in o.loc]


def link_text(text: str) -> str:
    return re.sub(r"([\\\[\]*<`]|(?<![A-Za-z0-9])_|_(?![A-Za-z0-9]))", r"\\\1", text)


def code_like(text: str) -> bool:
    """A value that is marked as Markdown, but is Nix code of several lines."""
    t = text.strip()
    return "\n" in t and (t.split("\n", 1)[0].strip() in ("{", "[", "''") or bool(re.match(r"if\s.+\sthen\s", t)))


def block(o: Option, md: dict[str, str], lines: dict[str, str], declared: Callable[[object], tuple[str, str]]) -> str:
    d = o.data
    assert "`" not in o.name, o.name
    out = [f"## `{o.name}`"]   # as code: a name can hold <name>, * and __, which Markdown would take for something else
    if d.get("description"):
        out.append(md[d["description"]])
    if (kind := d.get("type", "").strip("\n")) and "\n" not in kind:
        out.append(f"**Type:** {inline_code(kind)}" + (" (read only)" if d.get("readOnly") else ""))
    elif kind:   # a few types are a text of several lines
        out += ["**Type:**" + (" (read only)" if d.get("readOnly") else ""), fenced(kind)]
    for key in ("default", "example"):
        if v := d.get(key):
            assert v.get("_type") in ("literalExpression", "literalMD"), (o.name, v)
            code = v["_type"] == "literalExpression" or code_like(v["text"])
            out += [f"**{key.capitalize()}:**", fenced(v["text"].strip("\n"), "nix") if code else lines[v["text"]]]
    if d.get("relatedPackages"):
        out += ["**Related packages:**", md[d["relatedPackages"]]]
    if d.get("declarations"):
        out.append("**Declared in:** " + ", ".join(f"[{link_text(t)}]({u})" if u else link_text(t) for t, u in dict.fromkeys(map(declared, d["declarations"]))))
    return "\n\n".join(x for x in out if x) + "\n"


def lay_out(options: list[Option], split: Collection[str]) -> list[Page]:
    """The pages, as one tree for each first word of the option names."""

    def size(opts: Iterable[Option]) -> int:
        return sum(o.size + 1 for o in opts)

    def page(prefix: tuple[str, ...], opts: list[Option], part: bool = False) -> Page:
        n = len(prefix)
        if size(opts) <= LIMIT and not (n == 1 and prefix[0] in split):
            return Page(prefix, opts, [], part)
        own, groups = [], {}
        for o in opts:
            if len(o.path) <= n:
                own.append(o)
            else:
                groups.setdefault(o.path[n], []).append(o)
        for k in [k for k, g in groups.items() if len(g) == 1 and len(g[0].path) == n + 1]:
            own += groups.pop(k)
        out = []
        if n > 1:   # one group that is too long: its largest parts go out until the rest fits, with the list of those parts
            for k in sorted(groups, key=lambda k: (-size(groups[k]), k)):
                if size(own) + sum(size(g) for j, g in groups.items() if j not in out) + sum(2 * len(".".join(prefix + (j,))) + 50 for j in out) <= LIMIT:
                    break
                out.append(k)
        if n == 1 or len(out) > max(4, len(groups) // 2):   # the first word, or a group that is a collection: everything below it is a page
            out = sorted(groups)
        keep = sorted(own + [o for k, g in groups.items() if k not in out for o in g], key=order)
        return Page(prefix, keep, [page(prefix + (k,), groups[k], n > 1) for k in sorted(out)], part)

    first: dict[str, list[Option]] = {}
    for o in options:
        first.setdefault(o.path[0], []).append(o)
    return [page((k,), first[k]) for k in sorted(first)]


def count(n: int) -> str:
    return f"{n:,} option" + ("" if n == 1 else "s")


def listed(p: Page, here: str, written: set[int], depth: int = 0) -> list[str]:
    """A line for the page and, further in, a line for each page below it."""
    own = [f"{'  ' * depth}- [{link_text(p.title)}]({relative(p.path, here)}): {count(len(p.options))}"] if p.options and id(p) in written else []
    return own + [l for b in p.below for l in listed(b, here, written, depth + (1 if own else 0))]


def part(p: Page, here: str, written: set[int]) -> str:
    """A line for a part of a page, with everything that is in it and below it."""
    pages = [x for x in p.all() if x.options and id(x) in written]
    n = sum(len(x.options) for x in pages)
    return f"- [{link_text(p.title)}]({relative(p.path, here)}): {count(n)}" + (f" on {len(pages)} pages" if len(pages) > 1 else "") if pages and pages[0] is p else ""


def write_pages(c: Collector, options: list[Option], *, dialect: Dialect, declared: Callable[[object], tuple[str, str]], url: Callable[[Page], str],
                heading: str, intro: str, split: Collection[str] = ("programs", "services", MODULAR_FOLDER), note: Callable[[Page], str] = lambda p: "",
                limit: int = 0) -> list[Page]:
    """Writes every page and the index. dialect.option and dialect.anchor are set here for the options themselves; what
    dialect.anchor was before stays in use for every other id."""
    options = sorted(options, key=order)
    for o in options:
        m = MODULAR.fullmatch(o.loc[0])
        o.path = ((MODULAR_FOLDER, m[1]) if m else ()) + tuple(p for p in o.loc[1 if m else 0 :] if not PLACEHOLDER.fullmatch(p)) or o.loc
    assert len({o.name for o in options}) == len(options)
    number = {id(o): i for i, o in enumerate(options)}
    by_name, by_id, other = {o.name: o for o in options}, {o.ident: o for o in options}, dialect.anchor
    for o in options:   # Home Manager's manual makes the id from the parts of the name; that differs when a part is in quotes
        by_id.setdefault(o.ident[: o.ident.index("opt-") + 4] + ".".join(map(xml_id, o.loc)), o)
    dialect.option = lambda name: f"OPTREF{number[id(by_name[name])]:06d}" if name in by_name else None
    dialect.anchor = lambda ident: (f"OPTREF{number[id(by_id[ident])]:06d}", by_id[ident].name) if ident in by_id else other(ident)
    texts = [t for o in options for t in (o.data.get("description") or "", o.data.get("relatedPackages") or "")]
    literal = [v["text"] for o in options for k in ("default", "example") if (v := o.data.get(k)) and v.get("_type") == "literalMD" and not code_like(v["text"])]
    md = convert(texts, dialect)
    lines = convert(literal, dataclasses.replace(dialect, breaks=True))   # a value keeps the lines it was written in
    for o in options:
        o.text = block(o, md, lines, declared)
        # a link to an option is at most this long: up from here, down to the deepest page it can be on, and its anchor
        o.size = len(o.text) + sum(3 * len(o.path) + len("/".join(t.path)) + len(slug(t.name)) + 10 for t in (options[int(m[2])] for m in REF.finditer(o.text)))
    tops = lay_out(options, split)
    pages = [p for t in tops for p in t.all() if p.options]
    if limit:
        pages = pages[:limit]
    written = {id(p) for p in pages}
    for p in pages:
        seen = Counter([slug(p.title)])
        for o in p.options:
            a = slug(o.name)
            o.page, o.anchor = p.path, a if not seen[a] else f"{a}-{seen[a]}"
            seen[a] += 1
    lists = index(c, tops, written, heading, intro, note)

    def links(text: str, here: str) -> str:
        def one(m: re.Match) -> str:
            o = options[int(m[2])]
            return f"[{m[1]}]({'' if o.page == here else relative(o.page, here)}#{o.anchor})" if o.page else m[1]
        return REF.sub(one, text)

    for p in pages:
        body = [f"# {link_text(p.title)}", note(p)]
        below = [l for b in p.below if (l := part(b, p.path, written))]
        if below and all(b.part for b in p.below):
            body.append("**Parts of this page:**\n\n" + "\n".join(below))
        elif below:
            found = lists[p.prefix[0]]
            see = ", ".join(f"[{link_text(span) if len(found) > 1 else 'the list'}]({relative(where, p.path)}#{anchor})" for where, anchor, span in found)
            body.append(f"More options under `{p.title}` are on their own pages: see {'the lists ' if len(found) > 1 else ''}{see}.")
        body += [links(o.text, p.path).rstrip("\n") for o in p.options]
        text = "\n\n".join(x for x in body if x) + "\n"
        assert len(text) <= MAX_PAGE, f"{p.path} is too long to be one page: {len(text)}"
        name = c.page(p.path, title=p.title, body=text, url=url(p), options=len(p.options), part_of=f"{Page(p.prefix[:-1], []).path}.md" if p.part else None)
        assert name == p.path, (name, p.path)
    return pages


def index(c: Collector, tops: list[Page], written: set[int], heading: str, intro: str, note: Callable[[Page], str]) -> dict[str, list[tuple[str, str, str]]]:
    """index.md with a line for each first word of the names, and under index/ the lists of all pages with their number
    of options. Gives, for each first word, where its list is: (page, anchor, letters) for each page the list is on."""
    sections = []   # (first word, heading, lines, letter)
    for t in tops:
        lines = listed(t, "index/x", written)
        if lines and len("\n".join(lines)) <= LIMIT:
            sections.append((t.prefix[0], t.title, lines, ""))
        elif lines:   # too many for one page: by the first letter of the second word
            by_letter: dict[str, list[str]] = {}
            for b in t.below:
                by_letter.setdefault(b.prefix[1][0].lower(), []).extend(listed(b, "index/x", written))
            for i, k in enumerate(sorted(by_letter)):
                sections.append((t.prefix[0], f"{t.title}: {k}", (lines[:1] if not i and t.options and id(t) in written else []) + by_letter[k], k))
    chunks: list[list[tuple]] = []
    for s in sections:
        last = chunks[-1] if chunks else []
        fits = sum(len("\n".join(x[2])) + len(x[1]) + 8 for x in last + [s]) <= LIMIT
        if last and fits and bool(last[-1][3]) == bool(s[3]) and (not s[3] or last[-1][0] == s[0]):
            last.append(s)
        else:
            chunks.append([s])
    where: dict[str, list[tuple[str, str, str]]] = {}
    for chunk in chunks:
        a, b = chunk[0], chunk[-1]
        name = a[1] if a is b else f"{a[1]} to {b[3] or b[1]}"
        path = safe_path("index/" + re.sub(r"[^\w.+-]+", "-", name.replace(" to ", "-")))
        body = [f"# {heading}: {name}"]
        for first, title, lines, letter in chunk:
            found = where.setdefault(first, [])
            if found and found[-1][0] == path:
                found[-1] = (path, found[-1][1], f"{found[-1][2].split(' to ')[0]} to {letter}")
            else:
                found.append((path, slug(f"Options under {title}"), letter))
            body += [f"## Options under {title}", "\n".join(lines)]
        assert c.page(path, title=f"{heading}: {name}", body="\n\n".join(body) + "\n", url=c.source.homepage, part_of="index.md") == path
    rows = ["| Options under | Pages | Options | List of the pages |", "|---|---|---|---|"]
    total_pages = total_options = 0
    for t in tops:
        ps = [p for p in t.all() if p.options and id(p) in written]
        if not ps:
            continue
        n = sum(len(p.options) for p in ps)
        total_pages, total_options = total_pages + len(ps), total_options + n
        name = f"[{link_text(t.title)}]({t.path}.md)" if t.options and id(t) in written else link_text(t.title)
        found = where[t.prefix[0]]
        lists = ", ".join(f"[{link_text(span) if len(found) > 1 else 'list'}]({path}.md#{anchor})" for path, anchor, span in found)
        rows.append(f"| {name}{' (' + note(t).rstrip('.') + ')' if note(t) else ''} | {len(ps):,} | {n:,} | {lists} |")
    body = f"# {heading}\n\n{intro.format(options=f'{total_options:,}', pages=f'{total_pages:,}').strip()}\n\n" + "\n".join(rows) + "\n"
    assert c.page("index", title=heading, body=body, url=c.source.homepage) == "index"
    return where
