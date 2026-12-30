#!/usr/bin/env python3
"""The official NixOS wiki, wiki.nixos.org, from the dump of all its pages that the wiki offers itself.

In: the English pages about Nix and NixOS, each as it was last edited. Out: translations, talk, user, file, template
and category pages, pages about the wiki itself, pages that the wiki wants to delete, and pages that say of themselves
that part of their text comes from a source with another licence. A redirect is not a page here: it is another name
of the page it points to, and a link to it goes to that page.
"""
from __future__ import annotations

import dataclasses
import html
import os
import re
import subprocess
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
import _wikitext as wt  # noqa: E402
from common import Source, collect, download, git_source, headings, slug  # noqa: E402

WIKI = "https://wiki.nixos.org/"
DUMP = WIKI + "wikidump.xml.zst"                         # made every day; the README of the wiki's repository names it
INFRA = "https://github.com/NixOS/nixos-wiki-infra.git"  # the wiki's own repository: its LICENSE.md is the licence of the wiki's text
# What the wiki's page "Copyrights" says about the text on it. Without this sentence in the dump nothing is copied.
PROMISE = ("contributors agree to release their changes under the same license as the wiki's infrastructure repository license, "
           "in particular the MIT License")

INTERWIKI = {
    "wikipedia": "https://en.wikipedia.org/wiki/%s", "w": "https://en.wikipedia.org/wiki/%s", "mw": "https://www.mediawiki.org/wiki/%s",
    "emacswiki": "https://www.emacswiki.org/emacs/%s", "mozillawiki": "https://wiki.mozilla.org/%s",
    "rfc": "https://datatracker.ietf.org/doc/html/rfc%s",
}
# A page "Name/xx" is the translation of "Name" when xx is one of these and "Name" is set up for translating.
LANGUAGES = set("""aa ab ae af ak am an ar as av ay az ba be bg bh bi bm bn bo br bs ca ce ch co cr cs cu cv cy da de dv dz ee el en eo es
    et eu fa ff fi fj fo fr fy ga gd gl gn gu gv ha he hi ho hr ht hu hy hz ia id ie ig ii ik io is it iu ja jv ka kg ki kj kk kl km kn ko
    kr ks ku kv kw ky la lb lg li ln lo lt lu lv mg mh mi mk ml mn mr ms mt my na nb nd ne ng nl nn no nr nv ny oc oj om or os pa pi pl ps
    pt qu rm rn ro ru rw sa sc sd se sg si sk sl sm sn so sq sr ss st su sv sw ta te tg th ti tk tl tn to tr ts tt tw ty ug uk ur uz ve vi
    vo wa wo xh yi yo za zh zu""".split())
NOT_ENGLISH = {"Ollama/de"}  # written in German by hand, not through the wiki's translation system
ABOUT_THE_WIKI = ("NixOS Wiki", "Sandbox", "Manual of Style", "Mark articles with category tags")  # these and the pages below them
OTHER_LICENCE = {  # what the page says of itself
    "PGP": "long quotations from Wikipedia, whose text has the licence CC BY-SA",
    "Uninterruptible power supply": "says that it is mostly adapted from the book NUT ConfigExamples, and quotes Wikipedia",
    "WireGuard": "says that one of its sections is adapted from the Arch wiki, whose text has the GNU Free Documentation License",
}
FLAGS = {"delete": "the wiki wants to delete it", "copied": "the wiki says it may be copied from elsewhere without leave",
         "archive": "a copy of a work from elsewhere, with its own licence"}


@dataclasses.dataclass
class Rec:
    title: str
    ns: int
    redirect: str  # the page this one sends its reader to, or ""
    text: str
    time: str      # of the last edit
    revision: int
    model: str


def opened(path: Path):
    """The dump is packed with zstd. Python reads that from 3.14 on, the program zstd does it for an older one."""
    try:
        from compression import zstd
    except ImportError:
        return subprocess.Popen(["zstd", "-dc", str(path)], stdout=subprocess.PIPE).stdout
    return zstd.open(path, "rb")


