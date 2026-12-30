"""The NixOS manual and the Nixpkgs manual, from upstream's dialect of Markdown to plain Markdown.

Four collectors share this file: nixos-manual and nixos-release-notes are two parts of the NixOS manual, nixpkgs-manual and
nixpkgs-lib two parts of the Nixpkgs manual. A manual is put together the way upstream's own renderer does it: the files its
nav.json names, in that order, the files those include, and the parts that only exist during the official build (lists of
options, the function reference that nixdoc makes of the doc comments in lib/, a table). Those built parts are taken from the
inputs of the manual's own derivation in the pinned Nixpkgs, so they are exactly what the official manual holds.

The dialect is worked out on pandoc's syntax tree, not with patterns over the text: anchors ({#id}), ::: blocks (notes, warnings,
examples), roles ({option}`x`), definition lists, comments, include blocks and links by id. A link by id leads to the page
and heading in this library that has the id, also when that page belongs to another of the four sources.
"""
from __future__ import annotations

import copy
import dataclasses
import json
import os
import posixpath
import re
import shutil
import subprocess
import tempfile
import time
from collections import Counter
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path, PurePosixPath

from common import CATALOG, DOCS, MAX_PAGE, PINS, WORK, Checkout, Collector, Source, collect, headings, lock, nixpkgs, pandoc, read_page, slug

SYSTEM = "x86_64-linux"  # the platform the official manuals are built on
READ = "commonmark+attributes+fenced_divs+bracketed_spans+definition_lists+footnotes+pipe_tables+alerts"
WRITE = "gfm-raw_html"
NOTES = {"note": "Note", "caution": "Caution", "tip": "Tip", "important": "Important", "warning": "Warning"}
ROLE = re.compile(r"\{(command|env|file|option|var|manpage)\}$")
SCHEME = re.compile(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//")
MANUAL = re.compile(r"https?://nixos\.org/manual/(nixos|nixpkgs)/(?:stable|unstable)/?(?:(?:index|release-notes|options)(?:\.html)?)?#(.+)")
INCLUDE = re.compile(r"^```\{=include=\}[ \t]*(\S*)(.*)\n((?:(?!```).*\n)*?)```[ \t]*$", re.M)
PERMALINK = chr(0x1F517)  # the sign that upstream puts after a term as a link to that same term
CODE = "NIXLIBCODEBLOCK"  # stands in for a code block while pandoc writes the page
GITHUB = "https://github.com/NixOS/nixpkgs"
OPTIONS = "nixos-options"  # the source of this library that has every option of NixOS as a heading
CONTENTS = "Contents"      # the heading over the list of pages that a page gets when it only introduces them
ATTRIBUTION = "Eelco Dolstra and the Nixpkgs/NixOS contributors"
UNCHANGED = " The text itself is unchanged."
CHANGES = ("Converted from the Nixpkgs dialect of Markdown to plain Markdown, one page per chapter or section: include blocks, "
           "anchors, notes, examples, roles, definition lists and links by id worked out, front matter added; a page that only "
           f"introduces a part or chapter got a list of the pages under it ({CONTENTS}); links to files of Nixpkgs point to the pinned "
           f"commit, links to NixOS options to the pages of {OPTIONS} in this library." + UNCHANGED)

SOURCES = {
    "nixos-manual": dict(
        name="NixOS Manual", kind="nixos", homepage="https://nixos.org/manual/nixos/stable/",
        description=f"The NixOS manual of release {PINS['release']}: installing, configuring and administering NixOS, the chapters on single "
                    "services and programs that live beside their modules, and how to write modules and tests."),
    "nixos-release-notes": dict(
        name="NixOS Release Notes", kind="nixos", homepage="https://nixos.org/manual/nixos/stable/release-notes",
        description=f"The release notes of every NixOS release up to {PINS['release']}, one page per release: highlights, new modules, "
                    "what breaks when upgrading and other changes."),
    "nixpkgs-manual": dict(
        name="Nixpkgs Manual", kind="nixos", homepage="https://nixos.org/manual/nixpkgs/stable/",
        description=f"The Nixpkgs manual of release {PINS['release']}: the standard environment, build helpers, fetchers, hooks, languages and "
                    "frameworks, overrides, overlays, contributing, and the release notes of Nixpkgs."),
    "nixpkgs-lib": dict(
        name="Nixpkgs Library Functions", kind="reference", homepage="https://nixos.org/manual/nixpkgs/stable/#sec-functions-library",
        description=f"The reference of the Nixpkgs library (lib.strings, lib.attrsets, lib.lists and the others) of release {PINS['release']}, "
                    "made from the doc comments in lib/: a page per set, a heading per function with its type, arguments and examples.",
        changes=CHANGES.removesuffix(UNCHANGED) + " The title of a set is written as lib.<set>, where the official manual has the bare name." + UNCHANGED),
}


# ---------------------------------------------------------------------------------------------------------------------
# The parts of a manual that only exist during its build, fetched or built with Nix from the pinned Nixpkgs

def _nix(*cmd: str | Path) -> str:
    """A Nix command that sees nothing of the computer it runs on: no channels, no own configuration of Nixpkgs or Nix."""
    home = WORK / "nix-home"
    home.mkdir(parents=True, exist_ok=True)
    env = {k: v for k, v in os.environ.items() if k in ("PATH", "NIX_REMOTE", "NIX_SSL_CERT_FILE", "SSL_CERT_FILE", "TMPDIR")}
    env |= {"HOME": str(home), "NIX_PATH": "", "TZ": "UTC", "LC_ALL": "C.UTF-8"}
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, env=env, cwd=home)
    if r.returncode:
        raise RuntimeError(f"{' '.join(map(str, cmd))[:300]}\n{r.stderr[-3000:]}")
    return r.stdout


def _derivation(np: Checkout, file: str, attr: str, *args: str) -> tuple[dict, str]:
    """How the pinned Nixpkgs builds one of its attributes, and the folder of the Nix store."""
    drv = _nix("nix-instantiate", np.path / file, "-A", attr, *args).split()[-1]
    shown = json.loads(_nix("nix", "--extra-experimental-features", "nix-command", "derivation", "show", drv))
    return next(iter(shown.get("derivations", shown).values())), str(Path(drv).parent)


def _realise(drv: dict, store: str, wanted: list[str]) -> None:
    """Fetches from the binary cache, or builds, the inputs of a derivation that the wanted files are in."""
    names = {PurePosixPath(w).relative_to(store).parts[0].split("-", 1)[1] + ".drv" for w in wanted}
    inputs = drv.get("inputDrvs") or drv["inputs"]["drvs"]
    drvs = sorted(f"{store}/{Path(i).name}" for i in inputs if Path(i).name.split("-", 1)[1] in names)
    _nix("nix-store", "--realise", "--cores", "4", "--max-jobs", "2", *drvs)
    if missing := [w for w in wanted if not Path(w).exists()]:
        raise RuntimeError(f"not built: {missing}")


