#!/usr/bin/env python3
"""Search this library of NixOS documentation, offline.

    python3 tools/nixlib.py find WORDS... [-n N] [-s SOURCE,SOURCE] [-k KIND,KIND] [--json]
    python3 tools/nixlib.py show PATH[#ANCHOR]
    python3 tools/nixlib.py index
    python3 tools/nixlib.py sources
    python3 tools/nixlib.py test

find     The sections that answer a question, best first. A question is plain words ("black screen after login"),
         an exact name (services.openssh.enable, TimeoutStartSec=, lib.strings.concatMapStrings, a package, a command)
         or an error message. Each result names the page and the line to open: docs/<source>/<path>.md:LINE.
         -n N        how many results (10)
         -s A,B      only these sources (the folder names in docs/)
         -k A,B      only these kinds of source (see "sources")
         --json      one JSON object per line: rank, score, source, kind, official, title, heading, path, line,
                     anchor, url, license, snippet
         Words that start with a dash are searched for too; put -- before a word that is one of the options above.
show     Prints a page, or with #ANCHOR only that section and what is under it. PATH is what find printed.
index    Builds the search index again. find does this by itself when the index is missing or older than the pages.
sources  Lists the sources: id, kind, official or not, licence, pages, name.
test     Asks the questions of tools/questions.tsv and counts how often a right page is among the first five.

The index is one SQLite file with an FTS5 table, in .cache/ of the repository or in the folder named by NIXLIB_CACHE.
Nothing else is written, nothing is fetched, and only the Python standard library is used (Python 3.9 or later).
"""
from __future__ import annotations

import hashlib
import html
import json
import math
import os
import re
import sqlite3
import sys
import time
from pathlib import Path

ROOT = Path(os.environ.get("NIXLIB_ROOT") or Path(__file__).resolve().parent.parent).resolve()
DOCS = ROOT / "docs"
CACHE = Path(os.environ.get("NIXLIB_CACHE") or ROOT / ".cache").resolve()
DB = CACHE / "nixlib.sqlite"
QUESTIONS = Path(__file__).resolve().parent / "questions.tsv"
VERSION = 2  # of the index: a change here makes every existing index stale
TOKENIZER = "porter unicode61"
WEIGHTS = (3.0, 6.0, 2.0, 4.0, 1.0)  # how much a word counts in the title, the heading, the headings above, the names, the text

# ---------------------------------------------------------------------------------------------------------------------
# Reading a page
# ---------------------------------------------------------------------------------------------------------------------

FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
MD_LINK = re.compile(r"\[([^\]]*)\]\((?:[^()\s]|\([^()\s]*\))*(?:\s+\"[^\"]*\")?\)")
LINK_TARGET = re.compile(r"\]\((?:[^()\s]|\([^()\s]*\))*(?:\s+\"[^\"]*\")?\)")
ESCAPED = re.compile(r"\\([\\`*_{}\[\]()#+\-.!<>|~$])")
CODE_SPAN = re.compile(r"`([^`]+)`")
WORD = re.compile(r"[^\W_]+")
HASH = re.compile(r"(?<![A-Za-z0-9])(?=[A-Za-z]{0,31}[0-9])[A-Za-z0-9]{32,}(?![A-Za-z0-9])")
MAN_SECTION = re.compile(r"\(\d[a-z]*\)$")
ABBREVIATED = re.compile(r"(.*[^\s(])\s+\(([^()\s]+)\)$")
PAGE_LINK = re.compile(r"\]\(([^()\s#:]+\.md)(?:#([^()\s]*))?\)")  # a link to another page of the library, as written in a page
NOT_A_NAME = re.compile(r"[^\W_]+(?![^*]*\*)")  # a word outside `code` and *emphasis*


def read_page(path: Path) -> tuple[dict, list[str], int]:
    """The front matter, all lines of the file, and the index of the first line of the text."""
    lines = path.read_text(encoding="utf-8", errors="replace").split("\n")
    fields, start = {}, 0
    if lines and lines[0] == "---":
        for i in range(1, len(lines)):
            if lines[i] == "---":
                start = i + 1
                break
            name, sep, value = lines[i].partition(": ")
            if sep:
                try:
                    fields[name] = json.loads(value)
                except ValueError:
                    fields[name] = value
    return fields, lines, start


def headings(lines: list[str], start: int = 0) -> list[tuple[int, int, str]]:
    """(index of the line, level, text as written) of every heading outside code blocks."""
    found, fence = [], None
    for i in range(start, len(lines)):
        line = lines[i]
        if not line or line[0] not in "#`~ ":
            continue
        m = FENCE.match(line)
        if m:
            if fence is None:
                fence = m[1]
            elif m[1][0] == fence[0] and len(m[1]) >= len(fence) and not line.strip().strip(fence[0]):
                fence = None
        elif fence is None and line[0] == "#":
            h = HEADING.match(line)
            if h:
                found.append((i, len(h[1]), h[2]))
    return found


def slug(text: str) -> str:
    """The anchor GitHub gives a heading; the links between the pages follow the same rule."""
    text = re.sub(r"[`*]|\[([^\]]*)\]\([^)]*\)", lambda m: m[1] or "", text).strip().lower()
    return re.sub(r"\s", "-", re.sub(r"[^\w\- ]", "", text))


def anchors(heads: list[tuple[int, int, str]]) -> list[str]:
    """The anchor of each heading: a second heading with the same text gets -1, a third -2."""
    seen: dict[str, int] = {}
    out = []
    for _, _, text in heads:
        a = slug(text)
        n = seen.get(a, 0)
        seen[a] = n + 1
        out.append(a if not n else f"{a}-{n}")
    return out


def plain(text: str) -> str:
    """A heading or a line without its Markdown."""
    text = MD_LINK.sub(lambda m: m[1], text)
    text = ESCAPED.sub(r"\1", text.replace("`", "").replace("**", "").replace("*", ""))
    if "&" in text:
        text = html.unescape(text)
    return " ".join(text.split())


def key(text: str) -> str:
    """How names are compared: letters and digits in lower case, so services.openssh.enable is "services openssh enable"."""
    return " ".join(WORD.findall(text.lower()))


def option_key(text: str) -> str:
    """The same, with a mark in front for a command-line option: --max-jobs is "- max jobs"."""
    return ("- " if text.lstrip()[:1] == "-" else "") + key(text)


# ---------------------------------------------------------------------------------------------------------------------
# Words inside names: concatMapStrings is also found by concat, map and strings
# ---------------------------------------------------------------------------------------------------------------------