def read_dump(path: Path) -> tuple[str, dict[int, str], list[Rec]]:
    """The name of the site, its namespaces, and every page as it was last edited."""
    site, names, pages, newest = "", {}, [], None
    with opened(path) as f:
        for _, el in ET.iterparse(f):
            tag = el.tag.rpartition("}")[2]
            if tag == "revision":
                one = {c.tag.rpartition("}")[2]: c for c in el}
                rev = (one["timestamp"].text, int(one["id"].text), (one["text"].text or "") if "text" in one else "",
                       one["model"].text if "model" in one else "wikitext")
                if newest is None or rev[:2] > newest[:2]:
                    newest = rev
                el.clear()
            elif tag == "page":
                one = {c.tag.rpartition("}")[2]: c for c in el}
                if newest:
                    pages.append(Rec(one["title"].text, int(one["ns"].text), one["redirect"].get("title", "") if "redirect" in one else "",
                                     newest[2], newest[0], newest[1], newest[3]))
                newest = None
                el.clear()
            elif tag == "upload":
                el.clear()
            elif tag == "namespace":
                names[int(el.get("key"))] = el.text or ""
            elif tag == "sitename":
                site = el.text or ""
    return site, names, pages


def licence(copyrights: Rec | None, text: Path) -> None:
    """The wiki's own words about its licence, read again at every run."""
    said = " ".join(copyrights.text.split()) if copyrights else ""
    if PROMISE not in said or "MIT License" not in text.read_text(encoding="utf-8"):
        raise SystemExit("nixos-wiki: the wiki no longer says that its text has the MIT licence of its repository. "
                         "Read its page Copyrights and the LICENSE.md of nixos-wiki-infra before anything is copied.")


def choose(records: list[Rec], by_title: dict[str, Rec]) -> tuple[dict[str, Rec], dict[str, list[str]], list[str]]:
    """The pages that go in, the ones that stay out and why, and the ones that look like a translation but aren't set up as one."""
    chosen, skipped, doubt = {}, {}, []
    for r in records:
        if r.ns != 0 or r.redirect:
            continue
        base, _, last = r.title.rpartition("/")
        language = bool(base in by_title and re.fullmatch(r"[a-z]{2}(-[a-z0-9]+)*", last) and last[:2] in LANGUAGES)
        if language and re.search(r"<translate>|<languages\s*/?>", by_title[base].text):
            why = "translation"
        elif r.title in NOT_ENGLISH:
            why = "not English"
        elif r.title.startswith("Module:") or r.model != "wikitext":
            why = "program code of the wiki"
        elif any(r.title == t or r.title.startswith(t + "/") for t in ABOUT_THE_WIKI):
            why = "about the wiki itself"
        elif r.title in OTHER_LICENCE:
            why = "part of its text has another licence"
        elif not r.text.strip():
            why = "empty"
        else:
            chosen[r.title] = r
            if language:
                doubt.append(r.title)
            continue
        skipped.setdefault(why, []).append(r.title)
    return chosen, skipped, doubt


# ---- the templates of the wiki that are layout. What has no function here is worked out from the template's own text.

def rest(a: dict, first: int = 1, known: tuple[str, ...] = (), words: bool = False) -> str:
    """The text of a template, from argument number first on. A = or a | in that text made MediaWiki cut it in pieces
    and take the start of a piece for a name: the pieces are put together again. words: the text is sentences, so one
    word before a = is a setting that the template doesn't know, not text."""
    parts = []
    for k, v in a.items():
        if k.isdigit():
            if int(k) >= first:
                parts.append(v)
        elif k != "\0" and k not in known and not (words and re.fullmatch(r"[A-Za-z][\w-]*", k)):
            parts.append(a["\0"][k])
    while parts and not parts[-1].strip():
        parts.pop()
    return "|".join(parts)