def _found(pattern: str, script: str, what: str) -> str:
    m = re.search(pattern, script)
    if not m:
        raise RuntimeError(f"the build of the manual has changed upstream: {what} isn't where it was")
    return m[1]


def _built(np: Checkout, name: str, make) -> Path:
    """The folder with the built parts of one manual. Made once for a revision of Nixpkgs, kept with the other downloads."""
    to = WORK / "files" / "manuals" / np.revision[:12] / name
    with lock("manuals-" + name):
        if not (to / "inputs.json").exists():
            part = to.with_name(name + ".part")
            if part.exists():
                shutil.rmtree(part)
            part.mkdir(parents=True)
            (part / "inputs.json").write_text(json.dumps(make(part), indent=1, sort_keys=True) + "\n")
            if to.exists():
                shutil.rmtree(to)
            part.rename(to)
    return to


def _nixos_parts(np: Checkout, to: Path) -> dict:
    drv, store = _derivation(np, "nixos/release.nix", f"manualHTML.{SYSTEM}", "--arg", "supportedSystems", f'[ "{SYSTEM}" ]')
    script, s = drv["env"]["buildCommand"], re.escape(store)
    files = {
        "options.json": _found(rf"'@NIXOS_OPTIONS_JSON@' \\\n\s*({s}/\S+)", script, "the options"),
        "@NIXOS_TEST_OPTIONS_JSON@": _found(rf"'@NIXOS_TEST_OPTIONS_JSON@' \\\n\s*({s}/\S+)", script, "the options of tests"),
        "@PORTABLE_SERVICE_OPTIONS@": _found(rf"'@PORTABLE_SERVICE_OPTIONS@' \\\n\s*({s}/\S+)", script, "the options of services"),
        "@SYSTEMD_SERVICE_OPTIONS@": _found(rf"'@SYSTEMD_SERVICE_OPTIONS@' \\\n\s*({s}/\S+)", script, "the options of systemd services"),
        "@PYTHON_MACHINE_METHODS@": _found(rf"'/@PYTHON_MACHINE_METHODS@/ \{{' -e 'r ({s}/[^']+)'", script, "the methods of a test machine"),
    }
    _realise(drv, store, list(files.values()))
    for name, path in files.items():
        if name == "options.json":  # only the names: the options themselves are another source of this library
            (to / "option-names.json").write_text(json.dumps(sorted(json.loads(Path(path).read_text())), indent=0) + "\n")
        else:
            shutil.copyfile(path, to / name.strip("@"))
    # the chapters that modules name as their documentation, in the order of the official manual
    beside: dict[tuple[str, str], list[str]] = {}
    for nix in sorted((np.path / "nixos/modules").rglob("*.nix")):
        for m in re.finditer(r"\bdoc\s*=\s*\./([\w./+-]+\.md)\s*;", nix.read_text(encoding="utf-8", errors="replace")):
            module = nix.parent.name if nix.stem == "default" else nix.stem
            beside.setdefault((module, Path(m[1]).name), []).append((nix.parent / m[1]).relative_to(np.path).as_posix())
    chapters = []
    for module, stored in re.findall(r'\{ "id": "([^"]+)", "file": "([^"]+)" \}', script):
        found = beside.get((module, Path(stored).name.split("-", 1)[1]), [])
        if len(found) > 1 and Path(stored).exists():
            found = [f for f in found if (np.path / f).read_bytes() == Path(stored).read_bytes()][:1]
        if len(found) != 1:
            raise RuntimeError(f"the chapter of the module {module}: {len(found)} files could be it")
        chapters.append(found[0])
    if not chapters:
        raise RuntimeError("the build of the manual has changed upstream: no chapters of modules")
    return {"chapters": chapters}


def _nixpkgs_parts(np: Checkout, to: Path) -> dict:
    drv, store = _derivation(np, "default.nix", "nixpkgs-manual", "--arg", "config", "{ }", "--arg", "overlays", "[ ]", "--argstr", "system", SYSTEM)
    env, s = drv["env"], re.escape(store)
    files = {name: path for path, name in re.findall(rf"ln -s ({s}/\S+) \./(\S+)", env["postPatch"])}
    files["@python-interpreter-table@"] = _found(rf'--subst-var-by python-interpreter-table "\$\(<"({s}/[^"]+)"\)"', env["buildPhase"], "the table of Python interpreters")
    files["lib-functions.json"] = _found(rf"cp ({s}/\S+/lib-functions\.json) ", env["buildPhase"], "the functions of lib")
    _realise(drv, store, list(files.values()))
    for name, path in files.items():
        (to / name.strip("@")).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, to / name.strip("@"))
    return {"files": sorted(files)}


# ---------------------------------------------------------------------------------------------------------------------
# pandoc's syntax tree

def Str(text: str) -> dict:
    return {"t": "Str", "c": text}


def Code(text: str) -> dict:
    return {"t": "Code", "c": [["", [], []], text]}


def Strong(inlines: list) -> dict:
    return {"t": "Strong", "c": inlines}


def Link(inlines: list, url: str) -> dict:
    return {"t": "Link", "c": [["", [], []], inlines, [url, ""]]}


def Span(attr: list, inlines: list) -> dict:
    return {"t": "Span", "c": [attr, inlines]}


SPACE = {"t": "Space"}


def words(text: str) -> list:
    out: list = []
    for w in text.split(" "):
        out += [SPACE, Str(w)] if out else [Str(w)]
    return out


def plain(inlines: list) -> str:
    """The text of inlines without any markup."""
    out = []
    for x in inlines:
        t, c = x["t"], x.get("c")
        if t == "Str":
            out.append(c)
        elif t in ("Space", "SoftBreak", "LineBreak"):
            out.append(" ")
        elif t in ("Code", "Math") or (t == "RawInline" and not c[1].startswith("<!--")):
            out.append(c[1])
        elif t in ("Link", "Image", "Span", "Quoted"):
            out.append(plain(c[1]))
        elif isinstance(c, list) and t not in ("Note", "RawInline"):
            out.append(plain(c))
    return re.sub(r"\s+", " ", "".join(out)).strip()


def parse(text: str) -> list:
    tree = json.loads(pandoc(text, READ, "json"))
    parse.version = tree["pandoc-api-version"]
    return tree["blocks"]


