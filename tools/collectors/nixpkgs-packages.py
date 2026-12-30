#!/usr/bin/env python3
"""Nixpkgs packages: every package of the pinned commit, one table row each, laid out for grep.

The list is upstream's own package index, packages.json. It is taken from the channel release that was built from the
pinned commit. When no release was built from it, it is made as upstream's tarball job makes it: by evaluating
pkgs/top-level/packages-info.nix of the checkout, which takes several minutes and many gigabytes of memory.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import MAX_PAGE, PINS, USER_AGENT, Checkout, Source, collect, download, nixpkgs, safe_path  # noqa: E402

from _nixbuild import nix_build, nix_eval  # noqa: E402
from _renderdocs import relative  # noqa: E402

RELEASES = "https://releases.nixos.org/"
BUCKET = "https://nix-releases.s3.amazonaws.com/"   # the storage behind releases.nixos.org, which can list its folders
SEARCH = "https://search.nixos.org/packages?channel="
ROOM = MAX_PAGE - 3500   # for the rows of a page; a page ends here, or a little later when the names tell the pages apart better there
MOST = MAX_PAGE - 1000   # and here at the latest; the rest is for what stands above the rows
NESTED = 100             # a set inside a set has pages of its own from this many packages
HEAD = "| Attribute | Version | Description | Homepage | Licence | Flags | Main program |\n|---|---|---|---|---|---|---|\n"
FLAGS = ("unfree", "broken", "insecure")
UNREAD = {"cpeParts", "possibleCPEs", "purlParts", "githubId", "column"}   # marks of the big parts of the file that aren't used here
SPECIAL = re.compile(r"<https?://[^\s<>|]+>|[\\*\[\]<]|(?<=\])\(|\{(?=\{)|(?<=\{)\{|&(?=#?\w+;)|(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])")
URL = re.compile(r"[a-z][a-z0-9+.-]*://[^\s<>|`]+")

INTRO = """All {total} packages of Nixpkgs at commit `{revision}`, the one NixOS {release} is pinned to in this library. This is upstream's own list, the one behind [search.nixos.org/packages]({search}): what Nixpkgs offers on `x86_64-linux`, without aliases. {alias}

Every package is one row of a table, and the row starts with its full attribute name:

```
| Attribute | Version | Description | Homepage | Licence | Flags | Main program |
```

- **Attribute**: the name to install it with, as in `environment.systemPackages = [ pkgs.{example} ];` or `nix-shell -p {example}`. Capitals matter. A part of a name that Nix can't read as a plain name is in quotes{quoted}.
- **Licence**: the SPDX identifier, or the name Nixpkgs gives a licence that has none. `AND`, `OR` and `WITH` are upstream's. Licences with commas between them are a list that upstream gives without saying how they go together.
- **Flags**: `unfree` (needs `nixpkgs.config.allowUnfree`), `broken` (marked as not building), `insecure` (has known vulnerabilities and is refused unless permitted).
- **Main program**: the program that `nix run` and `lib.getExe` start, when the package names one.

## How to search

```sh
# A package by its exact name. Capitals matter: add -i when you aren't sure of them.
grep -rn '^| `{example}` |' docs/nixpkgs-packages

# A package in a set: its name includes the set.
grep -rn '^| `{in_set}` |' docs/nixpkgs-packages

# All names that start with something.
grep -rn '^| `{example_start}' docs/nixpkgs-packages