NAME = re.compile(r"(?<![A-Za-z0-9])(?:[a-z0-9]+[A-Z]|[A-Z][a-z0-9]+[A-Z]|[A-Z]{2,}[a-z]|[A-Za-z]{3,}[0-9])[A-Za-z0-9]{0,40}(?![A-Za-z0-9])")
NAME_PART = re.compile(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|[0-9]+")
WHOLE = {"NixOS", "NixOs", "GitHub", "GitLab", "macOS", "MacOS", "JavaScript", "TypeScript", "FreeBSD", "OpenBSD", "NetBSD"}
_parts: dict[str, str] = {}


def name_parts(token: str) -> str:
    """ "concat map strings" for concatMapStrings, "python" for python3, nothing for a plain word."""
    out = _parts.get(token)
    if out is None:
        out = ""
        if token not in WHOLE:
            parts = [p for p in NAME_PART.findall(token) if p.isalpha() and (len(p) > 2 or (len(p) == 2 and p.isupper()))]
            if parts and "".join(parts) != token:
                out = " ".join(parts).lower()
        _parts[token] = out
    return out


def with_parts(text: str) -> str:
    """The text, and after it the words inside the names it has."""
    seen, more = set(), []
    for token in NAME.findall(text):
        if token not in seen:
            seen.add(token)
            parts = name_parts(token)
            if parts:
                more.append(parts)
    return text + " \n" + " . ".join(more) if more else text


# ---------------------------------------------------------------------------------------------------------------------
# Building the index
# ---------------------------------------------------------------------------------------------------------------------

CHUNK, CHUNK_MAX = 1800, 6000  # a long section is cut near CHUNK characters, at an empty line or between table rows
TOC, TABLE = 1, 2              # flags of a piece: mostly a list of links, rows of a table
LINK_ITEM = re.compile(r"\s*(?:[-*+]|\d+\.) \[[^\]]*\]\([^)]*\)\s*$")
TITLE, HEAD, ROW = 0, 1, 2     # where a name stands: the title of a page, a heading, the first cell of a table row


def catalog() -> dict[str, dict]:
    """What catalog/sources/ says about each source."""
    out = {}
    folder = ROOT / "catalog" / "sources"
    for f in sorted(folder.glob("*.json")) if folder.is_dir() else []:
        try:
            entry = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(entry, dict):
            out[f.stem] = entry
    return out


def source_ids() -> list[str]:
    if not DOCS.is_dir():
        return []
    return sorted(d.name for d in DOCS.iterdir() if d.is_dir() and not d.name.endswith(".new") and not d.name.startswith("."))


def fingerprint() -> str:
    """Changes when a page is added, changed or taken away: every page of docs/ with its time and size, and the catalog."""
    h = hashlib.sha1(f"{VERSION} {TOKENIZER}\n".encode())

    def walk(folder: str, rel: str) -> None:
        subs, files = [], []
        try:
            with os.scandir(folder) as entries:
                for e in entries:
                    if e.is_dir():
                        subs.append(e.name)
                    elif e.name.endswith(".md"):
                        st = e.stat()
                        files.append(f"{e.name}\0{st.st_mtime_ns}\0{st.st_size}")
        except OSError:
            return
        h.update((rel + "\n" + "\n".join(sorted(files)) + "\n").encode("utf-8", "replace"))
        for name in sorted(subs):
            walk(os.path.join(folder, name), f"{rel}/{name}")

    for s in source_ids():
        walk(str(DOCS / s), s)
    folder = ROOT / "catalog" / "sources"
    for f in sorted(folder.glob("*.json")) if folder.is_dir() else []:
        st = f.stat()
        h.update(f"{f.name}\0{st.st_mtime_ns}\0{st.st_size}\n".encode())
    return h.hexdigest()


def pieces(lines: list[str], a: int, b: int) -> list[tuple[int, int]]:
    """A section (lines a to b) as it is searched: whole, or in pieces when it is long."""
    if sum(map(len, lines[a:b])) + b - a <= CHUNK * 1.6:
        return [(a, b)]
    out, begin, size, fence = [], a, 0, None
    for i in range(a, b):
        line = lines[i]
        if size >= CHUNK and (size >= CHUNK_MAX or (fence is None and (not lines[i - 1].strip() or (line[:1] == "|" and lines[i - 1][:1] == "|")))):
            out.append((begin, i))
            begin, size = i, 0
        if line[:1] in ("`", "~", " "):
            m = FENCE.match(line)
            if m:
                if fence is None:
                    fence = m[1]
                elif m[1][0] == fence[0] and len(m[1]) >= len(fence) and not line.strip().strip(fence[0]):
                    fence = None
        size += len(line) + 1
    if out and size < CHUNK // 3:
        begin = out.pop()[0]
    out.append((begin, b))
    return out


def name_keys(raw: str, where: int) -> list[tuple[str, int, int]]:
    """(key, where, 1 for the end of a longer name) for the names in a title, a heading or a table cell."""
    text = plain(raw)
    names = [(text, where)]
    if not NOT_A_NAME.search(CODE_SPAN.sub("", raw)):  # only names and what they take: `--include` / `-I` *path*
        names += [(n, where) for n in CODE_SPAN.findall(raw)]
    last = text.rsplit(": ", 1)[1] if ": " in text else ""
    if last:  # a part of a page is called "page: heading"
        names.append((last, max(where, HEAD)))
    for whole, place in ((text, where), (last, max(where, HEAD))):
        if "," in whole or "=" in whole:  # ExecStartPre=, ExecStartPost= and MemoryMax=bytes: each one is a name
            some = [p.strip() for p in whole.split(",")]
            if all(p and " " not in p for p in some):
                names += [(p, place) for p in some if len(some) > 1]
                names += [(p.split("=", 1)[0] + "=", place) for p in some if "=" in p.strip("=")]
    out = []
    for name, place in names:
        name = name.strip()
        first, _, rest = name.partition(" ")
        if rest and (NAME.fullmatch(first) or "." in first.strip(".:") or "_" in first):  # a function with what it takes: fetchTarball args
            out.append((key(first), max(place, HEAD), 0 if where == TITLE else 1))  # the page of a function, or a heading that starts with one
        forms = {name, MAN_SECTION.sub("", name)}
        short = ABBREVIATED.match(name)  # fixed-output derivation (FOD): the long name and the short one
        if short:
            forms.add(short[1])
            if short[2].isupper():
                forms.add(short[2])
        for n in forms:
            words = WORD.findall(n.lower())
            if not words or len(words) > 8 or (len(words) == 1 and len(words[0]) < 2):
                continue
            out.append((("- " if n[:1] == "-" else "") + " ".join(words), place, 0))  # --derivation is not the word derivation
            if " " not in n and "." in n:  # a name with dots is also found by its last parts: openssh.enable, enable
                parts = n.split(".")
                for j in range(1, len(parts)):
                    end = key(".".join(parts[j:]))
                    if len(end) > 2 and not end.isdigit():
                        out.append((end, place, 1))
    return out


def index_page(job: tuple[str, str, str]) -> tuple | None:
    """Everything the index keeps of one page. job: the source, the path in it, the name of the source."""
    source, rel, source_name = job
    try:
        fields, lines, start = read_page(DOCS / source / rel)
    except OSError:
        return None
    heads = headings(lines, start)
    title = str(fields.get("title") or (plain(heads[0][2]) if heads else rel[:-3]))
    marks = anchors(heads)
    nav = str(fields.get("nav") or "")
    nav = " / ".join(nav.split(" > ")[:-1]) if nav else ""
    units, stack = [], []
    folders = [rel.rsplit("/", 1)[0].replace("/", " / ")] if "/" in rel else []  # release-notes, command-ref: words of the place count too
    sections = [(i, level, text, mark, heads[k + 1][0] if k + 1 < len(heads) else len(lines)) for k, ((i, level, text), mark) in enumerate(zip(heads, marks))]
    if not heads or any(l.strip() for l in lines[start:heads[0][0]]):
        sections.insert(0, (start, 0, "", "", heads[0][0] if heads else len(lines)))
    for n, (i, level, raw, mark, end) in enumerate(sections):
        heading = plain(raw)
        top = n == 0
        if top:
            trail = []
        else:
            while stack and stack[-1][0] >= level:
                stack.pop()
            trail = [t for _, t in stack]
            stack.append((level, heading))
        f_trail = with_parts(" / ".join([source_name] + folders + ([nav] if nav else []) + trail))
        f_heading = with_parts(heading)
        head_names = name_keys(raw, HEAD) if raw else []
        if top:
            head_names = name_keys(title, TITLE)
            for alias in fields.get("aliases") or []:
                head_names += name_keys(str(alias), TITLE)
        for a, b in pieces(lines, i, end):
            first = a == i
            body = lines[a + 1 : b] if first and raw else lines[a:b]
            names = [(k, a + 1, w, e) for k, w, e in head_names] if first else []
            cells, links, filled = [], 0, 0
            for j, line in enumerate(body, a + 2 if first and raw else a + 1):
                if not line:
                    continue
                filled += 1
                if line[0] == "|":
                    cell = line.split("|", 2)[1].strip()
                    if len(cell) > 2 and cell[0] == "`" and cell[-1] == "`" and "`" not in cell[1:-1]:
                        cells.append(cell[1:-1])
                        names += [(k, j, w, e) for k, w, e in name_keys(cell, ROW)]
                elif line[0] in " -*+0123456789" and LINK_ITEM.match(line):
                    links += 1
            flags = (TOC if links >= 4 and links * 10 >= filled * 6 else 0) | (TABLE if len(cells) >= 3 else 0)
            f_names = " . ".join(cells)
            if top and first:
                f_names = " . ".join([str(x) for x in fields.get("aliases") or []] + [str(fields.get("summary") or "")] + [f_names])
            text = HASH.sub(" ", LINK_TARGET.sub("]", "\n".join(body)))
            units.append((a + 1, b + 1, i + 1, level, mark, heading, "\x1f".join(trail), flags,
                          f_heading, f_trail, with_parts(f_names), with_parts(text), names))
    here = (source + "/" + rel).rsplit("/", 1)[0]
    links = set()  # the pages and headings of the library this page leads to
    for line in lines[start:]:
        if "](" in line:
            for target, mark in PAGE_LINK.findall(line):
                links.add((os.path.normpath(here + "/" + target).replace(os.sep, "/"), mark))
    whole = str(fields.get("part_of") or "")  # the page this one was cut from
    return rel, title, str(fields.get("url") or ""), str(fields.get("license") or ""), with_parts(title), units, links, source + "/" + whole if whole else ""


SCHEMA = """
CREATE TABLE meta(name TEXT PRIMARY KEY, value TEXT) WITHOUT ROWID;
CREATE TABLE sources(n INTEGER PRIMARY KEY, id TEXT, kind TEXT, official INTEGER, name TEXT, license TEXT, pages INTEGER, first INTEGER, last INTEGER);
CREATE TABLE pages(n INTEGER PRIMARY KEY, source INTEGER, path TEXT, title TEXT, url TEXT, license TEXT, links INTEGER DEFAULT 0, family INTEGER);
CREATE TABLE units(n INTEGER PRIMARY KEY, page INTEGER, line INTEGER, end INTEGER, hline INTEGER, level INTEGER, anchor TEXT, heading TEXT, trail TEXT, flags INTEGER,
                   links INTEGER DEFAULT 0);
CREATE TABLE names(key TEXT, unit INTEGER, line INTEGER, place INTEGER, tail INTEGER, PRIMARY KEY (key, unit, line)) WITHOUT ROWID;
CREATE VIRTUAL TABLE fts USING fts5(title, heading, trail, names, body, content='', tokenize='%s');
CREATE VIRTUAL TABLE words USING fts5vocab(fts, row);
""" % TOKENIZER


def say(text: str) -> None:
    print(f"nixlib: {text}", file=sys.stderr, flush=True)


def build() -> None:
    """Reads every page of docs/ and writes the index, as a new file that takes the place of the old one at the end."""
    started = time.time()
    stamp = fingerprint()
    known = catalog()
    ids = sorted(source_ids(), key=lambda s: (str(known.get(s, {}).get("kind") or "~"), s))  # a kind is one range of numbers
    jobs = []
    for s in ids:
        folder = DOCS / s
        jobs += [(s, f, str(known.get(s, {}).get("name") or s)) for f in sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*.md"))]
    if not jobs:
        raise SystemExit(f"nixlib: no pages in {DOCS}")
    say(f"building the search index from {len(jobs):,} pages ...")
    CACHE.mkdir(parents=True, exist_ok=True)
    tmp = CACHE / f"nixlib-{os.getpid()}.tmp.sqlite"
    if tmp.exists():
        tmp.unlink()
    con = sqlite3.connect(str(tmp), isolation_level=None)
    con.executescript("PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF; PRAGMA cache_size=-200000; PRAGMA temp_store=MEMORY;")
    con.executescript(SCHEMA)
    con.execute("INSERT INTO fts(fts, rank) VALUES('rank', ?)", (f"bm25({', '.join(map(str, WEIGHTS))})",))
    con.execute("BEGIN")
    page_n = unit_n = 0
    names: list[tuple] = []
    number: dict[str, int] = {}                # of a page, by source/path
    heading_at: dict[tuple[int, str], int] = {}  # the section a page and an anchor stand for
    leads: list[tuple[int, set]] = []          # the links of each page
    cut_from: dict[int, str] = {}              # the page a part was cut from
    for source_n, source in enumerate(ids, 1):
        first, count = unit_n + 1, 0
        for job in (j for j in jobs if j[0] == source):
            page = index_page(job)
            if page is None:
                continue
            rel, title, url, license_, f_title, units, links, whole = page
            page_n += 1
            count += 1
            number[source + "/" + rel] = page_n
            if whole:
                cut_from[page_n] = whole
            if links:
                leads.append((page_n, links))
            con.execute("INSERT INTO pages(n, source, path, title, url, license) VALUES (?,?,?,?,?,?)", (page_n, source_n, rel, title, url, license_))
            rows, texts = [], []
            for u in units:
                unit_n += 1
                if u[0] == u[2]:  # the piece that starts with the heading
                    heading_at.setdefault((page_n, u[4]), unit_n)
                rows.append((unit_n, page_n) + u[:8])
                texts.append((unit_n, f_title) + u[8:12])
                names.extend((k, unit_n, line, place, tail) for k, line, place, tail in u[12])
            con.executemany("INSERT INTO units(n, page, line, end, hline, level, anchor, heading, trail, flags) VALUES (?,?,?,?,?,?,?,?,?,?)", rows)
            con.executemany("INSERT INTO fts(rowid, title, heading, trail, names, body) VALUES (?,?,?,?,?,?)", texts)
        e = known.get(source, {})
        con.execute("INSERT INTO sources VALUES (?,?,?,?,?,?,?,?,?)", (source_n, source, str(e.get("kind") or ""), int(bool(e.get("official"))),
                                                                      str(e.get("name") or source), str(e.get("license") or ""), count, first, unit_n))
    # How central a page is: from how many other pages a link leads to it, and to each of its headings.
    to_page: dict[int, int] = {}
    to_unit: dict[int, int] = {}
    for page, links in leads:
        seen = set()
        for target, mark in links:
            dest = number.get(target)
            if dest is None or dest == page:
                continue
            if dest not in seen:
                seen.add(dest)
                to_page[dest] = to_page.get(dest, 0) + 1
            unit = heading_at.get((dest, mark)) if mark else None
            if unit is not None:
                to_unit[unit] = to_unit.get(unit, 0) + 1
    # A page that was cut into parts is one family: a part is as central as the page it was cut from.
    family: dict[int, int] = {}
    for part in cut_from:
        top, steps = part, 0
        while top in cut_from and number.get(cut_from[top]) and steps < 8:
            top, steps = number[cut_from[top]], steps + 1
            to_page[part] = max(to_page.get(part, 0), to_page.get(top, 0))
        family[part] = top
    con.executemany("UPDATE pages SET family = ? WHERE n = ?", [(top, n) for n, top in family.items()])
    con.executemany("UPDATE pages SET links = ? WHERE n = ?", [(c, n) for n, c in to_page.items()])
    con.executemany("UPDATE units SET links = ? WHERE n = ?", [(c, n) for n, c in to_unit.items()])
    names.sort(key=lambda r: (r[0], r[1], r[2], r[4], r[3]))
    con.executemany("INSERT OR IGNORE INTO names VALUES (?,?,?,?,?)", names)
    con.execute("INSERT INTO fts(fts) VALUES('optimize')")
    seconds = time.time() - started
    con.executemany("INSERT INTO meta VALUES (?,?)", [("fingerprint", stamp), ("version", str(VERSION)), ("pages", str(page_n)), ("units", str(unit_n)),
                                                      ("seconds", f"{seconds:.1f}")])
    con.execute("COMMIT")
    con.close()
    os.replace(tmp, DB)
    say(f"index ready in {time.time() - started:.0f} s: {page_n:,} pages, {unit_n:,} sections and pieces, {DB.stat().st_size / 1e6:.0f} MB in {DB}")


def open_index(rebuild: bool = False) -> sqlite3.Connection:
    """The index, built first when it is missing or the pages changed since."""
    if rebuild or not DB.exists():
        build()
    for again in (True, False):
        con = sqlite3.connect(DB.as_uri() + "?mode=ro&immutable=1", uri=True)
        try:
            stamp = dict(con.execute("SELECT name, value FROM meta")).get("fingerprint")
        except sqlite3.DatabaseError:
            stamp = None
        if again and not rebuild and stamp != fingerprint():
            con.close()
            say("the pages changed since the index was built" if stamp else "the index is unreadable")
            build()
            continue
        return con
    raise SystemExit("nixlib: the index could not be built")


# ---------------------------------------------------------------------------------------------------------------------
# Understanding a question
# ---------------------------------------------------------------------------------------------------------------------

STOP = frozenset("""a an the of to in on for and or is are was were be been do does did done how what why when where which who whom i my me we our
you your it its this that these those with from by at as can could should would will shall may might must have has had if then than so not no
cannot cant dont doesnt didnt isnt arent wont im ive there here into about get gets getting got make makes making want need needs please
help way thing some any after before while without work works working use using used just also only still am t s computer""".split())

WHAT = re.compile(r"(?:what is|what are|what's|whats|what does|what do|meaning of|definition of|define|explain)\b")
WHAT_WORDS = {"mean", "means", "meaning", "stand", "stands", "definition", "define", "explain"}
VERSUS = re.compile(r"\b(?:differences? between|vs\.?|versus|compared? (?:to|with)|comparison)(?!\w)")
VERSUS_WORDS = {"difference", "differences", "between", "vs", "versus", "compare", "compared", "comparison"}
VERSUS_SAYS = re.compile(r"\b(?:vs\.?|versus|differences?|comparison|compared|comparing|alternatives?)(?!\w)", re.I)

# Other names for the same thing. A word of a question also finds the others of its line.
SAME = """
wifi|wi fi|wireless|wlan
rollback|roll back|rolling back
update|upgrade
remove|delete|uninstall
gc|garbage collection|garbage collector|collect garbage
suspend|sleep
gpu|graphics card|video card
sound|audio
screen|display|monitor
touchpad|trackpad
keymap|keyboard layout
virtualisation|virtualization
vm|virtual machine
colour|color
optimise|optimize
customise|customize
licence|license
config|configuration|configure
env|environment
dir|directory|folder
repo|repository
pkg|package
auth|authentication
cert|certificate
db|database
k8s|kubernetes
hm|home manager
wm|window manager
de|desktop environment
dm|display manager|login manager
login|log in|sign in
uefi|efi
timezone|time zone
hostname|host name
dualboot|dual boot
unfree|nonfree|non free|proprietary
drv|derivation
backlight|brightness
webcam|camera
hidpi|high dpi
oom|out of memory
bootloader|boot loader
mic|microphone
ssh|openssh
printer|printing
dotfiles|dot files
swapfile|swap file
filesystem|file system
symlink|symbolic link
reboot|restart
cronjob|cron job
nameserver|dns server
hotspot|access point
screenshot|screen shot
screencast|screen sharing|screen recording
substituter|binary cache
devshell|dev shell|development shell
freeze|hang|stuck
black screen|blank screen
secureboot|secure boot
fingerprint|fprint|fprintd
initrd|initramfs
automount|auto mount
usb stick|usb drive|flash drive
rpi|raspberry pi
arm64|aarch64
amd64|x86 64
xorg|x11|xserver|x server
disk encryption|encrypted disk|full disk encryption|luks
keybind|keybinding|key binding|key bind|keyboard shortcut|hotkey
slow|slowly|sluggish|performance
"""


def crude(word: str) -> str:
    """A rough stem, only to look a word up in SAME."""
    for end in ("ing", "ed", "es", "s"):
        if word.endswith(end) and len(word) - len(end) > 2 and not word.endswith("ss"):
            word = word[: -len(end)]
            break
    return word[:-1] if word.endswith("e") and len(word) > 3 else word


def _same() -> dict[str, list[list[str]]]:
    table: dict[str, list[list[str]]] = {}
    for line in SAME.split("\n"):
        ways = [w.split() for w in line.split("|") if w.strip()]
        for way in ways:
            table.setdefault(" ".join(map(crude, way)), []).extend(w for w in ways if w != way)
    return table


SAME_AS = _same()


class Term:
    """One thing a question asks for, and the ways it can be written: each way is words that stand next to each other."""

    def __init__(self, text: str, ways: list[list[str]], name: bool):
        self.text, self.name, self.weight = text, name, 0.0
        self.letters = "".join(WORD.findall(text.strip(".").rsplit(".", 1)[-1].lower()))  # of a name: its last part, as written
        self.first = self.last = 0  # the items of the question it stands for: from first up to last
        self.ways: list[list[str]] = []
        for way in ways:
            if way and way not in self.ways:
                self.ways.append(way)
        self.stems: list[str] = []  # each way as " stem stem ", to look for in a line of stems

    def match(self) -> str:
        return "(" + " OR ".join('"' + " ".join(way) + '"' for way in self.ways) + ")"


class Question:
    def __init__(self, text: str):
        self.text = " ".join(text.split())
        self.key = key(self.text)
        low = self.text.lower()
        self.what = bool(WHAT.match(low))      # asks what a thing is
        self.versus = bool(VERSUS.search(low))  # asks how two things differ
        stop = STOP | (WHAT_WORDS if self.what else set()) | (VERSUS_WORDS if self.versus else set())
        self.items: list[tuple[str, list[str], bool, bool]] = []  # (as written, its words, a name, a stop word)
        for chunk in re.sub(r"(?<=[A-Za-z0-9])=(?=[A-Za-z0-9])", "= ", self.text).split():  # Restart=always is a setting and a value
            written = chunk.strip("\"'“”‘’`?!,;:()[]{}")
            if re.fullmatch(r"[A-Za-z]+['’][A-Za-z]{1,2}", written):  # don't, what's
                written = re.sub(r"['’]", "", written)
            words = WORD.findall(written.lower())
            if not words:
                continue
            name = len(words) > 1 or bool(name_parts(written)) or any(c.isdigit() for c in written) or written[:1] == "-" or written[-1:] == "="
            self.items.append((written, words, name, not name and words[0] in stop))
        if all(item[3] for item in self.items):
            self.items = [(w, ws, n, False) for w, ws, n, _ in self.items]
        self.terms: list[Term] = []
        self.pairs: list[list[str]] = []  # the words from one term to the next, as they stand in the question
        i, before, since = 0, None, 0
        while i < len(self.items):
            written, words, name, stop = self.items[i]
            if stop:
                i += 1
                continue
            term, first = None, i
            for n in (3, 2, 1):  # the longest run of words that has other names
                run = self.items[i : i + n]
                if len(run) == n and not any(r[3] for r in run) and (n == 1 or not any(r[2] for r in run)):
                    all_words = [w for r in run for w in r[1]]
                    more = SAME_AS.get(" ".join(map(crude, all_words)))
                    if more:
                        term, i = Term(" ".join(r[0] for r in run), [all_words] + more, n == 1 and name), i + n
                        break
            if term is None:
                ways = [words]
                if name and 2 <= len(words) <= 3 and len("".join(words)) <= 24:
                    ways.append(["".join(words)])  # wi-fi is also wifi
                if len(words) == 1 and name_parts(written):
                    ways.append(name_parts(written).split())  # NetworkManager is also "network manager"
                if len(words) == 1 and not name and len(words[0]) > 5 and words[0].endswith("ly"):
                    ways.append([words[0][:-2]])  # slowly is also slow, which the stemmer does not see
                term, i = Term(written, ways, name), i + 1
            if before is not None and first - since <= 2:
                self.pairs.append([w for item in self.items[before.first : i] for w in item[1]])
            term.first, term.last = first, i
            self.terms.append(term)
            before, since = term, i
        self.words = [w for item in self.items for w in item[1]]
        self.phrase = ""               # the words as stems, filled in by search()
        self.needles: list[str] = []   # starts of words to cut a line around
        self.release = bool(re.search(r"\b(release|changelog|what'?s new|new in|breaking|deprecat\w*|removed in|since \d|\d\d\.\d\d)\b", low))
        self.package = bool(re.search(r"\b(packages?|pkgs?|version of|is there a|attribute name)\b", low))


class Stems:
    """Words as the index knows them. SQLite is asked, so that it is the same stemmer."""

    def __init__(self) -> None:
        self.con = sqlite3.connect(":memory:")
        self.con.execute(f"CREATE VIRTUAL TABLE t USING fts5(x, tokenize='{TOKENIZER}')")
        self.con.execute("CREATE VIRTUAL TABLE v USING fts5vocab(t, instance)")

    def __call__(self, texts: list[str]) -> list[list[str]]:
        self.con.execute("DELETE FROM t")
        self.con.executemany("INSERT INTO t(rowid, x) VALUES (?, ?)", list(enumerate(texts, 1)))
        out: list[list[tuple[int, str]]] = [[] for _ in texts]
        for term, doc, offset in self.con.execute("SELECT term, doc, offset FROM v"):
            out[doc - 1].append((offset, term))
        return [[t for _, t in sorted(row)] for row in out]

    def lines(self, texts: list[str]) -> list[str]:
        """Each text as " stem stem stem ", so that " stem stem " in it means: these words, together."""
        return [" " + " ".join(row) + " " if row else " " for row in self(texts)]


# ---------------------------------------------------------------------------------------------------------------------
# Finding
# ---------------------------------------------------------------------------------------------------------------------

KIND_WEIGHT = {"ecosystem": 0.95, "desktop": 0.92}  # sources about NixOS itself count 1; the general ones see K["general"]
GENERAL = {"linux", "man"}                          # and a wiki that is not NixOS's own
NAME_STRENGTH = {TITLE: (3.0, 1.6), HEAD: (2.2, 1.2), ROW: (1.5, 0.8)}  # an exact name, and the end of a longer name
NAME_SPREAD = {TITLE: 6.0, HEAD: 1.5, ROW: 3.0}  # a name that many sections have says less: how fast it loses its strength
K = {  # what a result gets its place for
    "text": 0.45,        # how well the text of the section fits, by the count SQLite keeps (bm25)
    "place": 0.55,       # the words stand in the heading ...
    "title": 0.9,        # ... or in the title of the page, which counts this much of a heading ...
    "trail": 0.45,       # ... or in a heading above or the name of the source
    "tight": 0.35,       # the part of "place" that is lost when the heading says much else too
    "stem": 0.6,         # a name that is only there in another form, as options for optionals
    "whole": 0.3,        # all words of the question stand next to each other
    "near": 0.15,        # two words of the question stand next to each other
    "about": 0.22,       # for every doubling of the sections of the page that have everything
    "about_most": 16,    # up to this many sections
    "part": 0.45,        # a name that is only a part of the question
    "setting": 0.8,      # and when that part is written as a setting: Restart=
    "per_source": 0.82,  # every further result from one source is worth this much less
    "per_page": 0.55,    # and from one page
    "central": 0.5,      # a page that many pages of its source link to, at the most
    "pointed": 0.3,      # a heading that many pages link to, at the most
    "glossary": 3.0,     # the entry of a glossary, for a question that asks what a thing is
    "subject": 1.3,      # the page whose title is the thing, for such a question
    "versus": 1.3,       # a heading or title that compares, for a question about a difference
    "pair": 2.0,         # both things of such a question are headings of one page
    "both": 4,           # how hard a section is held back that lacks a word of such a question (2 for other questions)
    "general": 0.7,      # a source about Linux in general, when the title of its page has nothing of the question
    "general_named": 0.9,  # and when the title has all of it: with equal fit NixOS's own page still comes first
    "context": 0.4,      # a heading that is the question in plain words, on a page about something else that nothing links to
}
SKIP_LINE = re.compile(r"\s*(?:`{3,}|~{3,}|#{1,6}\s|\|?[\s:|-]+\|?\s*$)")
LEAD = re.compile(r"^(?:(?:[-*+>]|\d+\.)\s+)+")


class Library:
    """The open index."""

    def __init__(self, con: sqlite3.Connection):
        self.con = con
        self.sources = {n: {"id": i, "kind": k, "official": bool(o), "name": name, "license": lic, "pages": pages, "first": first, "last": last}
                        for n, i, k, o, name, lic, pages, first, last in con.execute("SELECT * FROM sources")}
        self.total = int(con.execute("SELECT value FROM meta WHERE name = 'units'").fetchone()[0])
        self.stems = Stems()
        self._df: dict[str, int] = {}
        self._files: dict[str, list[str]] = {}

    def df(self, stem: str) -> int:
        """In how many sections a word is."""
        if stem not in self._df:
            row = self.con.execute("SELECT doc FROM words WHERE term = ?", (stem,)).fetchone()
            self._df[stem] = row[0] if row else 0
        return self._df[stem]

    def ranges(self, sources: list[str] | None, kinds: list[str] | None) -> list[tuple[int, int]] | None:
        """The numbers of the sections of the wanted sources, or None for all."""
        if not sources and not kinds:
            return None
        known_ids = {s["id"] for s in self.sources.values()}
        known_kinds = {s["kind"] for s in self.sources.values()}
        for wanted, known, what in ((sources or [], known_ids, "source"), (kinds or [], known_kinds, "kind")):
            for w in wanted:
                if w not in known:
                    raise SystemExit(f"nixlib: no {what} {w!r}. There are: {', '.join(sorted(k for k in known if k))}")
        out: list[tuple[int, int]] = []
        for s in sorted(self.sources.values(), key=lambda s: s["first"]):
            if (not sources or s["id"] in sources) and (not kinds or s["kind"] in kinds) and s["last"] >= s["first"]:
                if out and out[-1][1] + 1 == s["first"]:
                    out[-1] = (out[-1][0], s["last"])
                else:
                    out.append((s["first"], s["last"]))
        return out

    def match(self, expr: str, limit: int, ranges: list[tuple[int, int]] | None, ranked: bool = True) -> list[tuple]:
        sql = "SELECT rowid" + (", rank" if ranked else "") + " FROM fts WHERE fts MATCH ?"
        end = (" ORDER BY rank" if ranked else "") + " LIMIT ?"
        if ranges is None:
            return self.con.execute(sql + end, (expr, limit)).fetchall()
        out: list[tuple] = []
        for lo, hi in ranges:
            out += self.con.execute(sql + " AND rowid BETWEEN ? AND ?" + end, (expr, lo, hi, limit)).fetchall()
        return out

    def among(self, expr: str, ids: str) -> set[int]:
        """Which of these sections match."""
        return {r[0] for r in self.con.execute(f"SELECT rowid FROM fts WHERE fts MATCH ? AND rowid IN ({ids})", (expr,))}

    def lines(self, path: str) -> list[str]:
        if path not in self._files:
            try:
                self._files[path] = (DOCS / path).read_text(encoding="utf-8", errors="replace").split("\n")
            except OSError:
                self._files[path] = []
        return self._files[path]


def tidy(text: str, needles: list[str], width: int = 220) -> str:
    """A line of a page as one short line of plain text, cut around the first word that was asked for."""
    text = LEAD.sub("", " ".join(MD_LINK.sub(lambda m: m[1], text).replace("**", "").split()))
    if len(text) <= width:
        return text
    low = text.lower()
    at = min((p for p in (low.find(n) for n in needles) if p >= 0), default=0)
    start = max(0, at - width // 3)
    if start:
        start = text.rfind(" ", 0, start) + 1
    cut = text[start : start + width]
    if start + width < len(text):
        cut = cut.rsplit(" ", 1)[0] + " ..."
    return ("... " if start else "") + cut


def best_line(lib: Library, q: Question, lines: list[str], a: int, b: int, hline: int, first: bool = False) -> tuple[int, str]:
    """(number, text) of the line from a to b (b not included) that says most of what was asked."""
    picks = [(n, lines[n - 1]) for n in range(a, min(b, len(lines) + 1)) if n != hline and lines[n - 1].strip() and not SKIP_LINE.match(lines[n - 1])]
    if not picks:
        return a, ""
    if first:  # the heading is what was asked for: the section then starts with what it is
        return picks[0][0], tidy(picks[0][1], q.needles)
    best, most = 0, 0.0
    for i, line in enumerate(lib.stems.lines([with_parts(LINK_TARGET.sub("]", text)) for _, text in picks])):
        score = sum(t.weight for t in q.terms if any(way in line for way in t.stems))
        if score and len(q.terms) > 1 and q.phrase in line:
            score += 0.5
        if score > most + 1e-9:
            best, most = i, score
    return picks[best][0], tidy(picks[best][1], q.needles)


def search(lib: Library, text: str, limit: int = 10, sources: list[str] | None = None, kinds: list[str] | None = None,
           unknown: list[str] | None = None, explain: bool = False) -> list[dict]:
    """The best sections for a question, as dictionaries with the fields of --json. unknown gets the words that no page has."""
    q = Question(text)
    con, ranges = lib.con, lib.ranges(sources, kinds)
    if ranges is not None and not ranges:
        return []

    def inside(unit: int) -> bool:
        return ranges is None or any(lo <= unit <= hi for lo, hi in ranges)

    # How rare each term is; a way of writing that no page has is dropped, and so is a term without any way left.
    last = {}  # the last part of a name with dots, which is how most pages write it: mkIf for lib.mkIf
    for t in q.terms:
        if t.name and "." in t.text.strip("."):
            end = WORD.findall(t.text.strip(".").rsplit(".", 1)[1].lower())
            if end and end not in t.ways and len("".join(end)) > 3:
                t.ways.append(end)
                last[id(t)] = end
    ways = [way for t in q.terms for way in t.ways]
    stems = iter(lib.stems([" ".join(way) for way in ways]))
    for t in list(q.terms):
        kept, most = [], 0
        for way in t.ways:
            row = next(stems)
            df = min((lib.df(s) for s in row), default=0)
            if way is last.get(id(t)) and df > lib.total // 100:  # but not when it is a word that is everywhere, such as enable
                continue
            if df:
                kept.append(way)
                t.stems.append(" " + " ".join(row) + " ")
                most = max(most, df)
        if not kept:
            if unknown is not None:
                unknown.append(t.text)
            q.terms.remove(t)
            continue
        t.ways = kept
        t.weight = math.log(1 + lib.total / (1 + most)) * (1.25 if t.name else 1.0)
    if not q.terms:
        return []
    total = sum(t.weight for t in q.terms)
    for t in q.terms:
        t.weight /= total
    q.phrase = " " + " ".join(lib.stems([" ".join(q.words)])[0]) + " "
    q.needles = sorted({w[:5] if len(w) > 6 else w for t in q.terms for way in t.ways for w in way if len(w) > 2}, key=len, reverse=True)

    # 1. Sections that have every term, then sections that have some of them.
    groups = [t.match() for t in q.terms]
    either = " OR ".join(groups)
    found: dict[int, float] = {}
    for unit, rank in lib.match(" AND ".join(groups), 200, ranges):
        found[unit] = -rank
    every = set(found)
    if len(q.terms) > 1:
        for unit, rank in lib.match(either, 300, ranges):
            found.setdefault(unit, -rank)
    high = max(found.values(), default=1.0)

    # 2. The words of the question next to each other, all of them.
    whole: set[int] = set()
    if len(q.words) > 1:
        for (unit,) in lib.match('"' + " ".join(q.words) + '"', 200, ranges, ranked=False):
            whole.add(unit)
            found.setdefault(unit, high * 0.7)

    # 3. Names that are exactly what was asked: a title, a heading, a row of a table.
    exact: dict[int, tuple[float, int, int]] = {}
    full: set[int] = set()  # sections whose name is the whole question

    part_of: dict[int, set] = {}  # for a comparison: which parts of the question a section is the name of
    under: dict[int, str] = {}    # for lib.getExe found as getExe: what must stand above it

    def names(k: str, scale: float, rows_too: bool, sure: bool, part: tuple | None = None, above: str = "") -> None:
        rows = [r for r in con.execute("SELECT unit, line, place, tail FROM names WHERE key = ? LIMIT 3000", (k,)) if inside(r[0]) and (rows_too or r[2] != ROW)]
        if len(rows) > 80:  # a name that is everywhere, such as "enable": it only helps a section that was found anyway
            rows = [r for r in rows if r[0] in found]
        count: dict[tuple[int, int], int] = {}
        for _, _, place, tail in rows:
            count[(place, tail)] = count.get((place, tail), 0) + 1
        for unit, line, place, tail in rows:
            strength = NAME_STRENGTH[place][tail] * scale / (1 + math.log2(count[(place, tail)]) / NAME_SPREAD[place])
            if strength > exact.get(unit, (0.0, 0, 0))[0]:
                exact[unit] = (strength, line, place)
                if above:
                    under[unit] = above
                else:
                    under.pop(unit, None)
            if part is not None and place != ROW:
                part_of.setdefault(unit, set()).add(part)
            if sure:  # the whole question is its name: it counts as having everything
                full.add(unit)
                every.add(unit)
                found.setdefault(unit, high)

    def forms(k: str) -> list[tuple[str, float]]:
        """A name, and with less weight its plural or singular: the page on a channel is called Channels."""
        if len(k) < 4 or k[-1].isdigit():
            return [(k, 1.0)]
        return [(k, 1.0), (k[:-1] if k.endswith("s") else k + "s", 0.8)]

    names(option_key(q.text), 1.0, True, True)
    asked = " ".join(w for t in q.terms for w in t.ways[0])
    for k, less in forms(asked) if q.what else [(asked, 1.0)]:
        if k != q.key or q.text[:1] == "-":
            names(k, 0.8 * less, q.package, True)  # "no sound" does not ask for the package that is called sound
    if len(q.items) == 1 and "." in q.items[0][0]:  # lib.getExe is lib.meta.getExe, builtins.toJSON is toJSON
        parts = q.items[0][0].split(".")
        for j in range(1, len(parts)):
            names(key(".".join(parts[j:])), 0.8, True, True, above="".join(WORD.findall(".".join(parts[:j]).lower())))
    share = [0.0] * len(q.items)  # how much of the question each of its words is
    for t in q.terms:
        for i in range(t.first, t.last):
            share[i] = t.weight / (t.last - t.first)
    for i in range(len(q.items)):  # a run of words of the question can be a name too: "nix flake update" in a longer question
        for j in range(i, min(len(q.items), i + 5)):
            if not q.items[i][3] and not q.items[j][3] and (i, j) != (0, len(q.items) - 1):
                run = " ".join(w for item in q.items[i : j + 1] for w in item[1])
                much = K["setting"] if i == j and q.items[i][0][-1:] == "=" else K["part"]  # in Restart=on-failure the setting is the name
                names(("- " if q.items[i][0][:1] == "-" else "") + run, much * sum(share[i : j + 1]), q.package, False, part=(i, j) if q.versus else None)
    new = ",".join(str(u) for u in exact if u not in found)
    if new:  # sections with such a name that the text search had not brought: how well do they fit
        for unit, rank in con.execute(f"SELECT rowid, rank FROM fts WHERE fts MATCH ? AND rowid IN ({new})", (either,)):
            found[unit] = -rank

    # 4. Which terms each section has, and which words stand together in it.
    cover: dict[int, float] = {}
    near: dict[int, float] = {}
    some = ",".join(str(u) for u in found if u not in every)
    if some:
        for t in q.terms:
            for unit in lib.among(t.match(), some):
                cover[unit] = cover.get(unit, 0.0) + t.weight
    pairs = [p for p in q.pairs if p != q.words]
    if pairs and found:
        ids = ",".join(map(str, found))
        for pair in pairs:
            for unit in lib.among('"' + " ".join(pair) + '"', ids):
                near[unit] = near.get(unit, 0.0) + 1.0 / len(pairs)

    # 5. Where the terms stand: in the heading, the title, the headings above.
    ids = ",".join(map(str, found))
    rows = con.execute(f"""SELECT u.n, u.page, u.line, u.end, u.hline, u.level, u.anchor, u.heading, u.trail, u.flags, p.source, p.path, p.title, p.url, p.license,
                                  p.links, u.links, COALESCE(p.family, p.n)
                           FROM units u JOIN pages p ON p.n = u.page WHERE u.n IN ({ids})""").fetchall()
    texts = sorted({r[7] for r in rows} | {r[8] for r in rows} | {r[12] for r in rows} | {s["name"] for s in lib.sources.values()})
    stemmed = dict(zip(texts, lib.stems.lines([with_parts(t.replace("\x1f", " / ")) for t in texts])))
    single = len(q.terms) == 1
    plain_words = not any(t.name for t in q.terms)  # no name of an option, a function, a setting or a command in the question
    sides: dict[int, set] = {}  # for a comparison: the parts of the question that the headings of a page name
    for r in rows:
        if r[0] in part_of:
            sides.setdefault(r[1], set()).update(part_of[r[0]])
    both = {page for page, parts in sides.items() if any(a[1] < b[0] for a in parts for b in parts)}
    about: dict[int, int] = {}  # how many sections of a page have everything: such a page is about the question
    for r in rows:
        if single or r[0] in every:
            about[r[17]] = about.get(r[17], 0) + 1  # by family: a page that was cut into parts counts as one
    scored = []
    for n, page, line, end, hline, level, anchor, heading, trail, flags, source_n, path, title, url, license_, to_page, to_heading, family in rows:
        source = lib.sources[source_n]
        in_heading, in_title, in_trail = stemmed[heading], stemmed[title], stemmed[trail] + stemmed[source["name"]]
        place = in_h = in_t = 0.0
        for t in q.terms:
            hit = next((way for way in t.stems if way in in_heading), None)
            if hit:
                # a name must stand there as it is written: lib.optionals is not lib.options, whatever the stemmer makes of it
                place += t.weight * (1.0 if not t.name or t.letters in "".join(WORD.findall(heading.lower())) else K["stem"])
                in_h += hit.count(" ") - 1
                continue
            hit = next((way for way in t.stems if way in in_title), None)
            if hit:
                place += t.weight * K["title"] * (1.0 if not t.name or t.letters in "".join(WORD.findall(title.lower())) else K["stem"])
                in_t += hit.count(" ") - 1
            elif any(way in in_trail for way in t.stems):
                place += t.weight * K["trail"]
        tight = max(in_h / max(in_h, len(WORD.findall(heading)), 1), in_t / max(in_t, len(WORD.findall(title)), 1))
        if n in full:
            place = tight = 1.0
        covered = 1.0 if single or n in every else cover.get(n, 0.0)
        strength, name_line, name_place = exact.get(n, (0.0, 0, 0))
        # How central the page is in its source, and the heading: by the pages that link to them.
        size = math.log(2 + source["pages"])
        central = min(1.0, math.log(1 + to_page) / size)
        if source["pages"] < 30:  # in a small source the links say little
            central = max(central, 0.3)
        if source["id"].endswith("-packages"):  # and in a list they are only the way through it
            central = 0.0
        pointed = min(1.0, math.log(1 + to_heading) / size)
        lift = 1.0 + K["central"] * central + K["pointed"] * pointed
        if strength and name_place == HEAD and plain_words and not any(way in in_title for t in q.terms for way in t.stems):
            # "Install fonts" as a heading says little when the page is about something else; a page many others lead to is trusted more
            strength *= K["context"] + (1.0 - K["context"]) * central
        if q.what and n in full and name_place == HEAD and "glossary" in title.lower():
            # a glossary says what the thing is, however many other headings have the same name
            strength = max(strength, NAME_STRENGTH[HEAD][0] * 0.8)
            lift *= K["glossary"]
        elif q.what and n in full and name_place == TITLE:
            lift *= K["subject"]
        if q.versus and VERSUS_SAYS.search(heading + " / " + title):
            lift *= K["versus"]
        if page in both and n in part_of:  # Wants= and Requires= are headings of one page: that page compares them
            lift *= K["pair"]
        if n in under and under[n] not in "".join(WORD.findall(f"{source['id']} {path} {title} {heading}".lower())):
            strength *= K["stem"]  # builtins.fetchGit is not the fetchgit of another place
        if source["kind"] in GENERAL or (source["kind"] == "wiki" and not source["official"]):
            # NixOS's own pages come first, but not before a general page that is about the very thing that was asked
            named = sum(t.weight for t in q.terms if any(way in in_title for way in t.stems))
            weight = K["general"] + (K["general_named"] - K["general"]) * named
        else:
            weight = KIND_WEIGHT.get(source["kind"], 1.0)
        if ("release-notes" in source["id"] or path.startswith("release-notes/")) and not q.release:
            weight *= 0.5
        if source["id"].endswith("-packages") and not (strength and name_place == ROW):
            weight *= 0.8 if q.package else 0.35
        if "rfc" in source["id"]:
            weight *= 0.75
        if flags & TOC and n not in full:
            weight *= 0.4
        text_fit = 1.0 if n in full else min(found[n] / high, 1.0)
        fit = K["text"] * text_fit + K["place"] * place * (1 - K["tight"] + K["tight"] * tight) + (K["whole"] if n in whole or n in full else 0.0) + K["near"] * near.get(n, 0.0)
        alone = covered ** (K["both"] if q.versus else 2) * fit * weight * (1.0 + strength) * lift  # a comparison needs both sides
        score = alone * (1.0 + K["about"] * math.log2(min(about.get(family, 1), K["about_most"])))  # only the first section shown of a page gets this
        why = f"text {found[n] / high:.2f} place {place:.2f} tight {tight:.2f} whole {int(n in whole)} near {near.get(n, 0.0):.2f} covered {covered:.2f} source {weight:.2f} name {strength:.2f} about {about.get(family, 1)} lift {lift:.2f} ({to_page} links)" if explain else ""
        scored.append((score, n, page, line, end, hline, anchor, heading, trail, flags, source, path, title, url, license_, name_line if strength else 0, name_place, why, alone, family))
    scored.sort(key=lambda r: (-r[0], r[1]))

    # 6. One piece for each section, and not everything from one page or one source.
    best: dict[tuple[int, int], tuple] = {}
    for r in scored:
        best.setdefault((r[2], r[5]), r)
    pool: list[tuple] = []
    per_page: dict[int, int] = {}
    for r in sorted(best.values(), key=lambda r: (-r[0], r[1])):
        if per_page.get(r[19], 0) < 3:  # a page with fifty fitting sections must not be all there is to choose from
            per_page[r[19]] = per_page.get(r[19], 0) + 1
            pool.append(r)
            if len(pool) >= max(60, limit * 6):
                break
    per_source: dict[str, int] = {}
    per_page = {}
    seen: set[tuple] = set()
    out: list[dict] = []
    while pool and len(out) < limit:
        r = max(pool, key=lambda r: (r[18] if r[19] in per_page else r[0]) * K["per_source"] ** per_source.get(r[10]["id"], 0) * K["per_page"] ** per_page.get(r[19], 0))
        pool.remove(r)
        score, n, page, line, end, hline, anchor, heading, trail, flags, source, path, title, url, license_, name_line, name_place, why, alone, family = r
        if family in per_page:
            score = alone
        lines = lib.lines(f"{source['id']}/{path}")
        if name_line and name_place == ROW and 0 < name_line <= len(lines):
            at, text = name_line, tidy(lines[name_line - 1], q.needles)
        else:
            at, text = best_line(lib, q, lines, line, end, hline, n in full and line == hline)
            if line == hline and not flags & TABLE:
                at = hline
        same = (source["id"], key(heading), key(text)[:80])
        if same in seen:  # the same text on another page, such as an option that every command has
            continue
        seen.add(same)
        shown = score * K["per_source"] ** per_source.get(source["id"], 0) * K["per_page"] ** per_page.get(family, 0)
        per_source[source["id"]] = per_source.get(source["id"], 0) + 1
        per_page[family] = per_page.get(family, 0) + 1  # the parts of a page that was cut count as that one page
        top = heading == title and not trail
        out.append({"rank": len(out) + 1, "score": round(shown, 4), "source": source["id"], "kind": source["kind"], "official": source["official"],
                    "title": title, "heading": "" if top else " > ".join([t for t in trail.split("\x1f") if t] + [heading]),
                    "path": f"docs/{source['id']}/{path}", "line": at, "anchor": anchor, "url": url, "license": license_, "snippet": text})
        if explain:
            out[-1]["why"] = why + " | " + ", ".join(f"{t.text}={t.weight:.2f}" for t in q.terms)
    return out


# ---------------------------------------------------------------------------------------------------------------------
# The commands
# ---------------------------------------------------------------------------------------------------------------------


def shown(path: str) -> str:
    """A path of the library, written so that it opens from the folder someone is in."""
    full = ROOT / path
    try:
        rel = os.path.relpath(full)
    except ValueError:
        return str(full)
    return str(full) if rel.startswith("..") else rel


def cmd_find(args: list[str]) -> int:
    words, limit, sources, kinds, as_json, literal, explain = [], 10, None, None, False, False, False
    i = 0
    while i < len(args):
        a = args[i]
        if literal:
            words.append(a)
        elif a == "--":
            literal = True
        elif a == "--json":
            as_json = True
        elif a == "--explain":  # for whoever tunes the order: what each result got its place for
            explain = True
        elif a in ("-n", "-s", "-k"):
            if i + 1 >= len(args):
                raise SystemExit(f"nixlib: {a} needs a value")
            i += 1
            if a == "-n":
                if not args[i].isdigit() or int(args[i]) < 1:
                    raise SystemExit("nixlib: -n needs a number")
                limit = int(args[i])
            elif a == "-s":
                sources = [s for s in args[i].split(",") if s]
            else:
                kinds = [k for k in args[i].split(",") if k]
        elif re.fullmatch(r"-n\d+", a):
            limit = int(a[2:])
        else:
            words.append(a)
        i += 1
    if not words:
        raise SystemExit("nixlib: find needs words to look for")
    lib = Library(open_index())
    unknown: list[str] = []
    results = search(lib, " ".join(words), limit, sources, kinds, unknown, explain)
    if unknown:
        say("no page has: " + ", ".join(unknown))
    if not results:
        say("nothing found")
        return 1
    bold, plain_, dim = ("\033[1m", "\033[0m", "\033[2m") if sys.stdout.isatty() and not os.environ.get("NO_COLOR") else ("", "", "")
    for r in results:
        if as_json:
            print(json.dumps(r, ensure_ascii=False))
        else:
            where = r["title"] + (" > " + r["heading"] if r["heading"] else "")
            print(f"{r['rank']:2}. {bold}{where}{plain_}\n    {r['source']}  {dim}{shown(r['path'])}:{r['line']}{plain_}\n    {r['snippet']}")
            if explain:
                print(f"    {dim}{r['score']} = {r['why']}{plain_}")
    return 0


def locate(path: str) -> Path | None:
    """The page that is meant: a path as find prints it, from here, from the repository or from docs/, with or without .md."""
    for base in (Path.cwd(), ROOT, DOCS):
        for name in (path, path + ".md"):
            f = base / name
            if f.is_file():
                return f
    return None


def cmd_show(args: list[str]) -> int:
    if len(args) != 1:
        raise SystemExit("nixlib: show needs one PATH or PATH#ANCHOR")
    path, _, anchor = args[0].partition("#")
    line = 0
    f = locate(path)
    if f is None and re.search(r":\d+$", path):  # as find prints it: PATH:LINE is the section around that line
        path, _, number = path.rpartition(":")
        f, line = locate(path), int(number)
    if f is None:
        raise SystemExit(f"nixlib: no page {path}")
    if not anchor and not line:
        sys.stdout.write(f.read_text(encoding="utf-8", errors="replace"))
        return 0
    _, lines, start = read_page(f)
    heads = headings(lines, start)
    marks = anchors(heads)
    if anchor:
        wanted = [anchor, anchor.lower(), slug(anchor)]
        k = next((marks.index(w) for w in wanted if w in marks), None)
        if k is None:
            near = [m for m in marks if anchor.lower() in m][:20] or marks[:20]
            raise SystemExit(f"nixlib: no heading #{anchor} in {path}. There are: " + ", ".join("#" + m for m in near))
    else:
        k = max((j for j, h in enumerate(heads) if h[0] < line), default=None)
        if k is None:
            raise SystemExit(f"nixlib: no heading before line {line} in {path}")
    end = next((h[0] for h in heads[k + 1 :] if h[1] <= heads[k][1]), len(lines))
    sys.stdout.write("\n".join(lines[heads[k][0] : end]).rstrip("\n") + "\n")
    return 0


def cmd_sources(args: list[str]) -> int:
    known = catalog()
    rows = [("id", "kind", "official", "licence", "pages", "name")]
    for s in source_ids():
        e = known.get(s, {})
        pages = sum(1 for _ in (DOCS / s).rglob("*.md"))
        rows.append((s, str(e.get("kind") or "?"), "yes" if e.get("official") else "no", str(e.get("license") or "?"), f"{pages:,}", str(e.get("name") or s)))
    if len(rows) == 1:
        raise SystemExit(f"nixlib: no sources in {DOCS}")
    if "--json" in args:
        for r in rows[1:]:
            print(json.dumps(dict(zip(rows[0], r)), ensure_ascii=False))
        return 0
    widths = [max(len(r[c]) for r in rows) for c in range(5)]
    for r in rows:
        print("  ".join([r[0].ljust(widths[0]), r[1].ljust(widths[1]), r[2].ljust(widths[2]), r[3].ljust(widths[3]), r[4].rjust(widths[4]), r[5]]))
    return 0


# The share of its questions that each set must get right for "test" to pass: a little under what it scored when this
# version was made (tune 97%, holdout 90%, holdout2 83%). So "test" tells when a change to the tool or a refresh of the
# pages made the search worse. It doesn't say that the search is good enough: the scores of the two holdout sets say how good.
FLOORS = {"tune": 0.95, "holdout": 0.88, "holdout2": 0.80}


def cmd_test(args: list[str]) -> int:
    """questions.tsv: a question, a tab, a regular expression that must match one of the first five results
    (looked for in "source/path#anchor | title | heading", capitals don't matter), and for the questions that
    were kept apart a tab and the name of their set, which starts with holdout. Each set gets its own score, and
    the failed questions of a holdout set are only shown with --holdout."""
    if not QUESTIONS.is_file():
        raise SystemExit(f"nixlib: no {QUESTIONS}")
    lib = Library(open_index())
    sets: dict[str, list[int]] = {}
    started = time.time()
    for number, row in enumerate(QUESTIONS.read_text(encoding="utf-8").split("\n"), 1):
        cells = row.split("\t")
        if not row.strip() or row.startswith("#"):
            continue
        if len(cells) < 2:
            raise SystemExit(f"nixlib: {QUESTIONS.name} line {number}: no tab")
        question, wanted, name = cells[0].strip(), cells[1].strip(), (cells[2].strip() if len(cells) > 2 and cells[2].strip() else "tune")
        results = search(lib, question, 5)
        got = [f"{r['path'][5:]}#{r['anchor']} | {r['title']} | {r['heading']}" for r in results]
        ok = any(re.search(wanted, g, re.I) for g in got)
        score = sets.setdefault(name, [0, 0])
        score[0] += ok
        score[1] += 1
        if "-v" in args or (not ok and (not name.startswith("holdout") or "--holdout" in args)):
            print(f"{'ok  ' if ok else 'FAIL'}  {question}\n      wanted: {wanted}")
            for g in got if not ok else []:
                print(f"      got:    {g}")
    seconds = time.time() - started
    asked = sum(s[1] for s in sets.values())
    print("  ".join(f"{name}: {good}/{n} ({100 * good / n:.0f}%)" for name, (good, n) in sorted(sets.items(), key=lambda s: s[0] != "tune")) + f"  [{asked} questions, {1000 * seconds / max(asked, 1):.0f} ms each]")
    return 0 if sets and all(good >= FLOORS.get(name, 0.9) * n for name, (good, n) in sets.items()) else 1


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help", "help"):
        print(__doc__.strip())
        return 0 if argv else 2
    command, args = argv[0], argv[1:]
    if command == "find":
        return cmd_find(args)
    if command == "show":
        return cmd_show(args)
    if command == "index":
        open_index(rebuild=True).close()
        return 0
    if command == "sources":
        return cmd_sources(args)
    if command == "test":
        return cmd_test(args)
    raise SystemExit(f"nixlib: no command {command!r}. Try: find, show, index, sources, test")


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except BrokenPipeError:  # the reader had enough, as with "| head"
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        sys.exit(0)
    except KeyboardInterrupt:
        sys.exit(130)