def write(blocks: list) -> str:
    """Plain Markdown of the blocks. The code blocks are written here and not by pandoc: it leaves out a language it doesn't
    know (ShellSession), indents a block without one, and starts a block on the line of a list marker, which the tools that
    read a page line by line don't see as the start of a code block."""
    codes: list = []

    def hide(x) -> None:
        if isinstance(x, list):
            for i, y in enumerate(x):
                if isinstance(y, dict) and y.get("t") == "CodeBlock":
                    codes.append(y["c"])
                    x[i] = {"t": "Para", "c": [Str(f"{CODE}{len(codes) - 1}X")]}
                else:
                    hide(y)
        elif isinstance(x, dict):
            hide(x.get("c"))

    def show(m: re.Match) -> str:
        (_, classes, _), code = codes[int(m[2])]
        ticks = "`" * max(3, max(map(len, re.findall("`+", code)), default=0) + 1)
        lines = [ticks + (classes[0] if classes else ""), *code.split("\n"), ticks]
        first, rest = m[1], re.sub(r"[^\s>]", " ", m[1])   # after the marker of a list, the block starts on a line of its own
        return "\n".join(([first.rstrip()] if first != rest else []) + [(rest + line).rstrip() for line in lines])

    hide(blocks)
    text = pandoc(json.dumps({"pandoc-api-version": parse.version, "meta": {}, "blocks": blocks}), "json", WRITE, "--reference-location=block")
    text, n = re.subn(rf"(?m)^(.*?){CODE}(\d+)X$", show, text)
    if n != len(codes) or CODE in text:
        raise RuntimeError("a code block got lost")
    return text


def nested(blocks: list) -> Iterator[tuple[dict, bool]]:
    """Every heading in the order of the text, also inside lists and blocks, with whether it's the title of an example."""
    for b in blocks:
        t, c = b["t"], b.get("c")
        if t == "Header":
            yield b, False
        elif t == "Div":
            inner = c[1]
            if {"example", "figure"} & set(c[0][1]) and inner and inner[0]["t"] == "Header":
                yield inner[0], True
                inner = inner[1:]
            yield from nested(inner)
        elif t == "BlockQuote":
            yield from nested(c)
        elif t in ("BulletList", "OrderedList"):
            for item in (c if t == "BulletList" else c[1]):
                yield from nested(item)
        elif t == "DefinitionList":
            for _, definitions in c:
                for d in definitions:
                    yield from nested(d)


# ---------------------------------------------------------------------------------------------------------------------
# A manual

@dataclasses.dataclass
class Unit:
    """One file of a manual: a chapter, a section, the functions of one set, the notes of one release."""
    source: str            # the source of this library that its page goes to
    path: str              # the page
    kind: str              # what upstream takes it for (page, section, appendix): a link without text names it by that
    html: str              # the file of the official manual it's in: "" is index.html
    text: str
    file: str = ""         # where it is in Nixpkgs, when it's a file there
    prefix: str = ""       # upstream gives a heading without an id one that starts with this
    includes: list = dataclasses.field(default_factory=list)  # per include block: ("options", {...}), ("files", ...), ("inline", [Unit]) or ("pages",)
    blocks: list = dataclasses.field(default_factory=list)
    heads: list = dataclasses.field(default_factory=list)     # (id, what upstream takes it for, inlines) of each heading of the page
    body: str = ""
    slugs: list = dataclasses.field(default_factory=list)     # per heading: the anchor GitHub makes of its text
    anchors: list = dataclasses.field(default_factory=list)   # per heading: the anchor a link to it gets, "" for the top of the page
    whole: bool = False    # short enough to be certain that common.py won't cut it
    under: list = dataclasses.field(default_factory=list)     # of the first page of a group: the pages after it there; a group in it is (label, [...])


@dataclasses.dataclass
class Target:
    """What an id of the manual stands for."""
    unit: Unit
    head: int              # the heading it is, or the one it's under
    kind: str              # heading, option, example, figure, anchor
    text: list             # what a link without text says, when that isn't the heading