# Words of a description. A hit is the whole row, so it shows the name and the version too.
grep -rni 'web browser' docs/nixpkgs-packages
```

- Search a description for words, not for punctuation. A character that means something in Markdown, such as `|`, `*`, `[`, `<`, `$` or a backslash, can have a backslash in front of it here.
- Upstream has some sets under more than one name{twice}, so a search by words can find the same package several times.
- Without grep: the pages are in the order of the names. Capitals count as small letters, quotes don't count, and the characters go in the order `+` `-` `.`, digits, `@`, `_`, letters. Each page is named after the first and the last name on it, cut to as many letters as tell it from the pages next to it.

## Top level

[Top-level packages]({top}): {top_total} packages on {top_pages} pages. These are installed by their name alone.

## Package sets

{sets_total} packages in {sets} sets. A package in a set is installed with the name of the set in front, such as `{in_set}`. A set inside a set has pages of its own when it holds {nested} packages or more, counting those of the sets inside it; a smaller one is in the table of the set around it. The numbers are those of the packages on the set's own pages.

| Set | Packages | Pages |
|---|---|---|
"""


def fetch(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": USER_AGENT}), timeout=120) as r:
        return r.read()


def channel_release(release: str, revision: str) -> str:
    """The folder on releases.nixos.org of the channel release that was built from this commit, or "" when there is none."""
    try:
        listing = fetch(f"{BUCKET}?delimiter=/&prefix=nixos/{release}/").decode("utf-8")
        for key in sorted(set(re.findall(r"<(?:Key|Prefix)>(nixos/[^<]*?)/?</(?:Key|Prefix)>", listing))):
            if key.endswith("." + revision[:12]) and fetch(f"{RELEASES}{key}/git-revision").decode("ascii").strip() == revision:
                return key
    except (urllib.error.URLError, OSError, UnicodeError) as e:
        print(f"nixpkgs-packages: the releases can't be listed ({e})", file=sys.stderr)
    return ""


def unbrotli(data: bytes, pkgs: Checkout) -> bytes:
    try:
        import brotli
    except ImportError:
        tool = shutil.which("brotli") or str(nix_build(pkgs.path, "brotli", "brotli") / "bin/brotli")
        return subprocess.run([tool, "--decompress", "--stdout"], input=data, capture_output=True, check=True).stdout
    return brotli.decompress(data)


def evaluated(pkgs: Checkout) -> str:
    """packages.json as upstream's pkgs/top-level/make-tarball.nix makes it."""
    print("nixpkgs-packages: no channel release of the pinned commit, so the list is evaluated; this takes a while", file=sys.stderr)
    return nix_eval(f"import {pkgs.path}/pkgs/top-level/packages-info.nix {{}}").replace(f"{pkgs.path}/", "")


def packages(pkgs: Checkout) -> dict[str, dict]:
    release = channel_release(PINS["release"], pkgs.revision)
    if release:
        raw = download(f"{RELEASES}{release}/packages.json.br", f"nixpkgs-packages/{release.rsplit('/', 1)[1]}.packages.json.br").read_bytes()
        text = (raw if raw[:1] == b"{" else unbrotli(raw, pkgs)).decode("utf-8")
    else:
        text = evaluated(pkgs)
    return json.loads(text, object_hook=lambda o: None if UNREAD & o.keys() else o)["packages"]


def text(s: object) -> str:
    """A cell of a table: one line, in which nothing works as Markdown except code between backticks and a <link>."""
    s = " ".join(str(s or "").split())
    parts = s.split("`")
    if len(parts) % 2 == 0 or any(not p or p != p.strip() or "'" in p for p in parts[1::2]):
        parts = [s]   # backticks that aren't around code, such as the `old' way of quoting
    for i in range(0, len(parts), 2):
        parts[i] = SPECIAL.sub(lambda m: m[0] if len(m[0]) > 1 else "\\" + m[0], parts[i]).replace("`", "\\`")
        for pair in "~$":   # these work in twos only
            if s.count(pair) > 1:
                parts[i] = parts[i].replace(pair, "\\" + pair)
    return "`".join(parts).replace("|", "\\|")


def homepage(x: object) -> str:
    return " ".join(f"<{u}>" if URL.fullmatch(u) else text(u) for u in (x if isinstance(x, list) else [x] if x else []))


def licence(x: object, top: bool = True) -> str:
    if isinstance(x, list):
        return ", ".join(filter(None, (licence(l) for l in x)))
    if isinstance(x, dict):
        if "licenses" in x:
            inner = [licence(l, False) for l in x["licenses"]]
            joined = f" {x.get('operator', 'AND')} ".join(inner)
            return joined if top or len(inner) == 1 else f"({joined})"
        if "exception" in x:
            return f"{licence(x.get('license'), False)} WITH {licence(x['exception'], False)}"
        return str(x.get("spdxId") or x.get("fullName") or x.get("shortName") or "")
    return str(x or "")


def row(name: str, p: dict) -> str:
    m = p.get("meta") or {}
    assert not set("`|\n") & set(name), name
    flags = ", ".join(f for f in FLAGS if m.get(f))
    cells = (f"`{name}`", text(p.get("version")), text(m.get("description")), homepage(m.get("homepage")), text(licence(m.get("license"))), flags, text(m.get("mainProgram")))
    return "| " + " | ".join(cells) + " |\n"


def order(name: str) -> tuple[str, str]:
    return name.replace('"', "").lower(), name


def common(a: str, b: str) -> int:
    n = 0
    while n < min(len(a), len(b)) and a[n] == b[n]:
        n += 1
    return n


def cut(rows: list[tuple[str, str]]) -> list[list[tuple[str, str]]]:
    """(short name, row) in order -> the pages, each with as many rows as fit."""
    pages, size, last = [[]], 0, ""
    for item in rows:
        name, more = order(item[0])[0], size + len(item[1])
        if pages[-1] and (more > MOST or more > ROOM and not name.startswith(last)):   # not between fvwm and fvwm2: no start of a name tells those apart
            pages.append([])
            size = 0
        pages[-1].append(item)
        size += len(item[1])
        last = name
    return pages


def spans(pages: list[list[tuple[str, str]]]) -> list[tuple[str, str]]:
    """For each page the shortest starts of its first and last name that tell it from the pages next to it."""
    ends = [(order(p[0][0])[0], order(p[-1][0])[0]) for p in pages]
    out = []
    for i, (first, last) in enumerate(ends):
        inner = common(first, last) + 1
        before = common(first, ends[i - 1][1]) + 1 if i else 1
        after = common(last, ends[i + 1][0]) + 1 if i + 1 < len(ends) else 1
        out.append((whole(first, max(inner, before)), whole(last, max(inner, after))))
    return out


def whole(name: str, n: int) -> str:
    """The first n letters of a name, and more when they end in the middle of a word break."""
    while n < len(name) and not name[n - 1].isalnum():
        n += 1
    return name[:n]


def number(n: int) -> str:
    return f"{n:,} package{'' if n == 1 else 's'}"


def write(c, folder: str, title: str, where: str, url: str, rows: list[tuple[str, str]], more: str = "") -> int:
    """One page with all rows, or a page that lists the pages they are on. Returns the number of pages with rows."""
    pages = cut(rows)
    search = "How to search: [Nixpkgs packages](%s#how-to-search)."
    if len(pages) == 1:
        body = f"# {title}\n\n{number(len(rows))} {where}. {search % relative('index', folder)}{more}\n\n{HEAD}{''.join(r for _, r in rows)}"
        assert len(body) <= MAX_PAGE and c.page(folder, title=title, body=body, url=url, packages=len(rows)) == folder
        return 1
    lines, taken = [], set()
    for page, (start, end) in zip(pages, spans(pages)):
        span = start if start == end else f"{start} to {end}"
        path = safe_path(f"{folder}/{start}" if start == end else f"{folder}/{start}_to_{end}")
        assert path not in taken and "/" not in start + end, path
        taken.add(path)
        name = f"{title}: {span}"
        body = (f"# {name}\n\n{len(page):,} of the {number(len(rows))} {where}: [all pages]({relative(folder, path)}). "
                f"{search % relative('index', path)}\n\n{HEAD}{''.join(r for _, r in page)}")
        assert len(body) <= MAX_PAGE and c.page(path, title=name, body=body, url=url, packages=len(page), part_of=f"{folder}.md") == path
        lines.append(f"| [{text(span)}]({relative(path, folder)}) | `{page[0][0]}` | `{page[-1][0]}` | {len(page):,} |\n")
    body = (f"# {title}\n\n{number(len(rows))} {where}, on {len(pages)} pages in the order of their names. "
            f"{search % relative('index', folder)}{more}\n\n| Page | First | Last | Packages |\n|---|---|---|---|\n{''.join(lines)}")
    assert c.page(folder, title=title, body=body, url=url, packages=len(rows)) == folder
    return len(pages)


def python3(pkgs: Checkout) -> str:
    """The set that python3Packages stands for, as pkgs/top-level/all-packages.nix says it."""
    found = re.search(r"^\s*python3Packages\s*=\s*(?:\w+\s+)?(python3\d+Packages)\s*;", (pkgs.path / "pkgs/top-level/all-packages.nix").read_text(encoding="utf-8"), re.M)
    return found[1] if found else ""


def main() -> None:
    pkgs = nixpkgs()
    release = PINS["release"]
    data = packages(pkgs)
    names = sorted(data, key=order)
    if limit := int(os.environ.get("NIXLIB_LIMIT") or 0):
        names = names[:: max(1, len(names) // limit)]
    paths = {n: re.findall(r'"[^"]*"|[^."]+', n) for n in names}   # a part of a name can be in quotes, with a dot in it
    assert all(".".join(p) == n for n, p in paths.items())
    inside = Counter(".".join(p[:i]) for p in paths.values() for i in range(1, len(p)))
    top = [(n, row(n, data[n])) for n in names if len(paths[n]) == 1]
    sets: dict[str, list[tuple[str, str]]] = {}
    for n in names:
        if len(p := paths[n]) > 1:
            holds = next((i for i in range(len(p) - 1, 1, -1) if inside[".".join(p[:i])] >= NESTED), 1)
            sets.setdefault(".".join(p[:holds]), []).append((".".join(p[holds:]), row(n, data[n])))
    assert len({s.lower() for s in sets}) == len(sets)
    where = {s: safe_path(f"sets/{s}") for s in sets}
    search = SEARCH + release
    source = Source(id="nixpkgs-packages", name="Nixpkgs packages", homepage=search, license="MIT", kind="reference", official=True,
                    description=f"Every package of Nixpkgs for NixOS {release}: attribute name, version, description, homepage, licence, flags and main program, in tables made for searching.",
                    attribution="Eelco Dolstra and the Nixpkgs/NixOS contributors",
                    changes="Made from the packages.json that upstream builds for its channel: one table row for each package with its name, version, description, "
                            "homepage, licence, flags and main program; the other fields, such as maintainers and platforms, are left out.")
    with collect(source, checkout=pkgs, license_files=["COPYING"]) as c:
        top_pages = write(c, "top-level", "Top-level packages", "of the top level of Nixpkgs", search, top)
        lines = []
        for s in sorted(sets, key=order):
            nested = [f"[`{t}`]({relative(where[t], where[s])})" for t in sorted(sets, key=order) if t.startswith(s + ".")]
            more = f"\n\nSets inside this one that have pages of their own: {', '.join(nested)}." if nested else ""
            n = write(c, where[s], f"Package set {s}", f"in the set `{s}`", f"{search}&query={s}", sets[s], more)
            lines.append(f"| [`{s}`]({relative(where[s], 'index')}) | {len(sets[s]):,} | {n} |\n")
        example = "firefox" if "firefox" in data else top[0][0]
        py3 = python3(pkgs)
        in_set = f"{py3}.requests" if f"{py3}.requests" in data else next(n for n in names if "." in n)
        alias = f"A name that only stands for another set is not in it: `python3Packages` is `{py3}` here." if py3 in sets else "A name that only stands for another set, such as `python3Packages`, is not in it."
        quoted = next((f', as in `{n}`' for n in names if n.endswith('+"')), "")
        twice = ", such as `perlPackages` and `perl5Packages`" if {"perlPackages", "perl5Packages"} <= sets.keys() else ""
        intro = INTRO.format(total=f"{len(names):,}", revision=pkgs.revision, release=release, search=search, example=example, in_set=in_set, example_start=example[:4],
                             alias=alias, quoted=quoted, twice=twice, top=relative("top-level", "index"), top_total=f"{len(top):,}", top_pages=top_pages,
                             sets_total=f"{len(names) - len(top):,}", sets=len(sets), nested=NESTED)
        c.page("index", title="Nixpkgs packages", body=f"# Nixpkgs packages\n\n{intro}{''.join(lines)}", url=search, packages=len(names))


if __name__ == "__main__":
    main()
