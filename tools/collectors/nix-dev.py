#!/usr/bin/env python3
"""nix.dev: the tutorials, guides, concepts and reference pages of the official Nix documentation site.

Upstream writes MyST Markdown for Sphinx. What Sphinx would work out is worked out here: notes and other boxes are
quotes, code blocks lose their options (a caption stays as a line above the block), tables of contents are lists of
links, references by name are links, the glossary's terms are headings and included files are put in. The result
goes through pandoc once, so that it is written like the rest of the library. The page with the versions of the Nix
manual is left out: Sphinx gets it filled in by a Nix build, and the manual itself is the source nix-manual.
"""
import posixpath
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import _nixdocs as A  # noqa: E402
from common import Source, collect, git_source, slug  # noqa: E402

SITE = "https://nix.dev/"
LEFT_OUT = {"reference/nix-manual"}
DIRECTIVE = re.compile(r"^(\s*)(\x60{3,}|~{3,}|:{3,})\s*\{([A-Za-z_-]+)\}\s*(.*?)\s*$")
FENCE = re.compile(r"^(\s*)(\x60{3,}|~{3,})")
OPTION = re.compile(r"^:([A-Za-z-]+):\s*(.*)$")
TARGET = re.compile(r"^\(([^()\s]+)\)=\s*$")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
ROLE = re.compile(r"\{(ref|term|download|doc)\}\x60([^\x60]+)\x60")
NAMED = re.compile(r"^(.*?)\s*<([^<>]+)>$", re.S)
BOXES = {"note": "Note", "tip": "Tip", "warning": "Warning", "important": "Important", "caution": "Caution", "seealso": "See also"}
LABELS = tuple(BOXES.values())
LANGUAGES = {".nix": "nix", ".sh": "bash", ".bash": "bash", ".py": "python", ".json": "json", ".toml": "toml", ".yaml": "yaml", ".yml": "yaml"}


def fenced(code: list[str], language: str = "") -> list[str]:
    fence = "\x60" * max(3, max((len(m) for line in code for m in re.findall(r"\x60+", line)), default=0) + 1)
    return [fence + language, *code, fence]