class Book:
    def __init__(self, name: str, np: Checkout, root: str, base: str, built: Path):
        self.name, self.np, self.root, self.base, self.built = name, np, root, base, built
        self.shelf: dict[str, Book] = {name: self}   # the manuals that a link can lead into, by their name in the address
        self.units: list[Unit] = []
        self.ids: dict[str, Target] = {}
        self.count: Counter = Counter()
        self.options: dict[str, str] = {}    # id -> name, of the options that are another source
        self.copied: dict[str, str] = {}     # a folder that the build copies into the manual from elsewhere in Nixpkgs
        self.outside: dict[str, tuple[str, str]] = {}   # id -> (file of the official manual, what a link without text says), of what isn't in here
        self.manpages = json.loads((np.path / "doc/manpage-urls.json").read_text())
        self.unknown: list[tuple[str, str]] = []   # (source, link) of the links by an id that nothing has

    # -- putting it together

    def place(self, file: str) -> str:
        """Where a file of the manual is in Nixpkgs."""
        for folder, origin in self.copied.items():
            if file.startswith(folder + "/"):
                file = origin + file[len(folder):]
        return posixpath.normpath(posixpath.join(self.root, file))

    def read(self, file: str) -> str:
        """A file of the manual: in Nixpkgs, or made during the build."""
        f = self.np.path / self.place(file)
        return (f if f.exists() else self.built / file).read_text(encoding="utf-8")

    def unit(self, source: str, file: str, kind: str = "page", html: str = "", prefix: str = "", path: str = "") -> Unit:
        text = re.sub(r"\]\([ \t]*\n[ \t]*(\S+)[ \t]*\n?[ \t]*\)", r"](\1)", self.read(file))   # an address on a line of its own: pandoc reads no link there
        for mark in sorted(set(re.findall(r"^@[\w-]+@$", text, re.M))):   # a line that the build replaces with a file it made
            text = text.replace(mark, (self.built / mark.strip("@")).read_text(encoding="utf-8"))
        u = Unit(source, path or re.sub(r"\.(chapter|section|part)$", "", file.removesuffix(".md")), kind, html, text, self.place(file), prefix)
        for what, args, lines in INCLUDE.findall(text):
            if what == "options":
                u.includes.append(("options", dict(map(str.strip, line.split(":", 1)) for line in lines.splitlines() if ":" in line)))
            else:
                files = [posixpath.normpath(posixpath.join(posixpath.dirname(file), line.strip())) for line in lines.splitlines() if line.strip()]
                u.includes.append(("files", files, what.removesuffix("s"), args))
        return u

    def navigation(self, source: str, items: list, prefix: str | None = None, into: list | None = None) -> Iterator[Unit]:
        """The pages of nav.json, in its order. The first page of a group gets to know what follows it in that group."""
        into = [] if into is None else into
        for item in items:
            if isinstance(item, str):
                assert item == "@MODULE_CHAPTERS@", item
                found = []
                for file in json.loads((self.built / "inputs.json").read_text())["chapters"]:
                    path = "modules/" + re.sub(r"(/default)?\.md$", "", posixpath.relpath(file, "nixos/modules"))
                    found.append(self.unit(source, posixpath.relpath(file, self.root), path=path))
            elif "children" in item:
                group: list = []
                into.append((item.get("label") or "", group))
                yield from self.navigation(source, item["children"], item["id-prefix"] if item.get("id-prefix") is not None else prefix, group)
                if group and isinstance(group[0], Unit):
                    group[0].under = group[1:]
                continue
            elif "collection" in item:
                found = list(self.functions(json.loads(self.read(item["collection"]))))
            else:
                p = item.get("id-prefix") or prefix
                segment = re.sub(r"[^a-z0-9]+", "-", item["file"].removesuffix(".md").lower()).strip("-")
                found = [self.unit(source, item["file"], prefix=f"{p}-{segment}" if p is not None else "")]
            into += found
            yield from found

    def functions(self, export: dict) -> Iterator[Unit]:
        """What nixdoc found in lib/: a page per set of functions, written the way upstream's renderer writes it before it reads it as Markdown."""
        assert export.get("schemaVersion") == 1, "nixdoc writes what it finds in a new way"
        clean = lambda s: re.sub(r"[^A-Za-z0-9._-]", "", s)  # noqa: E731
        for group in export["groups"]:
            entries = [e for e in export["entries"] if group["id"] in e["groups"]]
            title = f"lib.{group['id']}" if all(e["attrPath"].startswith(f"lib.{group['id']}.") for e in entries) else group["id"]
            parts = [f"# {title} {{#sec-functions-library-{clean(group['id'])}}}\n"]
            if (group.get("description") or "").strip():
                parts.append(deeper(group["description"].strip(), 1) + "\n")
            for e in entries:
                parts.append(f"## {inline_code(e['attrPath'])} {{#function-library-{clean(e['id'])}}}\n")
                if e["description"].strip():
                    parts.append(deeper(e["description"].strip(), 2) + "\n")
                where = f"{e['source']['file']}:{e['source']['line']}"
                parts.append(f"Located at [{where}]({GITHUB}/blob/{self.np.revision}/{e['source']['file']}#L{e['source']['line']}) in `<nixpkgs>`.\n")
            yield Unit("nixpkgs-lib", title, "page", "", "\n".join(parts), prefix=f"auto-generated-{group['id']}")

    def appendix(self, source: str, file: str, html: str, folder: str = "") -> None:
        """A file that the manual itself includes after the pages of nav.json, and the files that one lists: each of them is a page."""
        name = lambda f: folder + re.sub(r"\.(chapter|section|part)$", "", PurePosixPath(f).stem)  # noqa: E731
        top = self.unit(source, file, "appendix", html, path=name(file))
        self.units.append(top)
        for i, inc in enumerate(top.includes):
            if inc[0] == "files":
                top.under += [self.unit(source, f, inc[2], html, path=name(f)) for f in inc[1]]
                top.includes[i] = ("pages",)
        self.units += top.under

    def load(self, unit: Unit) -> list[Unit]:
        """The unit and the files it includes in its own text, and what those include."""
        found = [unit]
        for i, inc in enumerate(unit.includes):
            if inc[0] == "files":
                auto = dict(a.partition("=")[::2] for a in inc[3].split()).get("auto-id-prefix")
                inner = [self.unit(unit.source, f, inc[2], unit.html, prefix=f"{auto}-{n}" if auto else "") for n, f in enumerate(inc[1], 1)]
                unit.includes[i] = ("inline", inner)
                for u in inner:
                    found += self.load(u)
        return found

    def prepare(self) -> None:
        """Reads the manual: after this, what every id stands for is known."""
        every = [u for unit in self.units for u in self.load(unit)]
        with ThreadPoolExecutor(4) as pool:
            for u, blocks in zip(every, pool.map(parse, [u.text for u in every])):
                u.blocks = blocks
        for u in self.units:   # in the order of the manual: examples are numbered through the whole of it
            u.blocks = self.flatten(self.whole(u), True)
            self.collect(u)
        for u in self.units:
            # A page that only introduces what is under it (no heading of its own but its title) gets the list of those pages:
            # in the official manual they are the table of contents beside it. Not a bare title over a single page.
            if u.under and len(u.heads) == 1 and (len(u.under) > 1 or len(u.blocks) > 1):
                u.heads.append(("", "section", [Str(CONTENTS)]))
                u.blocks += [{"t": "Header", "c": [2, ["", [], []], [Str(CONTENTS)]]}, self.contents(u.under)]

    def contents(self, nodes: list) -> dict:
        """Pages as a list of links in the order of the manual; a group among them is a list inside the list."""
        def entry(u: Unit) -> dict:
            return {"t": "Plain", "c": [Link(copy.deepcopy(u.heads[0][2]), "#" + u.heads[0][0])]}
        items = []
        for node in nodes:
            if isinstance(node, Unit):
                items.append([entry(node)])
                continue
            label, inner = node
            if inner and isinstance(inner[0], Unit) and plain(inner[0].heads[0][2]) == label:   # the group is named after its first page
                items.append([entry(inner[0])] + ([self.contents(inner[1:])] if inner[1:] else []))
            elif inner:
                items.append([{"t": "Plain", "c": words(label)}, self.contents(inner)])
        return {"t": "BulletList", "c": items}

    def render(self) -> None:
        """Writes the pages, each link by id still as xref:manual:id."""
        done = [Render(self, u).blocks(copy.deepcopy(u.blocks)) for u in self.units]
        with ThreadPoolExecutor(4) as pool:
            for u, body in zip(self.units, pool.map(write, done)):
                self.finish(u, body)

    # -- the structure of a page

    def whole(self, unit: Unit, shift: int = 0) -> list:
        """The blocks of a unit with what it includes in their place, and every heading with the id upstream gives it."""
        at: list[int] = []
        for h, title in nested(unit.blocks):
            level, attr, _ = h["c"]
            if not title:
                at = (at + [0] * level)[:level]
                at[-1] += 1
                if not attr[0] and unit.prefix:
                    attr[0] = f"{unit.prefix}-{'.'.join(map(str, at))}"
                attr[2] = [["kind", unit.kind if level == 1 else "section"]]
        out, includes, level = [], iter(unit.includes), 0
        for b in unit.blocks:
            if b["t"] == "Header":
                level = b["c"][0]
            if b["t"] != "CodeBlock" or b["c"][0][1][:1] != ["{=include=}"]:
                out.append(b)
                continue
            inc = next(includes)
            if inc[0] == "options":
                out += self.option_list(inc[1], level + 1, unit)
            elif inc[0] == "inline":
                for u in inc[1]:
                    out += self.whole(u, level)
        if next(includes, None) is not None:
            raise RuntimeError(f"{unit.file}: an include block that pandoc reads in another way")
        for h, _ in nested(out) if shift else ():
            h["c"][0] = min(6, h["c"][0] + shift)
        return out

    def option_list(self, block: dict, level: int, unit: Unit) -> list:
        """A list of options that the build made as JSON: a heading per option, then what the official manual says of it."""
        source, level = block["source"], min(level, 6)
        options = json.loads((self.built / (source.strip("@") if source.startswith("@") else PurePosixPath(source).name)).read_text())
        rank = lambda name: [(0 if p.startswith("enable") else 1 if p.startswith("package") else 2, p) for p in options[name]["loc"]]  # noqa: E731
        names, parts = sorted(options, key=rank), []
        for name in names:
            o = options[name]
            parts.append(f"{'#' * level} {inline_code(name)}")
            description = o.get("description") or ""
            parts.append(description["text"] if isinstance(description, dict) else description)
            if o.get("type"):
                parts.append(f"*Type:*\n{escaped(o['type'])}{' *(read only)*' if o.get('readOnly') else ''}")
            for key in ("default", "example"):
                if isinstance(o.get(key), dict) and o[key].get("_type") == "literalMD":
                    parts.append(f"*{key.capitalize()}:*\n{o[key]['text']}")
                elif isinstance(o.get(key), dict) and o[key].get("_type") == "literalExpression":
                    parts.append(f"*{key.capitalize()}:*\n{fenced(o[key]['text'], 'nix')}")
            if o.get("relatedPackages"):
                parts.append(f"*Related packages:*\n\n{o['relatedPackages']}")
            for key, label in (("declarations", "Declared by"), ("definitions", "Defined by")):
                places = [p if isinstance(p, dict) else {"name": f"<nixpkgs/{p}>", "url": f"{GITHUB}/blob/{self.np.revision}/{p}"} for p in o.get(key) or []]
                rows = [f"- [{inline_code(p['name'])}]({pinned(p['url'], self.np.revision)})" if p.get("url") else f"- {inline_code(p['name'])}" for p in places]
                if rows:
                    parts.append(f"*{label}:*\n\n" + "\n".join(rows))
        blocks = parse("\n\n".join(p.strip("\n") for p in parts if p.strip()))
        tops = [b for b in blocks if b["t"] == "Header" and b["c"][0] == level]
        if len(tops) != len(names):
            raise RuntimeError(f"{unit.file}: {len(names)} options, {len(tops)} headings")
        for b, name in zip(tops, names):
            b["c"][1] = [xml_id(block["id-prefix"] + name), [], [["kind", "option"], ["name", name]]]
        return blocks

    def flatten(self, blocks: list, top: bool) -> list:
        """Examples get their number and lose their box. A heading that upstream's text has inside a note, because the note
        was never closed, ends that note when the note is not itself inside a list."""
        out = []
        for b in blocks:
            t, c = b["t"], b.get("c")
            if t == "Div":
                (ident, classes, _), inner = c
                inner = [x for x in inner if not (x["t"] == "Div" and "title" in x["c"][0][1])]   # the word Note of > [!NOTE]
                kind = next((k for k in ("example", "figure") if k in classes), "")
                if kind:
                    self.count[kind] += 1
                    label, title, marks = f"{kind.capitalize()} {self.count[kind]}", [], [ident]
                    if inner and inner[0]["t"] == "Header":
                        marks.append(inner[0]["c"][1][0])
                        title, inner = inner[0]["c"][2], inner[1:]
                    spans = [Span([m, [], [["label", label]]], []) for m in marks if m]
                    out.append({"t": "Para", "c": spans + [Strong(words(label + ".") + ([SPACE] + title if title else []))]})
                    out += self.flatten(inner, top)
                elif note := next((k for k in NOTES if k in classes), ""):
                    inner = self.flatten(inner, top)
                    cut = next((i for i, x in enumerate(inner) if x["t"] == "Header"), len(inner)) if top else len(inner)
                    if inner[:cut]:
                        out.append({"t": "Div", "c": [["", [note], []], inner[:cut]]})
                    out += inner[cut:]
                else:
                    out += self.flatten(inner, top)
                continue
            if t == "BlockQuote":
                b["c"] = self.flatten(c, False)
            elif t == "BulletList":
                b["c"] = [self.flatten(item, False) for item in c]
            elif t == "OrderedList":
                c[1] = [self.flatten(item, False) for item in c[1]]
            elif t == "DefinitionList":
                b["c"] = [[term, [self.flatten(d, False) for d in definitions]] for term, definitions in c]
            out.append(b)
        return out

    def collect(self, unit: Unit) -> None:
        """The ids of a page: those of its headings, and those of what is under them."""
        def add(ident: str, kind: str, text: list) -> None:
            if ident and ident not in self.ids:
                self.ids[ident] = Target(unit, max(len(unit.heads) - 1, 0), kind, text)

        def inside(x) -> None:
            if isinstance(x, list):
                for y in x:
                    inside(y)
            elif isinstance(x, dict):
                t, c = x.get("t"), x.get("c")
                if t == "Header":   # in a list or a quote, where a page can't have a heading
                    add(c[1][0], "anchor", [])
                    inside(c[2])
                    x["t"], x["c"] = "Para", [Strong(c[2])]
                elif t in ("Span", "Code", "Link", "Div") and c[0][0]:
                    label = dict(c[0][2]).get("label", "")
                    add(c[0][0], label.split(" ")[0].lower() if label else "anchor", words(label) if label else [])
                    inside(c[1:])
                else:
                    inside(c)

        for b in unit.blocks:
            if b["t"] == "Header":
                _, (ident, _, pairs), inlines = b["c"]
                pairs = dict(pairs)
                unit.heads.append((ident, pairs.get("kind", "section"), inlines))
                add(ident, "option" if pairs.get("kind") == "option" else "heading", [Code(pairs["name"])] if "name" in pairs else [])
                inside(inlines)
            else:
                inside(b)
        if not unit.heads or unit.blocks[0]["t"] != "Header":
            raise RuntimeError(f"{unit.file or unit.path}: doesn't start with its title")

    def finish(self, unit: Unit, body: str) -> None:
        found = headings(body)
        if len(found) != len(unit.heads):
            raise RuntimeError(f"{unit.file or unit.path}: {len(unit.heads)} headings read, {len(found)} written")
        unit.body, unit.slugs = body, [slug(text) for _, _, text in found]
        unit.whole = len(body) + 150 * body.count("](xref:") + 2000 < MAX_PAGE   # its links can still grow a little
        first: dict[str, int] = {}
        seen: Counter = Counter()
        for i, s in enumerate(unit.slugs):
            first.setdefault(s, i)
        for i in range(len(found)):
            # The first heading with some text has the anchor GitHub makes of that text. A later heading with the same text
            # has that anchor with -1, -2 and so on, as long as the page stays whole: in a page that is cut a link to it goes
            # to the heading it's under.
            s = unit.slugs[i]
            seen[s] += 1
            if unit.whole and i and s and seen[s] > 1 and f"{s}-{seen[s] - 1}" not in first:
                unit.anchors.append(f"{s}-{seen[s] - 1}")
                continue
            j, level = i, found[i][1]
            while j > 0 and (not unit.slugs[j] or first[unit.slugs[j]] != j):
                j = next((k for k in range(j - 1, -1, -1) if found[k][1] < level), 0)
                level = found[j][1]
            unit.anchors.append(unit.slugs[j] if j > 0 else "")

    # -- what comes out

    def url(self, unit: Unit, ident: str = "") -> str:
        return f"{self.base}{unit.html}#{ident or unit.heads[0][0]}"

    def label(self, ident: str, depth: int = 0) -> list:
        """What a link without text says, as in the official manual."""
        t = self.ids[ident]
        if t.text:
            return copy.deepcopy(t.text)
        _, kind, inlines = t.unit.heads[t.head]
        title = Render(self, t.unit, depth + 1).inlines(copy.deepcopy(inlines), True)
        if t.kind != "heading" or kind in ("book", "part", "page", "appendix"):
            return title
        return [{"t": "Emph", "c": title}] if kind == "chapter" else [Str("the section called “")] + title + [Str("”")]

    def pages(self, source: str) -> list[Unit]:
        """The units of a source that say something besides their title."""
        return [u for u in self.units if u.source == source and "".join(u.body.split("\n", 1)[1:]).strip()]


