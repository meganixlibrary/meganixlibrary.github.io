"""Shared parts of the collectors: fetching a source, and writing its pages in the one format this library uses.

A collector does this:

    from common import Source, collect, git_source

    src = git_source("nix.dev", "https://github.com/NixOS/nix.dev.git")
    with collect(Source(id="nix-dev", name="nix.dev", ...), checkout=src, license_files=["LICENSE.md"]) as c:
        c.page("tutorials/first-steps", title="First steps", body=markdown, url="https://nix.dev/tutorials/first-steps")

Nothing in docs/ is written by hand. Leaving the "with" block without an error replaces docs/<id>/ as a whole.
"""
from __future__ import annotations

import dataclasses
import fcntl
import json
import os
import posixpath
import re
import shutil
import subprocess
import unicodedata
import urllib.request
from collections.abc import Callable, Iterable
from contextlib import contextmanager
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
WORK = Path(os.environ.get("NIXLIB_WORK") or REPO / ".work").resolve()  # downloads and clones, never committed
OUT = Path(os.environ.get("NIXLIB_OUT") or REPO).resolve()   # a trial run writes somewhere else: NIXLIB_OUT=/some/folder
DOCS, CATALOG, LICENSES = OUT / "docs", OUT / "catalog", OUT / "LICENSES"
PINS = json.loads((REPO / "tools/pins.json").read_text())
USER_AGENT = "meganix-builder"
MAX_PAGE = 60_000  # characters, about 15,000 tokens; a longer page is cut at its headings
KINDS = ("nix", "nixos", "home-manager", "ecosystem", "wiki", "linux", "desktop", "reference")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")


@dataclasses.dataclass
class Source:
    id: str            # the folder in docs/: lower case, a-z 0-9 and -
    name: str          # as people know it
    homepage: str      # where a person reads it
    license: str       # SPDX expression, such as MIT or CC-BY-SA-4.0
    kind: str          # one of KINDS
    official: bool     # made by the project it describes
    description: str   # one sentence: what someone finds in here
    attribution: str   # who to name, such as "NixOS Wiki contributors"
    changes: str = "Converted to Markdown, front matter added, links adjusted; the text itself is unchanged."
    upstream: str = "" # the repository or download it came from
    revision: str = "" # commit or version, filled in from the checkout
    date: str = ""     # date of that revision, YYYY-MM-DD


@dataclasses.dataclass
class Checkout:
    path: Path
    url: str
    revision: str
    date: str


def run(*cmd: str | Path, cwd: Path | None = None, text: str | None = None) -> str:
    env = {**os.environ, "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null", "GIT_TERMINAL_PROMPT": "0", "TZ": "UTC", "LC_ALL": "C.UTF-8"}
    r = subprocess.run([str(c) for c in cmd], cwd=cwd, input=text, capture_output=True, text=True, env=env)
    if r.returncode:
        raise RuntimeError(f"{' '.join(map(str, cmd))[:300]}\n{r.stderr[-2000:]}")
    return r.stdout