class Site:
    def __init__(self, root: Path, revision: str):
        self.root, self.files = root, f"https://github.com/NixOS/nix.dev/blob/{revision}/source/"
        self.texts: dict[str, list[str]] = {}
        self.titles: dict[str, str] = {}             # page -> its title, as upstream typed it
        self.labels: dict[str, tuple[str, str]] = {}  # name -> (page, the heading it names, as typed)
        self.terms: dict[str, str] = {}              # term of the glossary in small letters -> as it's written there
        self.people: dict[str, str] = {}             # GitHub name -> full name
        self.unknown: list[str] = []
        for f in sorted(root.rglob("*.md")):
            key = f.relative_to(root).with_suffix("").as_posix()
            lines = f.read_text(encoding="utf-8").split("\n")
            if lines[0] == "---":  # settings for Sphinx
                lines = lines[lines.index("---", 1) + 1 :]
            self.texts[key] = lines
            fence, waiting = "", []
            for line in lines:
                if m := FENCE.match(line):
                    fence = "" if fence and m[2][0] == fence[0] and len(m[2]) >= len(fence) else fence or m[2]
                elif not fence and (m := TARGET.match(line)):
                    waiting.append(m[1])
                elif not fence and (m := HEADING.match(line)):
                    self.titles.setdefault(key, m[2])
                    for name in waiting:
                        self.labels[name] = (key, m[2])
                    waiting = []
                elif line.strip():
                    for name in waiting:
                        self.labels[name] = (key, self.titles.get(key, key))
                    waiting = []
        handle = ""
        for line in (root / "contributors.yaml").read_text(encoding="utf-8").split("\n"):
            if m := re.match(r"^([^\s:#]+):", line):
                handle = m[1]
                self.people[handle] = ""
            elif m := re.match(r"^\s+name:\s*(.+?)\s*$", line):
                self.people[handle] = m[1].strip("'\"")

    def page(self, key: str, address: str) -> str:
        """The page a path in a link or a list of contents is for, "" when it's something else."""
        path = urllib.parse.unquote(address)
        to = posixpath.normpath(posixpath.join(posixpath.dirname(key), path)) if not path.startswith("/") else path.lstrip("/")
        for tried in (re.sub(r"\.(md|html)$", "", to), to, to + "/index"):
            if tried in self.texts:
                return tried
        return ""

    def where(self, key: str, address: str) -> str | tuple[str, str]:
        """What a link on a page is to: a full address, or (page, anchor upstream)."""
        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", address):
            if address.startswith("nixdev-term:"):
                term = urllib.parse.unquote(address[12:])
                if term not in self.terms:
                    self.unknown.append(f"{key}: the term {term}")
                return "reference/glossary", slug(self.terms.get(term, ""))
            return address
        path, _, anchor = address.partition("#")
        anchor = urllib.parse.unquote(anchor)
        if not path:
            return (self.labels[anchor][0] if anchor in self.labels else key), anchor
        if path in self.labels and not self.page(key, path):
            return self.labels[path][0], path
        if to := self.page(key, path):
            return to, anchor
        to = posixpath.normpath(posixpath.join(posixpath.dirname(key), urllib.parse.unquote(path)))
        if (self.root / to).is_file():
            return self.files + urllib.parse.quote(to)
        self.unknown.append(f"{key}: {address}")
        return SITE + to + ("#" + anchor if anchor else "")

    def named(self, key: str, address: str) -> str:
        """The words for a link that has none: the heading it's to."""
        path = address.partition("#")[0]
        if path in self.labels and not self.page(key, path):
            return self.labels[path][1]
        return self.titles.get(self.page(key, path), address)

    def inline(self, key: str, line: str) -> str:
        def role(m: re.Match) -> str:
            n = NAMED.match(m[2])
            words, to = (n[1], n[2]) if n else (m[2], m[2])
            if m[1] == "term":
                return f"[{words}](nixdev-term:{urllib.parse.quote(to.lower())})"
            if m[1] == "download":
                return f"[{words}]({to})"
            return f"[{words if n else self.named(key, to)}]({to})"

        line = ROLE.sub(role, line)
        return re.sub(r"\[\]\(([^()\s]+)\)", lambda m: f"[{self.named(key, m[1])}]({m[1]})", line)

    def plain(self, key: str, lines: list[str], level: int = 1) -> list[str]:
        """MyST Markdown as Markdown without directives and roles."""
        out, i = [], 0
        while i < len(lines):
            line = lines[i]
            d, f = DIRECTIVE.match(line), FENCE.match(line)
            if d or f:
                indent, fence = (d or f)[1], (d or f)[2]
                closing = re.compile(rf"\s*{re.escape(fence[0])}{{{len(fence)},}}\s*")
                end = next((j for j in range(i + 1, len(lines)) if closing.fullmatch(lines[j])), len(lines))
                if d:
                    inside = [l[len(indent) :] if l.startswith(indent) else l.lstrip() for l in lines[i + 1 : end]]
                    made = [indent + l if l else "" for l in self.directive(key, d[3].lower(), d[4], inside, level)]
                    out += ["", *made, ""] if made else []  # set apart, or the line after it would be read as its last line
                else:
                    out += lines[i : end + 1]
                i = end + 1
                continue
            if m := TARGET.match(line):
                out += ["", f"[]{{#{m[1]}}}", ""]
            else:
                if m := HEADING.match(line):
                    level = len(m[1])
                out.append(self.inline(key, line))
            i += 1
        return out

    def directive(self, key: str, name: str, argument: str, body: list[str], level: int) -> list[str]:
        options: dict[str, str] = {}
        while body and (m := OPTION.match(body[0])):
            options[m[1]] = m[2]
            body = body[1:]
        while body and not body[0].strip():
            body = body[1:]
        while body and not body[-1].strip():
            body = body[:-1]
        if name in ("code-block", "code", "sourcecode", "literalinclude"):
            language = argument
            if name == "literalinclude":
                to = posixpath.normpath(posixpath.join(posixpath.dirname(key), argument))
                body = (self.root / to).read_text(encoding="utf-8").rstrip("\n").split("\n")
                language = options.get("language") or LANGUAGES.get(posixpath.splitext(to)[1], "")
            label = [f"**{options['class'].capitalize()}**", ""] if options.get("class") in ("expression", "value") else []  # the site's style sheet prints these words on the block
            caption = [f"\x60{options['caption']}\x60", ""] if options.get("caption") else []
            return [*label, *caption, *fenced(body, language)]
        if name in BOXES or name in ("admonition", "dropdown"):
            if name in BOXES and argument:
                body, argument = [argument, "", *body], ""
            inside = self.plain(key, body, level)
            return [f"> **{BOXES.get(name) or self.inline(key, argument)}**", ">", *[("> " + l).rstrip() for l in inside]]
        if name == "toctree":
            if "hidden" in options:
                return []
            out = [f"**{options['caption']}**", ""] if options.get("caption") else []
            for entry in filter(None, map(str.strip, body)):
                n = NAMED.match(entry)
                words, to = (n[1], n[2]) if n else ("", entry)
                if re.match(r"https?://", to):
                    out.append(f"- [{words or to}]({to})")
                    continue
                found = sorted(k for k in self.texts if re.fullmatch(re.escape(posixpath.normpath(posixpath.join(posixpath.dirname(key), to))).replace(r"\*", "[^/]*"), k)) if "*" in to else [self.page(key, to)]
                assert all(found), f"{key}: {entry} in a list of contents"
                out += [f"- [{words or self.titles[k]}](/{k}.md)" for k in found if k != key]
            return out
        if name == "contributors":
            out = []
            for option, label in (("authors", "Author"), ("editors", "Editor")):
                people = [h.strip() for h in options.get(option, "").split(",") if h.strip()]
                if people:
                    out.append(f"- **{label}{'s' if len(people) > 1 else ''}:** " + ", ".join(f"{self.people[h]} [@{h}](https://github.com/{h})".strip() for h in people))
            return out
        if name == "glossary":
            out, i = [], 0
            while i < len(body):
                if not body[i].strip():
                    i += 1
                    continue
                end = next((j for j in range(i + 1, len(body)) if body[j].strip() and not body[j].startswith(" ")), len(body))
                self.terms[body[i].strip().lower()] = body[i].strip()
                below = [l for l in body[i + 1 : end]]
                width = min((len(l) - len(l.lstrip()) for l in below if l.strip()), default=0)
                out += [f"{'#' * (level + 1)} {body[i].strip()}", "", *self.plain(key, [l[width:] for l in below], level + 1), ""]
                i = end
            return out
        if name in ("tab-set", "grid", "grid-item"):
            return self.plain(key, body, level)
        if name == "tab-item":
            return [f"**{self.inline(key, argument)}**", "", *self.plain(key, body, level), ""]
        if name == "grid-item-card":
            return [f"**[{argument}]({options['link']})**" if options.get("link") else f"**{argument}**", "", *self.plain(key, body, level), ""]
        raise ValueError(f"{key}: a directive this collector doesn't know: {name}")