class Render:
    """Turns the blocks of one unit into blocks that plain Markdown has words for."""

    def __init__(self, book: Book, unit: Unit, depth: int = 0):
        self.book, self.unit, self.depth = book, unit, depth

    def blocks(self, blocks: list) -> list:
        out = []
        for b in blocks:
            t, c = b["t"], b.get("c")
            if t in ("Para", "Plain"):
                b["c"] = self.inlines(c)
                if not b["c"]:
                    continue
            elif t == "Header":
                b["c"] = [c[0], ["", [], []], self.inlines(c[2])]
            elif t == "Div":
                inner = self.blocks(c[1])
                note = next((NOTES[k] for k in NOTES if k in c[0][1]), "")
                if not note:
                    out += inner
                    continue
                if inner and inner[0]["t"] in ("Para", "Plain"):
                    inner[0]["c"] = [Strong([Str(note + ":")]), SPACE] + inner[0]["c"]
                else:
                    inner.insert(0, {"t": "Para", "c": [Strong([Str(note + ":")])]})
                b = {"t": "BlockQuote", "c": inner}
            elif t == "BlockQuote":
                b["c"] = self.blocks(c)
            elif t == "BulletList":
                b["c"] = [self.blocks(item) for item in c]
            elif t == "OrderedList":
                c[1] = [self.blocks(item) for item in c[1]]
            elif t == "DefinitionList":   # plain Markdown has none: a list, with the term as the first line of its item
                items = []
                for term, definitions in c:
                    inner = joined([x for d in definitions for x in self.blocks(d)])
                    for x in inner:
                        x["t"] = "Para" if x["t"] == "Plain" else x["t"]
                    items.append([{"t": "Para", "c": self.inlines(term)}] + inner)
                b = {"t": "BulletList", "c": items}
            elif t == "Table":
                def rows(rs: list) -> None:
                    for r in rs:
                        r[0] = ["", [], []]
                        for cell in r[1]:
                            cell[0], cell[4] = ["", [], []], self.blocks(cell[4])
                c[0] = ["", [], []]
                rows(c[3][1])
                for body in c[4]:
                    rows(body[2])
                    rows(body[3])
                rows(c[5][1])
            elif t == "RawBlock":
                if c[1].lstrip().startswith("<!--"):
                    continue
                b = {"t": "Para", "c": words(" ".join(c[1].split()))}
            out.append(b)
        return joined(out)

    def inlines(self, xs: list, linked: bool = False) -> list:
        """linked: this is the text of a link, where another link can't be."""
        out: list = []
        i = 0
        while i < len(xs):
            x = xs[i]
            t, c = x["t"], x.get("c")
            i += 1
            if t == "Str" and (m := ROLE.search(c)) and i < len(xs) and xs[i]["t"] == "Code":
                if c[:m.start()]:
                    out.append(Str(c[:m.start()]))
                out.append(self.role(m[1], xs[i]["c"][1], linked))
                i += 1
            elif t == "Code":
                out.append(Code(c[1]))
            elif t in ("Emph", "Strong", "Strikeout", "Superscript", "Subscript", "SmallCaps", "Underline"):
                x["c"] = self.inlines(c, linked)
                out += [x] if x["c"] else []
            elif t == "Quoted":
                c[1] = self.inlines(c[1], linked)
                out.append(x)
            elif t == "Link":
                if plain(c[1]) != PERMALINK:
                    out += self.link(c[2][0], self.inlines(c[1], True), linked)
            elif t == "Image":   # no pictures in this library: what it shows in words, and where it is
                text = self.inlines(c[1], True) or [Str("picture")]
                out += text if linked else [Link(text, self.elsewhere(c[2][0]))]
            elif t == "Span":
                inner = self.inlines(c[1], linked)
                out += [Strong(inner)] if "keycap" in c[0][1] and inner else inner
            elif t == "RawInline":
                if not c[1].startswith("<!--"):
                    out.append(Str(c[1]))
            elif t == "Note":
                x["c"] = self.blocks(c)
                out.append(x)
            else:
                out.append(x)
        tidy: list = []
        for x in out:   # what was taken away can leave its spaces behind
            if x["t"] in ("Space", "SoftBreak") and (not tidy or tidy[-1]["t"] in ("Space", "SoftBreak", "LineBreak")):
                continue
            tidy.append(x)
        while tidy and tidy[-1]["t"] in ("Space", "SoftBreak", "LineBreak"):
            tidy.pop()
        return tidy

    def role(self, name: str, text: str, linked: bool) -> dict:
        if name != "manpage" or "(" not in text:
            return Code(text)
        page, section = (s.strip() for s in text.rsplit("(", 1))
        man = f"{page}({section[:-1]})"
        return Link([Str(man)], self.book.manpages[man]) if man in self.book.manpages and not linked else Str(man)

    def link(self, target: str, text: list, linked: bool) -> list:
        book = self.book
        if not SCHEME.match(target) and "#" not in target:   # upstream's slips: the # forgotten, the https:// forgotten
            if target in book.ids or target in book.options or (book.options and target.startswith("opt-")):
                target = "#" + target
            elif xml_id("opt-" + target) in book.options:
                target = "#" + xml_id("opt-" + target)
            elif re.match(r"[\w-]+(\.[\w-]+)*\.(com|org|net|io)/", target):
                target = "https://" + target
        if target.startswith("man:"):   # a manual page of the system: nothing that opens in a browser
            return text if linked or target[4:] not in book.manpages else [Link(text, book.manpages[target[4:]])]
        there, file, ident = book, *target.partition("#")[::2]
        if (m := MANUAL.match(target)) and m[1] in book.shelf:   # the address of the official manual, of what may be in this library
            there, file, ident = book.shelf[m[1]], "", m[2]
        if file in ("", "index.html", "manual.html", "options.html", "release-notes.html") and ident:
            if ident in there.ids:
                if not text and self.depth < 3:
                    text = there.label(ident, self.depth)
                return text if linked else [Link(text or [Str(ident)], f"xref:{there.name}:{ident}")]
            if ident in there.options:
                text = text or [Code(there.options[ident])]
                return text if linked else [Link(text, f"xref:option:{ident}")]
            if m:
                return text if linked and text else [Link(text or [Str(target)], target)]
            if book.options and ident.startswith("opt-"):   # an option that a later release took away: named, not linked
                bare = len(text) == 1 and text[0]["t"] == "Str"
                return [Code(text[0]["c"])] if bare else text or [Code(ident[4:])]
            if ident in book.outside:
                text = text or words(book.outside[ident][1])
                if book.outside[ident][0] == "options.html":   # the appendix with all options
                    return text if linked else [Link(text, f"xref:option:{ident}")]
                return text if linked else [Link(text, f"{book.base}{book.outside[ident][0]}#{ident}")]
            book.unknown.append((self.unit.source, f"{self.unit.file or self.unit.path}: {target}"))
            url = f"{book.base}{file if file != 'index.html' else ''}#{ident}"
        else:
            url = self.elsewhere(target)
        return text if linked and text else [Link(text or [Str(url)], url)]

    def elsewhere(self, target: str) -> str:
        """Where a link to something beside the text leads: into Nixpkgs at the pinned commit when the file is there, else to
        where the official manual would look for it."""
        if SCHEME.match(target):
            return target
        book = self.book
        path, _, rest = target.partition("#")
        there = posixpath.normpath(posixpath.join(posixpath.dirname(self.unit.file or book.root + "/x"), path)) if path else ""
        if there and not there.startswith("..") and (book.np.path / there).exists():
            return f"{GITHUB}/{'tree' if (book.np.path / there).is_dir() else 'blob'}/{book.np.revision}/{there}" + ("#" + rest if rest else "")
        return book.base + target