@contextmanager
def lock(name: str):
    (WORK / "locks").mkdir(parents=True, exist_ok=True)
    with open(WORK / "locks" / name, "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        yield


def git_source(name: str, url: str, ref: str = "HEAD", paths: Iterable[str] = ()) -> Checkout:
    """A shallow checkout in WORK/git/<name>. ref is a branch, tag or commit; paths limits it to some folders of a large project."""
    d = WORK / "git" / name
    with lock(f"git-{name}"):
        if not (d / ".git").exists():
            d.mkdir(parents=True, exist_ok=True)
            run("git", "init", "-q", cwd=d)
            run("git", "remote", "add", "origin", url, cwd=d)
        if paths:
            run("git", "sparse-checkout", "set", "--no-cone", *paths, cwd=d)
        run("git", "fetch", "-q", "--depth", "1", *(["--filter=blob:none"] if paths else []), "origin", ref, cwd=d)
        run("git", "checkout", "-q", "--force", "--detach", "FETCH_HEAD", cwd=d)
        rev, date = run("git", "log", "-1", "--format=%H %cs", cwd=d).split()
    return Checkout(d, url, rev, date)


def nixpkgs() -> Checkout:
    """Nixpkgs at the pinned commit of the release this library describes (tools/pins.json)."""
    d = WORK / "git/nixpkgs"
    if (d / ".git").exists():
        with lock("git-nixpkgs"):
            rev, date = run("git", "log", "-1", "--format=%H %cs", cwd=d).split()
        if rev == PINS["nixpkgs"]:
            return Checkout(d, "https://github.com/NixOS/nixpkgs.git", rev, date)
    return git_source("nixpkgs", "https://github.com/NixOS/nixpkgs.git", PINS["nixpkgs"])


def download(url: str, name: str) -> Path:
    """A file in WORK/files. An existing one is kept: delete it, or use an empty WORK, to fetch it again."""
    to = WORK / "files" / name
    if not to.exists():
        to.parent.mkdir(parents=True, exist_ok=True)
        part = to.with_name(to.name + ".part")
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": USER_AGENT}), timeout=300) as r, open(part, "wb") as f:
            shutil.copyfileobj(r, f)
        part.replace(to)
    return to


def pandoc(text: str, source: str, to: str = "gfm-raw_html+pipe_tables", *more: str) -> str:
    return run("pandoc", "-f", source, "-t", to, "--wrap=none", *more, text=text)


def slug(text: str) -> str:
    """The anchor GitHub gives a heading, also used in file names of parts."""
    text = re.sub(r"[`*]|\[([^\]]*)\]\([^)]*\)", lambda m: m[1] or "", text).strip().lower()
    return re.sub(r"\s", "-", re.sub(r"[^\w\- ]", "", text))


def safe_path(path: str) -> str:
    """A path that works on Linux, macOS and Windows, and is still easy to guess from the title."""
    out = []
    for part in unicodedata.normalize("NFC", path).strip("/").split("/"):
        part = re.sub(r"\s+", "_", part.strip())
        part = re.sub(r'[<>:"|?*\\\x00-\x1f]', "-", part).strip(". ") or "_"
        out.append(part[:120])
    return "/".join(out)


def headings(body: str) -> list[tuple[int, int, str]]:
    """(line number from 0, level, text) of every heading outside code blocks."""
    found, fence = [], None
    for i, line in enumerate(body.split("\n")):
        m = FENCE.match(line)
        if m:
            if fence is None:
                fence = m[1]
            elif m[1][0] == fence[0] and len(m[1]) >= len(fence) and not line.strip().strip(fence[0]):
                fence = None
            continue
        if fence is None and (h := re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)):
            found.append((i, len(h[1]), h[2]))
    return found


def _pieces(line: str) -> list[tuple[bool, str]] | None:
    """A line as (is inline code, text) pieces; None when a code span opens and doesn't close on the line."""
    out, start, i, n = [], 0, 0, len(line)
    while i < n:
        if line[i] == "\\":
            i += 2
            continue
        if line[i] != "`":
            i += 1
            continue
        j = i
        while j < n and line[j] == "`":
            j += 1
        k, close = j, -1
        while k < n:
            if line[k] != "`":
                k += 1
                continue
            e = k
            while e < n and line[e] == "`":
                e += 1
            if e - k == j - i:
                close = e
                break
            k = e
        if close < 0:
            return None
        out += [(False, line[start:i]), (True, line[i:close])]
        start = i = close
    return out + [(False, line[start:])]


def tidy(body: str) -> str:
    """What every page gets before it's written. Outside code: no spaces at the end of a line, and no backslash before a sign
    that Markdown takes as itself in that place (# and > after other text on the line, _ inside a word), so that a search for the
    plain text finds the line. Code keeps every character."""
    out, fence, unsure = [], None, False
    for line in body.split("\n"):
        m = FENCE.match(line)
        if fence is not None:
            if m and m[1][0] == fence[0] and len(m[1]) >= len(fence) and not line.strip().strip(fence[0]):
                fence = None
            out.append(line)
            continue
        line = line.rstrip(" \t")
        if m:
            fence = m[1]
        elif not line:
            unsure = False
        elif "\\" in line and not unsure:
            pieces = _pieces(line)
            if pieces is None:
                unsure = True   # a code span that goes on in the next line: leave the paragraph as it is
            else:
                done, before = [], ""
                for code, text in pieces:
                    if not code:
                        def plain(m: re.Match, before: str = before, text: str = text) -> str:
                            sign, left, right = m[1], before + text[: m.start()], text[m.end() :]
                            if left.endswith("\\"):
                                return m[0]
                            if sign == "_":
                                return "_" if left[-1:].isalnum() and right[:1].isalnum() else m[0]
                            if not re.sub(r"^[\s>]*(?:[-*+]|\d+[.)])?\s*", "", left) or re.match(r"\s*#", line):
                                return m[0]   # at the start of a block it would make a heading or a quote; and a heading's own line is left alone
                            if sign == ">" and re.search(r"(?<!\\)<[^<>\s]*$", left):
                                return m[0]   # it would close a tag
                            return sign
                        text = re.sub(r"\\([#>_])", plain, text)
                    done.append(text)
                    before += text
                line = "".join(done)
        out.append(line)
    return "\n".join(out)


