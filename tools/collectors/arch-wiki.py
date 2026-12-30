#!/usr/bin/env python3
"""arch-wiki: the English pages of the Arch Linux wiki, from the arch-wiki-docs package of Arch Linux.

The package is the official offline copy of the wiki: every page as HTML, made by Arch from the wiki itself. This collector
downloads it, leaves out the pages that are only about Arch as a project, and turns the rest into Markdown in a few processes.

    python3 -I tools/collectors/arch-wiki.py

ARCH_WIKI_DOCS_VERSION=20261101-1 takes that version from the Arch Linux Archive instead of the current one.
ARCH_WIKI_REPORT=/some/file.json writes down which pages were left out and why, and what became of the links.
"""
import concurrent.futures
import datetime
import html
import json
import os
import posixpath
import re
import subprocess
import sys
import tarfile
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import _arch_wiki_html as wiki  # noqa: E402
from common import CATALOG, DOCS, MAX_PAGE, USER_AGENT, WORK, Source, collect, download, headings, slug  # noqa: E402

SITE = "https://wiki.archlinux.org"
PACKAGE = "https://archlinux.org/packages/extra/any/arch-wiki-docs/"
ARCHIVE = "https://archive.archlinux.org/packages/a/arch-wiki-docs/"
LICENSE = "GFDL-1.3-or-later"
LICENSE_TEXT = "https://www.gnu.org/licenses/fdl-1.3.txt"
FOLDER = "usr/share/doc/arch-wiki/html/"
JOBS = 4
COLUMNS = "en/Template:Laptops_table_header.html"

# Since its rewrite of 2 January 2026 the tool that makes the package no longer works out a redirect whose name has a space in
# it: a link to "Kernel parameter" points at a file that isn't in the package. The last package from before that still has
# them, so the names of the redirects (not a word of text) come from that one. A page that was renamed since is linked on the wiki.
REDIRECTS_FROM = "20251202-1"

# The names the wiki's languages have in a page title, as in "Installation guide (Latviešu)": from the table in Help:i18n,
# with the older names some titles still have. Most languages have a folder of their own in the package; these stay in "en".
LANGUAGES = frozenset("""العربية|বাংলা|Bosanski|Български|粵語|Català|文言文|简体中文|正體中文|Hrvatski|Čeština|Česky|Dansk|Nederlands|Esperanto|Suomi|Français
|Deutsch|Ελληνικά|עברית|हिन्दी|Magyar|Bahasa Indonesia|Indonesia|Italiano|日本語|한국어|Latviešu|Lietuvių|Norsk Bokmål|فارسی|Polski|Português|Qhichwa|Română
|Русский|Српски|Slovenčina|Slovenský|Slovenščina|Español|Svenska|ไทย|Türkçe|Українська|Tiếng Việt""".replace("\n", "").split("|"))

# What is left out, because it is only about Arch Linux as a project and of no use on another distribution:
# 1. the namespace ArchWiki:, and Help: but for Help:Reading, which explains the words every other page uses;
# 2. a page of which every category is one of ARCH_ONLY, unless it is in KEEP;
# 3. pacman and its subpages, the pages named "Install Arch Linux ...", and the pages in DROP;
# 4. a category page that has no page and no category of this library in it.
ARCH_ONLY = frozenset(("About Arch", "Arch community", "Arch development", "Arch package guidelines", "Arch projects", "ArchWiki", "DeveloperWiki",
                       "Help", "Installation process", "Live Arch systems", "Package development", "Package management", "Package manager", "Sandbox", "Teams"))
KEEP = frozenset((
    "Help:Reading",
    "Nix", "Guix", "Pkgsrc",                                 # package managers that also run on other distributions
    "Ccache", "Debuginfod",                                  # tools for developers, filed under packaging only
    "Systemd-firstboot", "Systemd-repart",                   # parts of systemd, filed under installing only
    "Diskless system", "Multiboot USB drive", "USB flash installation medium", "Ventoy",   # booting and boot media
))
DROP = frozenset((
    "Main page", "Category:Languages",                       # the wiki's own front page and its list of languages
    "AUR helpers", "Arch IRC channels", "Arch Linux on a VPS", "Arch Security Team", "Arch-based distributions", "International communities",
    "Makepkg", "Namcap", "Official wallpapers", "Package Maintainer guidelines", "Pacserve", "Pkgfile", "Unofficial mirrors",
    "Unofficial user repositories",                          # also in a general category, but about Arch's project, packages and repositories
))