# ---------------------------------------------------------------------------------------------------------------------
# Small things

def joined(blocks: list) -> list:
    """Two lists with nothing between them (a comment that is left out, two lists of terms) are one list in plain Markdown."""
    out: list = []
    for b in blocks:
        if b["t"] == "BulletList" and out and out[-1]["t"] == "BulletList":
            out[-1]["c"] += b["c"]
        else:
            out.append(b)
    return out


def deeper(text: str, by: int) -> str:
    """The headings of a doc comment, moved down to fit under the heading of its function, the way upstream's renderer does it."""
    out, fence = [], None
    for raw in text.splitlines(keepends=True):
        line = re.sub(r"^[ \t]{0,3}", "", raw)
        if m := re.match(r"`{3,}|~{3,}", line):
            if fence is None:
                fence = m[0]
            elif m[0][0] == fence[0] and len(m[0]) >= len(fence) and line[len(m[0]):] in ("", "\n"):
                fence = None
        if fence is None and line.startswith("#"):
            n = len(line) - len(line.lstrip("#"))
            out.append("#" * min(n + by, 6) + line[n:])
        else:
            out.append(raw)
    return "".join(out)


def xml_id(name: str) -> str:
    """The id the official manual gives an option."""
    return name.translate({ord(c): "_" for c in '*< >[]:"'})