def cuts_level(cuts: list[tuple[int, int, str]], line: int) -> int:
    return next(level for at, level, _ in cuts if at == line)


def front_matter(fields: dict[str, object]) -> str:
    """Values are JSON, which is also valid YAML: one line per field, so it can be read without a YAML parser."""
    return "---\n" + "".join(f"{k}: {json.dumps(v, ensure_ascii=False)}\n" for k, v in fields.items() if v not in (None, "", [])) + "---\n\n"


def read_page(path: Path) -> tuple[dict[str, object], str]:
    t = path.read_text(encoding="utf-8")
    if not t.startswith("---\n"):
        return {}, t
    head, _, body = t[4:].partition("\n---\n")
    return {k: json.loads(v) for k, _, v in (l.partition(": ") for l in head.split("\n") if l)}, body.lstrip("\n")


class Collector:
    def __init__(self, source: Source, anchor: Callable[[str], str], external: Callable[[str], str] | None):
        self.source, self.anchor, self.external = source, anchor, external
        self.out = DOCS / (source.id + ".new")
        self.taken: dict[str, str] = {}      # lower-case path -> path, because macOS and Windows see no difference
        self.keys: dict[str, str] = {}       # link key -> path
        self.where: dict[str, dict[str, tuple[str, bool]]] = {}  # cut page -> heading anchor -> (the part it's in, anchor still exists there)
        self.long: list[tuple[str, dict[str, object], str]] = []  # cut at the end, so that a part never takes the path of a page
        self.pages = 0

    def _claim(self, path: str) -> str:
        name, n = path, 2
        while name.lower() in self.taken:
            name, n = f"{path}-{n}", n + 1
        self.taken[name.lower()] = name
        return name

    def page(self, path: str, *, title: str, body: str, url: str, keys: Iterable[str] = (), license: str = "", **extra: object) -> str:
        """Writes docs/<id>/<path>.md and returns <path>.

        keys: names that other pages of this source link to it with (no spaces or brackets in a key; the path is always one).
        A link written as (nixlib:KEY) or (nixlib:KEY#anchor) becomes a relative link to that page at the end, also when the
        page was cut in parts and the anchor is in one of them. It becomes external(KEY) when no page has that key.
        An anchor is the one GitHub gives the heading: slug(heading).
        license: only when this page has another one than the source. extra: more front matter (keep it short).
        """
        body = body.replace("\r\n", "\n").replace("\x00", "").strip("\n") + "\n"
        title = re.sub(r"\s+", " ", title).strip()
        if not body.strip():
            return ""
        name = self._claim(safe_path(path))
        for k in (*keys, path):
            self.keys.setdefault(k, name)
        if not re.match(r"#\s+\S", body):
            body = f"# {title}\n\n{body}"
        fields = {"title": title, "source": self.source.id, "url": url, "license": license or self.source.license, **extra}
        if len(body) <= MAX_PAGE:
            self._write(name, fields, body)
        else:
            self.long.append((name, fields, body))
        return name

    def _parts(self, name: str, fields: dict[str, object], body: str, top: str = "") -> None:
        """A page that's too long: its start and a list of parts stay, each part gets a file in a folder with the page's name."""
        top = top or name
        lines = body.split("\n")
        hs = [h for h in headings(body) if h[0] > 0]
        level = next((l for l in range(1, 7) if sum(h[1] == l for h in hs) >= 2), 0)
        if not level:
            self._write(name, fields, body)
            return
        cuts = [h for h in hs if h[1] <= level]
        where = self.where.setdefault(top, {})

        def put(anchor: str, part: str, keep: bool) -> None:
            if anchor not in where or where[anchor][0] == name:
                where[anchor] = (part, keep)

        toc = []
        for (start, _, text), end in zip(cuts, [h[0] for h in cuts[1:]] + [len(lines)]):
            plain = re.sub(r"\[([^\]]*)\]\([^)]*\)|[`*]", lambda m: m[1] or "", text).strip()
            part = self._claim(f"{name}/{safe_path(slug(plain).replace('/', '-') or 'part')}")
            rest = lines[start + 1 : end]
            for at, depth, _ in headings("\n".join(rest)):
                # the part's own heading became its title, so the headings under it move up as far: they start at level 2
                rest[at] = "#" * max(2, depth - (cuts_level(cuts, start) - 1)) + rest[at].lstrip()[depth:]
            rest = "\n".join(rest).strip("\n")
            title = f"{fields['title']}: {plain}"
            sub = {**fields, "title": title, "url": f"{str(fields['url']).split('#')[0]}#{self.anchor(plain)}", "part_of": f"{name}.md"}
            put(slug(text), part, False)
            for _, _, inner in headings(rest):
                put(slug(inner), part, True)
            toc.append(f"- [{plain}]({posixpath.relpath(part + '.md', posixpath.dirname(name) or '.')})")
            text_out = f"# {title}\n\n{rest}\n"
            if len(text_out) > MAX_PAGE:
                self._parts(part, sub, text_out, top)
            else:
                self._write(part, sub, text_out)
        intro = "\n".join(lines[: cuts[0][0]]).rstrip()
        self._write(name, fields, f"{intro}\n\n## Parts of this page\n\n" + "\n".join(toc) + "\n")

    def _write(self, name: str, fields: dict[str, object], body: str) -> None:
        f = self.out / f"{name}.md"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(front_matter(fields) + tidy(body), encoding="utf-8")
        self.pages += 1

    def _links(self) -> None:
        def fix(here: str):
            def one(m: re.Match) -> str:
                key, _, frag = m[1].partition("#")
                if key not in self.keys:
                    return "](" + (self.external(key) if self.external else self.source.homepage) + ("#" + frag if frag else "") + ")"
                target = self.keys[key]
                if frag in self.where.get(target, {}):
                    target, keep = self.where[target][frag]
                    frag = frag if keep else ""
                return "](" + posixpath.relpath(target + ".md", posixpath.dirname(here) or ".") + ("#" + frag if frag else "") + ")"
            return one
        for f in self.out.rglob("*.md"):
            t = f.read_text(encoding="utf-8")
            new = re.sub(r"\]\(nixlib:((?:[^()\s]|\([^()\s]*\))+)\)", fix(str(f.relative_to(self.out))), t)
            if new != t:
                f.write_text(new, encoding="utf-8")