def box(page: wt.Page, lead: str, text: str = "") -> str:
    """A box with a note: a quote that starts with a few words in bold."""
    lead, text = lead.strip(), text.strip()
    if not lead:
        return page.put("quote", text) if text else ""
    apart = "\n" if text[:1] in ("*", "#", ":", ";") or text.startswith("{|") else " "
    return page.put("quote", (wt.B1 + lead + wt.B0 + apart + text).strip())


def note(lead: str, known: tuple[str, ...] = ()):
    return lambda page, a: box(page, a.get("leading", lead), rest(a, 1, ("leading", "icon", *known), words=True))


def aside(page: wt.Page, a: dict) -> str:
    lead = next((a[k] for k in ("leading", "title", "heading") if k in a), "Sidenote:")
    return box(page, lead, a["text"] if "text" in a else rest(a, 1, ("leading", "title", "heading"), words=True))


def security(page: wt.Page, a: dict) -> str:
    return box(page, a.get("heading", "Security information:"), rest(a, 1, ("heading", "type", "category", "message"), words=True) or a.get("message", ""))


def notice(page: wt.Page, a: dict) -> str:
    return box(page, "", rest(a, 1, words=True))


def banner(says: str, scope: str = "article or section", reason: tuple[str, ...] = ("reason",), flag: str = ""):
    """A box above a page or section about its state. Only what it says about the page stays, not how to help the wiki."""
    def handler(page: wt.Page, a: dict) -> str:
        if flag and page.depth == 1:
            page.flags.add(flag)
        lead = says.format(scope=a.get("scope") or scope, to=a.get("1", ""), date=" as of " + a["date"] if a.get("date") else "",
                           leading=a.get("leading") or "This article is a deletion candidate.")
        started = f"The work on this article started on {a['date']}." if "progress" in says and a.get("date") else ""
        return box(page, lead, " ".join(x for x in (next((a[k] for k in reason if a.get(k)), ""), started) if x))
    return handler


def disambiguation(page: wt.Page, a: dict) -> str:
    return box(page, "Disambiguation:", a.get("message") or f"Not to be confused with [[{a.get('1', '')}]]" + (f", {a['2']}" if a.get("2") else "") + ".")


def code(lang: str | None = None, known: tuple[str, ...] = ("lang", "line", "copy", "highlight")):
    """A block of code. lang None: the template says which language."""
    def handler(page: wt.Page, a: dict) -> str:
        text = a["code"] if "code" in a else rest(a, 1, ("code", *known))
        return page.put("pre", page.raw(text), a.get("lang", "") if lang is None else lang)
    return handler


def file(page: wt.Page, a: dict) -> str:
    """Code with the name of its file above it."""
    styling = ("name", "filename", "lang", "language", "contents", "icon", "iconColor", "line", "copy", "highlight")
    name = next((a[k] for k in ("name", "filename", "1") if k in a), "")
    lang = next((a[k] for k in ("lang", "language", "2") if k in a), "")
    return page.put("pre", page.raw(a["contents"] if "contents" in a else rest(a, 3, styling)), lang, page.raw(name).strip())


def inline(page: wt.Page, a: dict) -> str:
    return page.code(a["code"] if "code" in a else rest(a, 1, ("code",)))


def search(address: str):
    """The name of an option or package, as a link to where it is described."""
    def handler(page: wt.Page, a: dict) -> str:
        name = page.raw(a.get("1", "")).strip()
        return page.put("link", page.raw(a.get("2", "")).strip() or name, data=address + urllib.parse.quote(name, safe="/:@!$*,;~-._+"))
    return handler