def escaped(text: str) -> str:
    return re.sub(r"([*<\[`.#&\\])", r"\\\1", text)


def inline_code(text: str) -> str:
    ticks = "`" * (max(map(len, re.findall("`+", text)), default=0) + 1)
    return f"{ticks}{text}{ticks}" if len(ticks) == 1 else f"{ticks} {text} {ticks}"


def fenced(code: str, language: str = "") -> str:
    ticks = "`" * max(3, max(map(len, re.findall("`+", code)), default=0) + 1)
    return f"{ticks}{language}\n{code.rstrip(chr(10))}\n{ticks}"


def pinned(url: str, revision: str) -> str:
    """A link to a file of Nixpkgs on a branch, as a link to that file at the commit this library is made of."""
    return re.sub(rf"^({re.escape(GITHUB)}/blob)/(master|release-[\d.]+)/", rf"\1/{revision}/", url)


# ---------------------------------------------------------------------------------------------------------------------
# The two manuals, and writing a source

def nixos_book(np: Checkout) -> Book:
    book = Book("nixos", np, "nixos/doc/manual", "https://nixos.org/manual/nixos/stable/", _built(np, "nixos", lambda to: _nixos_parts(np, to)))
    book.options = {xml_id("opt-" + name): name for name in json.loads((book.built / "option-names.json").read_text())}
    book.copied = {"release-notes-nixpkgs": "../../../doc/release-notes"}   # as nixos/doc/manual/default.nix does
    options = re.match(r"# (.+?) \{#([\w-]+)\}", book.read("nixos-options.md"))   # the appendix that is another source of this library
    book.outside = {"book-nixos-manual": ("", "NixOS Manual"), options[2]: ("options.html", options[1])}
    book.units = list(book.navigation("nixos-manual", json.loads(book.read("nav.json"))["items"]))
    book.appendix("nixos-release-notes", "release-notes/release-notes.md", "release-notes.html")
    return book


def nixpkgs_book(np: Checkout) -> Book:
    book = Book("nixpkgs", np, "doc", "https://nixos.org/manual/nixpkgs/stable/", _built(np, "nixpkgs", lambda to: _nixpkgs_parts(np, to)))
    book.outside = {"nixpkgs-manual": ("", "Nixpkgs Manual")}
    book.units = list(book.navigation("nixpkgs-manual", json.loads(book.read("nav.json"))["items"]))
    book.appendix("nixpkgs-manual", "release-notes/release-notes.md", "release-notes.html", "release-notes/")
    return book


def manuals(np: Checkout) -> dict[str, Book]:
    """Both manuals, read together: one names the other by its address, and such a link leads into this library too."""
    shelf = {book.name: book for book in (nixos_book(np), nixpkgs_book(np))}
    for book in shelf.values():
        book.shelf = shelf
        book.prepare()
    for book in shelf.values():
        book.render()
    return shelf