@contextmanager
def collect(source: Source, *, checkout: Checkout | None = None, license_files: Iterable[str | Path] = (), anchor: Callable[[str], str] = slug, external: Callable[[str], str] | None = None):
    """Everything of one source. license_files: the licence texts of upstream (relative to the checkout, or absolute); at least one."""
    assert re.fullmatch(r"[a-z0-9][a-z0-9-]*", source.id) and source.kind in KINDS, source
    if checkout:
        source.upstream, source.revision, source.date = source.upstream or checkout.url, source.revision or checkout.revision, source.date or checkout.date
    texts = [Path(checkout.path / f if checkout else f) for f in license_files]
    assert texts and all(t.is_file() for t in texts), f"{source.id}: no licence text, so its pages can't be passed on"
    c = Collector(source, anchor, external)
    if c.out.exists():
        shutil.rmtree(c.out)
    c.out.mkdir(parents=True)
    yield c
    for name, fields, body in c.long:
        c._parts(name, fields, body)
    if not c.pages:
        raise RuntimeError(f"{source.id}: no pages")
    c._links()
    final = DOCS / source.id
    if final.exists():
        shutil.rmtree(final)
    c.out.rename(final)
    LICENSES.mkdir(exist_ok=True)
    (LICENSES / f"{source.id}.txt").write_text("\n\n".join(t.read_text(encoding="utf-8", errors="replace").strip("\n") for t in texts) + "\n", encoding="utf-8")
    (CATALOG / "sources").mkdir(parents=True, exist_ok=True)
    size = sum(f.stat().st_size for f in final.rglob("*.md"))
    (CATALOG / "sources" / f"{source.id}.json").write_text(json.dumps({**dataclasses.asdict(source), "pages": c.pages, "bytes": size}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{source.id}: {c.pages} pages, {size / 1e6:.1f} MB, {source.revision[:12]} {source.date}")