CONTENT = re.compile(r'<div id="mw-content-text"')
FOOT = re.compile(r'Retrieved from "<a[^>]*href="https://wiki\.archlinux\.org/index\.php\?title=([^"&]+)&amp;oldid=(\d+)"')
HEADING = re.compile(r'<h1 id="firstHeading"[^>]*>(.*?)</h1>', re.S)
EDITED = re.compile(r"This page was last edited on (\d{1,2}) (\w+) (\d{4})")
STATEMENT = re.compile(r'<li id="footer-info-copyright">(.*?)</li>', re.S)
CATEGORY = re.compile(r'title="Category:([^"]*)"')
REDIRECT = re.compile(r"<a ([^>]*\bmw-redirect\b[^>]*)>")
MARK = re.compile(r"\x05([^\x05\x06]*)\x06(\d+)\x04")
MONTHS = "January February March April May June July August September October November December".split()


def plain(markup: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", markup))).strip()


def fetch(address: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(address, headers={"User-Agent": USER_AGENT}), timeout=120) as r:
        return r.read()


def package_file(version: str) -> Path:
    """The package as Arch gives it: the current one from archlinux.org, another version from the Arch Linux Archive."""
    name = f"arch-wiki-docs-{version}-any.pkg.tar.zst"
    if not version:
        now = json.loads(fetch(PACKAGE + "json/"))
        name = now["filename"]
        file = download(PACKAGE + "download/", name)
        if file.stat().st_size != now["compressed_size"]:
            raise RuntimeError(f"{file}: {file.stat().st_size} bytes, the package is {now['compressed_size']}; delete it and run again")
        return file
    return download(ARCHIVE + name, name)


def pages_of(file: Path):
    """(path below the folder of the English pages, HTML) of every English page, and the fields of .PKGINFO last, as ("", text)."""
    try:
        archive = tarfile.open(file, "r:zst")   # Python 3.14 and later
    except (tarfile.TarError, ValueError):
        archive = tarfile.open(fileobj=subprocess.Popen(["zstd", "-dc", str(file)], stdout=subprocess.PIPE).stdout, mode="r|")
    info = ""
    with archive:
        for member in archive:
            if not member.isfile():
                continue
            if member.name == ".PKGINFO":
                info = archive.extractfile(member).read().decode("utf-8")
            elif member.name.startswith(FOLDER + "en/") and member.name.endswith(".html"):
                yield member.name[len(FOLDER) + 3 :], archive.extractfile(member).read().decode("utf-8")
    yield "", info


def target_of(here: str, href: str) -> tuple[str, str]:
    """(file below the folder of all languages, section) that a link in the page "here" leads to."""
    path, _, section = href.partition("#")
    return (posixpath.normpath(posixpath.join(posixpath.dirname("en/" + here), path)) if path else "en/" + here), section


def redirects_in(here: str, page: str, seen: Counter) -> None:
    for m in REDIRECT.finditer(wiki.content(page)):
        href, name = re.search(r'href="([^"]*)"', m[1]), re.search(r'title="([^"]*)"', m[1])
        if href and name:
            seen[(html.unescape(name[1]), *target_of(here, html.unescape(href[1])))] += 1


def table_of(seen: Counter, files: set[str]) -> dict[str, list[str]]:
    """name of a redirect -> [file it leads to, section]. A link can name a section of its own, so the section of the redirect
    is none when any link came without one, and the most used one otherwise."""
    found = defaultdict(Counter)
    for (name, file, section), n in seen.items():
        if file in files:
            found[name][(file, section)] += n
    table = {}
    for name, where in sorted(found.items()):
        per_file = Counter()
        for (file, _), n in where.items():
            per_file[file] += n
        file = min(per_file, key=lambda f: (-per_file[f], f))
        sections = {s: n for (f, s), n in where.items() if f == file}
        table[name] = [file, "" if "" in sections else min(sections, key=lambda s: (-sections[s], s))]
    return table


def old_redirects() -> dict[str, list[str]]:
    cache = WORK / "arch-wiki-docs" / f"redirects-{REDIRECTS_FROM}.json"
    if not cache.exists():
        seen, files = Counter(), set()
        for here, page in pages_of(package_file(REDIRECTS_FROM)):
            if here:
                files.add("en/" + here)
                redirects_in(here, page, seen)
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps(table_of(seen, files), ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
    return json.loads(cache.read_text(encoding="utf-8"))


def describe(here: str, page: str) -> dict:
    foot, shown, edited, statement = FOOT.search(page), HEADING.search(page), EDITED.search(page), STATEMENT.search(page)
    start, hidden, end = page.find('<div id="mw-normal-catlinks"'), page.find('<div id="mw-hidden-catlinks"'), page.find("</main>")
    title = urllib.parse.unquote(foot[1]).replace("_", " ") if foot else ""
    return {
        "file": "en/" + here,
        "title": title,
        "shown": plain(shown[1]) if shown else title,
        "revision": int(foot[2]) if foot else 0,
        "updated": f"{edited[3]}-{MONTHS.index(edited[2]) + 1:02}-{int(edited[1]):02}" if edited and edited[2] in MONTHS else "",
        "statement": plain(statement[1]) if statement else "",
        "categories": [html.unescape(c) for c in CATEGORY.findall(page[start : hidden if hidden > start else end])] if start > 0 else [],
    }


def left_out(d: dict) -> str:
    """Why a page isn't taken, or nothing. Category pages are decided afterwards."""
    title, categories = d["title"], d["categories"]
    language = re.search(r" \(([^()]+)\)$", title.split("/")[0]) or re.search(r" \(([^()]+)\)$", title)
    if (language and language[1] in LANGUAGES) or title.removeprefix("Category:") in LANGUAGES:
        return "not English"
    if not title or "GNU Free Documentation License 1.3 or later" not in d["statement"]:
        return "no licence statement"
    if title in KEEP or title.startswith("Category:") and title not in DROP:
        return ""
    if title.startswith("ArchWiki:") or title.startswith("Help:"):
        return "the wiki's own administration and editing help"
    if title in DROP or title == "Pacman" or title.startswith(("Pacman/", "Install Arch Linux")):
        return "only about Arch: its project, package manager, repositories or installer (by name)"
    if categories and all(c in ARCH_ONLY for c in categories):
        return "only about Arch: every category of the page is about Arch itself"
    return ""


def address(title: str, section: str = "") -> str:
    """Where the wiki shows a page: the way MediaWiki writes it."""
    quoted = urllib.parse.quote(title.replace(" ", "_"), safe=";@$!*(),/~:-._")
    return f"{SITE}/title/{quoted}" + ("#" + urllib.parse.quote(section.replace(" ", "_"), safe=";@$!*(),/~:-._&=+'?") if section else "")


def key_of(title: str) -> str:
    return urllib.parse.quote(title.replace(" ", "_"), safe="/:._-")


def path_of(title: str) -> str:
    space, _, rest = title.partition(":")
    return f"{space}/{rest}" if space in ("Category", "Help") and rest else title


def anchor(heading: str) -> str:
    """The anchor MediaWiki gives a heading, for the address of a part of a page."""
    text = re.sub(r"\\([!-/:-@\[-`{-~])", r"\1", heading).strip().replace(" ", "_")
    return urllib.parse.quote(text, safe=";@$!*(),/~:-._&=+'?")


def mend(source: str) -> int:
    """common.py writes a link to the page that a folder is named after, from a file in that folder, as "..md" (a subpage to
    its page, a part to the start of its page). Those links are put right here, and the size in the catalog with them."""
    folder, entry, mended = DOCS / source, CATALOG / "sources" / f"{source}.json", 0
    for f in sorted(folder.rglob("*.md")):
        here = f.parent.relative_to(folder).as_posix()

        def right(m: re.Match) -> str:
            page = posixpath.normpath(posixpath.join(here, m[1]))
            return f"]({posixpath.relpath(posixpath.dirname(page) or '.', here)}/{posixpath.basename(page)}.md{m[2] or ''})"

        text = f.read_text(encoding="utf-8")
        new, n = re.subn(r"\]\(((?:\.\./)*\.\.?)\.md(#[^)\s]*)?\)", right, text)
        if n:
            f.write_text(new, encoding="utf-8")
            mended += n
    if mended:
        about = json.loads(entry.read_text(encoding="utf-8"))
        about["bytes"] = sum(f.stat().st_size for f in folder.rglob("*.md"))
        entry.write_text(json.dumps(about, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return mended


def notice(version: str, statements: list[str], copyrights: str, disclaimer: str) -> str:
    return f"""ArchWiki, the wiki of Arch Linux: {SITE}

The pages in docs/arch-wiki/ are copies of pages of the ArchWiki. They were taken from the package arch-wiki-docs of
Arch Linux, version {version}, whose licence field is "{LICENSE}".

Licence
    What the wiki says at the foot of every page in that package:
        {' / '.join(statements)}
    What its page ArchWiki:Copyrights says:
        {copyrights}
    The wiki names no invariant sections and no cover texts.

Authors
    The contributors of the ArchWiki. Who wrote a page is in its history on the wiki: the address in the "url" field of
    the page, with ?action=history after it. The "revision" field of a page is the revision of the wiki that was copied:
    {SITE}/index.php?oldid= followed by that number shows it as it was.

Changes
    These pages are a modified version. Each page was converted from the HTML of the package to Markdown. Left out are the
    wiki's navigation, tables of contents, edit links, category bars, page footers, icons, and the notices for editors
    about the wiki's style. A page longer than {MAX_PAGE:,} characters was cut into parts at its headings. Links to other pages
    of this copy were made relative; links to wiki pages that are not in this copy point to {SITE}. A few lines of
    front matter were put above each page. Pages in other languages and pages that are only about Arch Linux as a
    project (its administration, package manager, repositories, packaging guidelines and installer) were not copied.
    The text itself was not changed.

Who changed and publishes it
    The changes above were made in {version[:4]} by the MegaNix contributors, with the script tools/collectors/arch-wiki.py of
    the collection MegaNix. The publisher of this modified version is MegaNix. The changes are under the same licence
    as the pages.

Disclaimer of the wiki (ArchWiki:General disclaimer)
        {disclaimer}

Permission is granted to copy, distribute and/or modify these pages under the terms of the GNU Free Documentation License,
Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover
Texts, and no Back-Cover Texts. A copy of the license follows.

--------------------------------------------------------------------------------
"""


def main() -> None:
    version = os.environ.get("ARCH_WIKI_DOCS_VERSION", "")
    file = package_file(version)
    pages = dict(pages_of(file))
    info = dict(l.split(" = ", 1) for l in pages.pop("").splitlines() if " = " in l)
    if info.get("license") != LICENSE:
        raise RuntimeError(f"the package's licence field is {info.get('license')!r}, not {LICENSE}: not copied")
    version = info["pkgver"]
    described = {here: describe(here, page) for here, page in sorted(pages.items())}
    by_file = {d["file"]: d for d in described.values()}
    by_title = {d["title"]: d for d in described.values() if d["title"]}

    # which pages
    why = {d["file"]: left_out(d) for d in described.values()}
    members = defaultdict(list)
    for d in described.values():
        for c in d["categories"]:
            members["Category:" + c].append(d["file"])
    categories = {d["file"] for d in described.values() if d["title"].startswith("Category:") and not why[d["file"]]}
    taken = {f for f, reason in why.items() if not reason and f not in categories}
    grew = True
    while grew:   # a category with a page of this library in it, or with such a category in it
        new = {f for f in categories - taken if any(m in taken for m in members[by_file[f]["title"]])}
        taken |= new
        grew = bool(new)
    for f in categories - taken:
        why[f] = "a category with no page of this library in it"
    chosen = sorted((by_file[f] for f in taken), key=lambda d: ("Disambiguation pages" in d["categories"], d["title"]))
    limit = int(os.environ.get("NIXLIB_LIMIT") or 0)
    if limit and limit < len(chosen):   # a trial: pages from all over the alphabet
        chosen = chosen[:: len(chosen) // limit][:limit]
        taken = {d["file"] for d in chosen}

    # redirects: other names of a page, and where a link to such a name leads
    seen = Counter()
    for here, page in pages.items():
        redirects_in(here, page, seen)
    redirects = {**old_redirects(), **table_of(seen, set(by_file))}
    redirects = {name: to for name, to in redirects.items() if to[0] in by_file and name not in by_title}
    names = defaultdict(list)
    for name, (to, section) in sorted(redirects.items()):
        other = re.match(r"(User|Talk|File|Template|MediaWiki|Special|[A-Za-z]+ talk):", name)   # a user's draft or a talk page that became this page
        if not section and name != by_file[to]["title"] and not other and not left_out({**by_file[to], "title": name, "categories": []}):
            names[to].append(name)

    # Markdown, in a few processes
    with concurrent.futures.ProcessPoolExecutor(max_workers=min(JOBS, os.cpu_count() or 1)) as pool:
        made = dict(zip((d["file"] for d in chosen), pool.map(wiki.convert, (wiki.content(pages[d["file"][3:]]) for d in chosen), chunksize=8)))
    statements = sorted({d["statement"] for d in chosen})
    said = {t: [plain(p) for p in re.findall(r"<p>(.*?)</p>", wiki.content(pages[t + ".html"]), re.S)] for t in ("ArchWiki:Copyrights", "ArchWiki:General_disclaimer")}
    del pages

    count = Counter()
    cut: dict[str, bool] = {}

    def anchors(d: dict) -> list[str | None]:
        """For each heading of a page the anchor it gets in its file, as GitHub makes them. None: the page is cut in parts and
        the heading has the same text as an earlier one, so it can't be told apart; a link to it goes to the page."""
        out, used = [], Counter([slug(wiki.escape(d["shown"]))])
        for head in made[d["file"]]["heads"]:
            a = slug(MARK.sub(r"\1", head)) if head else ""
            out.append(a if not used[a] else None if cut[d["file"]] else f"{a}-{used[a]}")
            used[a] += 1
        return out

    def section_of(d: dict, section: str, known: dict) -> str:
        if d["file"] not in known:
            ids = made[d["file"]]["ids"]
            loose = defaultdict(set)   # an anchor that is written a little differently upstream: only when one heading can be meant
            for i, at in ids.items():
                loose[re.sub(r"\W|_", "", i.lower())].add(at)
            known[d["file"]] = (ids, {k: min(v) for k, v in loose.items() if len(v) == 1}, anchors(d))
        ids, loose, found = known[d["file"]]
        wanted = urllib.parse.unquote(section).replace(" ", "_")
        at = ids.get(wanted, ids.get(section, loose.get(re.sub(r"\W|_", "", wanted.lower()))))
        if at is None:
            count["links to a section that the page doesn't have (upstream), now to the page"] += 1
            return ""
        if at >= 0 and found[at] is None:
            count["links to a section with the same heading as an earlier one of a cut page, now to the page"] += 1
        return (found[at] or "") if at >= 0 else ""

    def link_to(d: dict, section: str, known: dict) -> str:
        if d["file"] in taken:
            count["links to a page of this library"] += 1
            section = section_of(d, section, known) if section else ""
            return f"nixlib:{key_of(d['title'])}" + (f"#{section}" if section else "")
        count["links to a wiki page that was left out, now to the wiki"] += 1
        return wiki.url(address(d["title"], section))

    def body_of(d: dict, known: dict) -> str:
        links = made[d["file"]]["links"]

        def one(m: re.Match) -> str:
            href, name, redirect = links[int(m[2])]
            name = html.unescape(name).removesuffix(" (page does not exist)")
            file, section = target_of(d["file"][3:], href)
            if file == COLUMNS:   # every column heading of a table of laptops links to its explanation on the wiki
                count["links from the column headings of the tables of laptops, now plain text"] += 1
                return m[1]
            if file in by_file:
                to = link_to(by_file[file], section, known)
            elif redirect and name in redirects:
                count["links through a redirect that the package didn't work out, found in the older package"] += 1
                to = link_to(by_file[redirects[name][0]], section or redirects[name][1], known)
            else:
                title = name or (file[3:].removesuffix(".html").replace("_", " ") if file.startswith("en/") or "/" not in file else "")
                if not title or file.startswith(".."):
                    count["links to a page whose name isn't known, now plain text"] += 1
                    return m[1]
                count["links to a redirect whose page isn't known, now to the wiki" if redirect else "links to talk, user and other pages that the package doesn't have, now to the wiki"] += 1
                to = wiki.url(address(title, section))
            return f"[{m[1]}]({to})"

        return f"# {wiki.escape(d['shown'])}\n\n{MARK.sub(one, made[d['file']]['markdown'])}".strip("\n") + "\n"

    def is_cut(body: str) -> bool:   # as common.py decides it
        levels = Counter(h[1] for h in headings(body) if h[0] > 0)
        return len(body) > MAX_PAGE and any(n >= 2 for n in levels.values())

    cut = {d["file"]: len(made[d["file"]]["markdown"]) > MAX_PAGE for d in chosen}
    for _ in range(6):   # which pages are cut decides some anchors, and so the length of a few pages: until it holds
        count.clear()
        known: dict = {}
        bodies = {d["file"]: body_of(d, known) for d in chosen}
        now = {f: is_cut(b) for f, b in bodies.items()}
        if now == cut:
            break
        cut = now

    licence = download(LICENSE_TEXT, "gnu-fdl-1.3.txt").read_text(encoding="utf-8")
    if "GNU Free Documentation License" not in licence[:200] or "Version 1.3, 3 November 2008" not in licence[:200]:
        raise RuntimeError("the download from gnu.org is not the text of the licence")
    about = WORK / "arch-wiki-docs" / f"licence-{version}.txt"   # what the wiki says, then the licence exactly as the FSF publishes it
    about.parent.mkdir(parents=True, exist_ok=True)
    about.write_text(notice(version, statements, said["ArchWiki:Copyrights"][0], "\n        ".join(said["ArchWiki:General_disclaimer"])) + licence, encoding="utf-8")

    source = Source(
        id="arch-wiki", name="ArchWiki", homepage=SITE, license=LICENSE, kind="wiki", official=False,
        description="The English pages of the wiki of Arch Linux: hardware, laptops, drivers, kernel, boot, file systems, desktops, sound, networks, "
                    "applications and system administration on Linux. Not written for NixOS: its install commands and packaging advice don't apply there.",
        attribution="ArchWiki contributors; the authors of a page are in its history on wiki.archlinux.org (the page's url with ?action=history)",
        changes="Converted from the HTML of the arch-wiki-docs package to Markdown; navigation, tables of contents, edit links, category bars, footers, icons "
                "and notices for editors about the wiki's style left out; long pages cut into parts at their headings; links between pages made relative, "
                "links to wiki pages that are not in this copy point to wiki.archlinux.org; front matter added. Pages in other languages and pages only about "
                "Arch Linux as a project (administration, package manager, repositories, packaging guidelines, installer) are not included. The text itself is unchanged.",
        upstream=PACKAGE, revision=version,
        date=datetime.datetime.fromtimestamp(int(info["builddate"]), datetime.timezone.utc).strftime("%Y-%m-%d"),
    )
    with collect(source, license_files=[about], anchor=anchor, external=lambda key: address(urllib.parse.unquote(key))) as c:
        for d in sorted(chosen, key=lambda d: cut[d["file"]]):   # the pages that stay whole first: a subpage keeps its name when a part of its parent would get the same one
            if not made[d["file"]]["markdown"].strip():
                why[d["file"]] = "empty"
                continue
            c.page(path_of(d["title"]), title=d["shown"], body=bodies[d["file"]], url=address(d["title"]), keys=[key_of(d["title"])],
                   aliases=names.get(d["file"], []), categories=d["categories"], revision=d["revision"], updated=d["updated"])

    count["links to the page of a folder from inside it, put right after common.py"] = mend(source.id)
    reasons = Counter(reason for f, reason in why.items() if reason)
    print(f"arch-wiki-docs {version}: {len(described)} English files, {len(chosen)} pages taken, {sum(reasons.values())} left out"
          + (f" (trial of {limit})" if limit else ""))
    for reason, n in sorted(reasons.items()):
        print(f"  left out, {reason}: {n}")
    for what, n in sorted(count.items()):
        print(f"  {what}: {n}")
    print(f"  pages cut in parts: {sum(cut.values())}; redirects known: {len(redirects)}, of which other names of a page here: {sum(len(names.get(d['file'], [])) for d in chosen)}")
    if os.environ.get("ARCH_WIKI_REPORT"):
        Path(os.environ["ARCH_WIKI_REPORT"]).write_text(json.dumps({
            "version": version, "files": len(described), "taken": len(chosen), "left_out_by_reason": dict(sorted(reasons.items())), "links": dict(sorted(count.items())),
            "left_out": {reason: sorted(by_file[f]["title"] or f for f, r in why.items() if r == reason) for reason in sorted(reasons)},
        }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