class Anchors:
    """For the parts of a page that was cut: the id upstream gives the heading a part starts with, which is the end of its url.
    common.py cuts the long pages after the last page was given, in the order they were given in, each from its start to its end."""

    def __init__(self) -> None:
        self.heads: list[tuple[str, str]] = []
        self.at = 0

    def cut(self, units: list[Unit]) -> None:
        self.heads, self.at = [], 0
        for u in units:
            last = ""
            for s, (ident, _, _) in zip(u.slugs, u.heads):
                last = ident or last
                self.heads.append((s, last))

    def __call__(self, text: str) -> str:
        s = slug(text)
        for i in [*range(self.at, len(self.heads)), *range(self.at)]:
            if self.heads[i][0] == s:
                self.at = i + 1
                return self.heads[i][1]
        return s


def option_places(revision: str) -> dict[str, tuple[str, str]]:
    """Where each option of NixOS is in this library: the page, and the anchor of the heading that is its name. Read from the
    pages of that source themselves, so no rule of its collector is repeated here; "" is the page that lists them all.
    Empty when the source isn't there, or is made of another commit of Nixpkgs than the manuals: a link to an option then
    keeps its address in the official manual. So the options are collected before the manuals."""
    folder, entry = DOCS / OPTIONS, CATALOG / "sources" / f"{OPTIONS}.json"
    for _ in range(180):   # its collector is writing it at this moment: wait until it's done
        if not folder.with_name(OPTIONS + ".new").exists():
            break
        time.sleep(1)
    if not folder.is_dir() or not entry.is_file() or json.loads(entry.read_text(encoding="utf-8")).get("revision") != revision:
        return {}
    places: dict[str, tuple[str, str]] = {}
    for f in sorted(folder.rglob("*.md")):
        page, seen = f.relative_to(folder).as_posix().removesuffix(".md"), Counter()
        for _, level, text in headings(read_page(f)[1]):
            anchor = slug(text)   # as check.py and GitHub count: the second heading with the same anchor has -1
            seen[anchor] += 1
            if level == 2 and (m := re.fullmatch("`([^`]+)`", text)):
                places.setdefault(m[1], (page, anchor if seen[anchor] == 1 else f"{anchor}-{seen[anchor] - 1}"))
    if (folder / "index.md").is_file():
        places[""] = ("index", "")
    return places


def give(c: Collector, anchors: Anchors, shelf: dict[str, Book], units: list[Unit], written: dict[str, set[str]], places: dict[str, tuple[str, str]]) -> None:
    """Hands the pages to common.py, each link by id as a link to the page that has the id: nixlib:PAGE for a page of this
    source, nixlib:+SOURCE/PAGE for a page of another source of this library."""
    names: dict[str, Unit] = {}
    options = shelf["nixos"].options
    for u in units:
        def target(m: re.Match) -> str:
            if m[1] == "option":   # an option of NixOS, or the appendix that has them all
                page, anchor = places.get(options.get(m[2], ""), ("", ""))
                return f"](nixlib:+{OPTIONS}/{page}{'#' + anchor if anchor else ''})" if page else f"]({shelf['nixos'].base}options.html#{m[2]})"
            t = shelf[m[1]].ids[m[2]]
            if t.unit.path not in written[t.unit.source]:   # a page that isn't written: its place in the official manual
                return f"]({shelf[m[1]].url(t.unit, m[2] if t.kind in ('heading', 'option') else t.unit.heads[t.head][0])})"
            anchor = "#" + t.unit.anchors[t.head] if t.unit.anchors[t.head] else ""
            return f"](nixlib:{'' if t.unit.source == u.source else '+' + t.unit.source + '/'}{t.unit.path}{anchor})"
        book = next(b for b in shelf.values() if u in b.units)
        body = re.sub(r"\]\(xref:(\w+):([^)\s]+)\)", target, u.body)
        if u.whole and len(body) >= MAX_PAGE:
            raise RuntimeError(f"{u.path}: its links made it too long to stay in one piece")
        names[c.page(u.path, title=plain(u.heads[0][2]), body=body, url=book.url(u))] = u
    anchors.cut([names[name] for name, _, _ in c.long])


def emit(source_id: str) -> None:
    """Writes one of the four sources."""
    np = nixpkgs()
    shelf = manuals(np)
    make = lambda i: Source(id=i, license="MIT", official=True, attribution=ATTRIBUTION, **{"changes": CHANGES, **SOURCES[i]})  # noqa: E731
    limit = int(os.environ.get("NIXLIB_LIMIT") or 0) or None
    units = {s: [u for book in shelf.values() for u in book.pages(s)][:limit if s == source_id else None] for s in SOURCES}
    written = {s: {u.path for u in us} for s, us in units.items()}
    places = option_places(np.revision)
    if not places:
        print(f"{OPTIONS} of this commit isn't in docs/: links to options keep their address in the official manual")
    # Where a link into another of the four sources leads is known after cutting that source's pages as they will be cut.
    # common.py has no way to ask for that, so its Collector is used here as collect() uses it, without writing the source.
    others: dict[str, Collector] = {}
    with tempfile.TemporaryDirectory(dir=WORK) as tmp:
        for other in sorted(SOURCES.keys() - {source_id}):
            anchors = Anchors()
            others[other] = Collector(make(other), anchors, None)
            others[other].out = Path(tmp) / other
            give(others[other], anchors, shelf, units[other], written, places)
            for page in others[other].long:
                others[other]._parts(*page)
    anchors = Anchors()
    # external: a link into another source stays as it is until the pages are cut; check.py reports it if it's ever left
    with collect(make(source_id), checkout=np, license_files=["COPYING"], anchor=anchors, external=lambda key: "nixlib:" + key) as c:
        give(c, anchors, shelf, units[source_id], written, places)
    size = 0
    for f in sorted((DOCS / source_id).rglob("*.md")):
        def across(m: re.Match) -> str:
            page, _, frag = m[2].partition("#")
            if m[1] != OPTIONS:   # one of the four: the page can be cut, and the heading be in one of its parts
                o = others[m[1]]
                page = o.keys[page]
                if frag in o.where.get(page, {}):
                    page, keep = o.where[page][frag]
                    frag = frag if keep else ""
            there = posixpath.relpath(f"{m[1]}/{page}.md", posixpath.dirname(f"{source_id}/{f.relative_to(DOCS / source_id).as_posix()}"))
            return f"]({there}{'#' + frag if frag else ''})"
        text = f.read_text(encoding="utf-8")
        new = re.sub(r"\]\(nixlib:\+([a-z0-9-]+)/((?:[^()\s]|\([^()\s]*\))+)\)", across, text)
        if new != text:
            f.write_text(new, encoding="utf-8")
        size += f.stat().st_size
    entry = CATALOG / "sources" / f"{source_id}.json"   # the size of the pages, now that their links are final
    entry.write_text(json.dumps({**json.loads(entry.read_text(encoding="utf-8")), "bytes": size}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for line in sorted({line for book in shelf.values() for source, line in book.unknown if source == source_id}):
        print("a link to an id that the manual doesn't have:", line)