def infobox(page: wt.Page, a: dict) -> str:
    """The box with the facts about a program, as a table."""
    rows = (("Developer(s)", "developer"), ("Initial release", "initialRelease"), ("Latest release", "latestRelease"), ("Status", "status"),
            ("Operating System", "os"), ("Platform(s)", "platform"), ("Language(s)", "programmingLanguage"), ("License", "license"),
            ("Website", "website"), ("GitHub", "github"), ("Repository", "repository"), ("Bug tracker", "bugTracker"),
            ("Documentation", "documentation"))
    if a.get("category", "yes") == "yes" and "Applications" not in page.categories:
        page.categories.append("Applications")
    lines = ["{|", f"! {a.get('name') or page.title} !! ''{a.get('type', '')} Application''"]
    for label, k in rows:
        if v := a.get(k, "").strip():
            lines += ["|-", f"! {label}", "| " + (f"[https://www.github.com/{v} {v}]" if k == "github" else v)]
    return page.put("div", "\n".join([*lines, "|}"]))


def nothing(page: wt.Page, a: dict) -> str:
    return ""


HANDLERS = {
    "Note": note("Note:"), "Info": note("Note:"), "Warning": note("Warning:"), "Tip": note("Tip:"), "Aside": aside,
    "Security Warning": security, "Notice": notice, "Disambiguation": disambiguation,
    "Expand": banner("This {scope} needs to be expanded."),
    "Outdated": banner("This {scope} is outdated{date}.", reason=("reason", "1")),
    "Cleanup": banner("This {scope} needs cleanup."),
    "Merge": banner("This {scope} is a candidate for merging with [[{to}]]."),
    "Low quality": banner("This {scope} is of low quality.", reason=("reason", "1")),
    "Wip": banner("This {scope} is a work in progress."),
    "Split": banner("This {scope} is a candidate for splitting off into a separate article.", scope="section"),
    "WOC": banner("This {scope} features a wall of configuration.", reason=()),
    "Broken": banner("This {scope} is broken.", scope="template", reason=()),
    "Delete": banner("{leading}", flag="delete"),
    "Copypaste": banner("This {scope} may have been copy-pasted from another location.", reason=(), flag="copied"),
    "Archive": banner("This {scope} is an archival copy of a work from elsewhere.", reason=(), flag="archive"),
    "File": file, "Code": code(), "Commands": code("shell", ()), "Bc": code("", ()), "Ic": inline,
    "Nixos:option": search("https://search.nixos.org/options?show="), "Nixos:package": search("https://search.nixos.org/packages?show="),
    "Home manager": search("https://nix-community.github.io/home-manager/options.xhtml#opt-"),
    "Nix:option": search("https://nixos.org/nix/manual/#conf-"),
    "Infobox application": infobox,
}


# ---- from markup to pages

def key(title: str) -> str:
    """The name of a page as other pages link to it."""
    return urllib.parse.quote(title.replace(" ", "_"), safe="/:@!$*,;~-._")


def bare(md: str) -> str:
    """The text of a heading without its Markdown."""
    return re.sub(r"\\(.)|[\x60*]|~~", lambda m: m[1] or "", re.sub(r"\[((?:[^\]\\]|\\.)*)\]\([^)\s]*\)", r"\1", md))


def fragment_key(text: str) -> str:
    return re.sub(r"[\s_]+", "_", urllib.parse.unquote(text).strip())


def anchors(body: str) -> dict[str, str]:
    """The anchor of each heading as the wiki makes it -> the anchor of that heading here."""
    theirs, ours, found = Counter(), Counter(), {}
    for _, _, text in headings(body):
        a, b = fragment_key(bare(text)), slug(text)
        theirs[a] += 1
        ours[b] += 1
        a, b = a if theirs[a] == 1 else f"{a}_{theirs[a]}", b if ours[b] == 1 else f"{b}-{ours[b] - 1}"
        found.setdefault(a, b)
        found.setdefault(a.lower(), b)
    return found


def tidy(md: str, title: str) -> str:
    """A page that starts with its own title as a heading: the title stands there already."""
    hs, lines = headings(md), md.split("\n")
    if not hs or any(l.strip() for l in lines[: hs[0][0]]) or bare(hs[0][2]).casefold() != title.casefold():
        return md
    md = "\n".join(lines[hs[0][0] + 1:]).lstrip("\n")
    hs, lines = headings(md), md.split("\n")
    up = min((level for _, level, _ in hs), default=2) - 2
    for i, level, text in hs if up > 0 else ():
        lines[i] = "#" * (level - up) + " " + text
    return "\n".join(lines)