def main() -> None:
    src = git_source("nix.dev", "https://github.com/NixOS/nix.dev.git", paths=["/source/", "/LICENSE.md"])
    site = Site(src.path / "source", src.revision)
    source = Source(id="nix-dev", name="nix.dev", homepage=SITE, license="CC-BY-SA-4.0", kind="nix", official=True,
                    description="The official Nix documentation site: tutorials (first steps, the Nix language, packaging, the module system, NixOS), guides and recipes, concepts, a glossary and how to contribute.",
                    attribution="The Nix documentation team and the nix.dev contributors; copyright NixOS Foundation",
                    changes="Converted from MyST Markdown to plain Markdown, front matter added, links adjusted. Notes and other boxes are quotes, tabs and cards are paragraphs under their title in bold, tables of contents are lists of links, the terms of the glossary are headings, included files are put in, a code block's caption is a line above it, and the words Expression and Value that the site prints on code blocks are lines above them. The text itself is unchanged.")
    wanted = [k for k in site.texts if k not in LEFT_OUT]
    glossary = [k for k in wanted if any("{glossary}" in l for l in site.texts[k])]
    typed = {k: "\n".join(site.plain(k, site.texts[k])) for k in glossary + [k for k in wanted if k not in glossary]}  # the glossary first: it has the terms
    pages = {k: A.Text(k, typed[k], lambda address, k=k: site.where(k, address), LABELS) for k in wanted}
    anchors = {k: p.anchors() for k, p in pages.items()}
    for line in site.unknown:
        print("a link to something that isn't in the repository:", line, file=sys.stderr)
    with collect(source, checkout=src, license_files=["LICENSE.md"], external=lambda key: SITE + key + ".html") as c:
        for k in wanted:
            c.page(k, title=pages[k].title, body=pages[k].body(anchors), url=SITE + k + ".html")


if __name__ == "__main__":
    main()