def main() -> None:
    infra = git_source("nixos-wiki-infra", INFRA)
    sitename, names, records = read_dump(download(DUMP, "nixos-wiki/wikidump.xml.zst"))
    by_title = {r.title: r for r in records}
    licence(by_title.get(f"{names.get(4, '')}:Copyrights"), infra.path / "LICENSE.md")
    newest = max(records, key=lambda r: r.revision)

    redirects: dict[str, tuple[str, str]] = {}
    for r in records:
        if r.redirect:
            m = re.match(r"\s*#\w+\s*:?\s*\[\[[^\]|#]*#([^\]|]*)", r.text)
            redirects[r.title] = (r.redirect, m[1].strip() if m else "")

    def follow(title: str, fragment: str = "") -> tuple[str, str]:
        seen: set[str] = set()
        while title in redirects and title not in seen:
            seen.add(title)
            title, to = redirects[title]
            fragment = fragment or to
        return title, fragment

    chosen, skipped, doubt = choose(records, by_title)
    if limit := int(os.environ.get("NIXLIB_LIMIT") or 0):
        chosen = {t: chosen[t] for t in sorted(chosen)[:limit]}

    namespaces = {"special": "Special", "media": "Media", "image": "File", "project": names.get(4, "")}
    for number, name in names.items():
        if name:
            namespaces[name.lower()] = namespaces[str(number)] = name
    handlers, templates = dict(HANDLERS), {}
    for r in records:
        if r.ns == 10:
            name, end = r.title.partition(":")[2], follow(r.title)[0]
            templates[name] = by_title[end].text if end in by_title else ""
            if end.partition(":")[2] in HANDLERS:
                handlers[name] = HANDLERS[end.partition(":")[2]]
            elif name == "Breadcrumb" or name.endswith("/breadcrumb") or name.startswith("Navbox"):  # the way back to a page above
                handlers[name] = nothing

    def special(page: wt.Page, name: str, a: dict) -> str:
        """{{Special:PrefixIndex/Name/}}: the list of the pages below a page."""
        if not name.lower().startswith("prefixindex/"):
            return ""
        prefix = name.partition("/")[2]
        below = [t for t in sorted(chosen) if t.startswith(prefix) and t != page.title]
        return "\n" + "\n".join(f"* [[{t}|{t[len(prefix):] if a.get('stripprefix') else t}]]" for t in below) + "\n"

    site = wt.Site(base=WIKI + "wiki/", namespaces=namespaces, interwiki=INTERWIKI, templates=templates,
                   pages={r.title: by_title[follow(r.title)[0]].text for r in records if follow(r.title)[0] in by_title},
                   handlers=handlers, exists=by_title.__contains__, special=special,
                   variables={"SERVERNAME": urllib.parse.urlsplit(WIKI).netloc, "SERVER": WIKI.rstrip("/"), "SITENAME": sitename,
                              "PAGELANGUAGE": "en", "CONTENTLANGUAGE": "en"})

    done: dict[str, tuple[wt.Page, str, str]] = {}  # title -> the page, the title it shows, its text
    unknown: Counter[str] = Counter()
    for title in sorted(chosen):
        page = wt.Page(site, title)
        md = page.markdown(chosen[title].text)
        unknown.update(page.unknown)
        if page.flags:
            skipped.setdefault(FLAGS[sorted(page.flags)[0]], []).append(title)
            continue
        shown = " ".join(html.unescape(re.sub(r"<[^<>]*>|'{2,}", "", wt.PRIVATE.sub("", page.display))).split()) or title
        md = tidy(md, shown)
        if not re.sub(r"(?m)^#.*$", "", md).strip():  # nothing, or nothing but headings
            skipped.setdefault("empty", []).append(title)
            continue
        done[title] = (page, shown, f"# {wt.esc(shown)}\n\n{md}")
    mark = re.compile(wt.LA + "(.*?)" + wt.LB + r"(\d+)" + wt.LC, re.S)
    found = {t: anchors(mark.sub(r"\1", body)) for t, (_, _, body) in done.items()}
    aliases: dict[str, list[str]] = {}
    for name in sorted(redirects):
        if by_title[name].ns == 0 and follow(name)[0] in done:
            aliases.setdefault(follow(name)[0], []).append(name)

    links: Counter[str] = Counter()

    def linked(title: str, page: wt.Page, body: str) -> str:
        def one(m: re.Match) -> str:
            ns, name, fragment = page.links[int(m[2])]
            if not m[1].strip():
                return ""
            target, fragment = follow((f"{ns}:{name}" if ns else name) or title, fragment)
            if target not in done and target.endswith("/en") and follow(target[:-3])[0] in done:  # the English page, by its name as a translation
                target = follow(target[:-3])[0]
            if target in done:
                k = fragment_key(fragment)
                to = (found[target].get(k) or found[target].get(k.lower()) or "") if fragment else ""
                if target == title and not to:
                    return m[1]
                links["to a page of the library"] += 1
                return f"[{m[1]}](nixlib:{key(target)}{'#' + to if to else ''})"
            if target in by_title or target.partition(":")[0] in ("Special", "Category", "Media"):
                links["to a page that is only on the wiki"] += 1
                return f"[{m[1]}]({wt.link_url(site.url(target, fragment))})"
            links["to a page that doesn't exist: now plain text"] += 1
            return m[1]
        return mark.sub(one, body)

    source = Source(
        id="nixos-wiki", name="NixOS Wiki", homepage=WIKI, license="MIT", kind="wiki", official=True,
        description="The official NixOS wiki: guides by the community for Nix, Nixpkgs and NixOS, about installing, hardware, desktops, "
                    "programs, programming languages, servers and what to do when something fails.",
        attribution="NixOS Wiki contributors; copyright NixOS Foundation and contributors. The record of who wrote a page is its history "
                    "on the wiki: the page's url with ?action=history behind it.",
        changes="Converted from MediaWiki markup to Markdown and front matter added. Templates are worked out and links adjusted. "
                "Left out: navigation, translation marks, headings with nothing under them, and pictures (a picture leaves a "
                "link to its file on the wiki; an icon or a logo leaves nothing). Numbered steps that the wiki starts again at 1 "
                "after a code block are numbered on. The words themselves are unchanged.",
        upstream=DUMP, revision=f"oldid-{newest.revision}", date=newest.time[:10])
    with collect(source, license_files=[infra.path / "LICENSE.md"], anchor=wt.anchor, external=lambda k: site.base + k) as c:
        for title in sorted(done):
            page, shown, body = done[title]
            body = linked(title, page, body)
            if wt.PRIVATE.search(body):
                raise RuntimeError(f"{title}: a mark of the converter is left in the text")
            r = chosen[title]
            c.page(title, title=shown, body=body, url=site.url(title), keys=[key(title), *map(key, aliases.get(title, []))],
                   updated=r.time[:10], revision=r.revision, categories=page.categories, aliases=aliases.get(title, []))

    for why in sorted(skipped):
        print(f"  left out, {why}: {len(skipped[why])}" + (" (" + "; ".join(sorted(skipped[why])) + ")" if len(skipped[why]) <= 20 else ""))
    for what in sorted(links):
        print(f"  links {what}: {links[what]}")
    if doubt:
        print("  kept, but the name looks like a translation: " + "; ".join(sorted(doubt)))
    if unknown:
        print("  templates that don't exist, left as their text: " + "; ".join(f"{n} ({k})" for n, k in sorted(unknown.items())))


if __name__ == "__main__":
    main()
