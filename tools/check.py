#!/usr/bin/env python3
"""Checks what the collectors made, before it's committed.

    python3 -I tools/check.py              everything
    python3 -I tools/check.py nixos-wiki   one source, or several

Errors (exit code 1): a page without its front matter, a link to a page that isn't there, a source without its
licence text or catalog entry, two paths that only differ in capitals, a word from a private list, and, when
everything is checked, a generated catalog file that doesn't match docs/ (tools/catalog.py writes them again).
Warnings: anchors that don't exist, HTML or wiki markup left over, pages that are very long or nearly empty.

Private lists: .private/never.txt (may appear nowhere) and .private/ours.txt (may not appear outside docs/),
one regular expression per line. .private/accepted.txt has one piece of text per line: a hit on a line with that
text in it is somebody else's and fine. The folder is in .gitignore; without it this check is skipped.
catalog/pages.jsonl and catalog/pages/ repeat titles and headings of pages in docs/, and sitemap.xml repeats their paths,
so they are checked as docs/ is: with never.txt only.
"""
import json
import posixpath
import re
import sys
import urllib.parse
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CATALOG, DOCS, FENCE, LICENSES, MAX_PAGE, OUT, headings, read_page, slug  # noqa: E402

LINK = re.compile(r"\]\(\s*<?((?:[^()\s<>]|\([^()\s]*\))+)>?(?:\s+\"[^\"]*\")?\s*\)")
NEEDED = ("title", "source", "url", "license")
SHOWN = 8


def prose(body: str) -> str:
    """The text without code blocks and inline code, where links and tags aren't real."""
    out, fence = [], None
    for line in body.split("\n"):
        m = FENCE.match(line)
        if m and fence is None:
            fence = m[1]
        elif m and m[1][0] == fence[0] and len(m[1]) >= len(fence) and not line.strip().strip(fence[0]):
            fence = None
        elif fence is None:
            out.append(re.sub(r"(`+)[^`\n]*?\1", "", line))
    return "\n".join(out)


def patterns(name: str) -> list[re.Pattern]:
    f = OUT / ".private" / name
    return [re.compile(l.strip()) for l in f.read_text().splitlines() if l.strip() and not l.startswith("#")] if f.exists() else []


def private(text: str, lists: list[re.Pattern], accepted: list[str]) -> list[str]:
    """The private words in a text, at most three, without the ones on a line that was accepted."""
    found = []
    for p in lists:
        for m in p.finditer(text):
            end = text.find("\n", m.end())
            line = text[text.rfind("\n", 0, m.start()) + 1 : len(text) if end < 0 else end]
            if not any(a in line for a in accepted):
                found.append(f"{m[0]!r} in: {line.strip()[:160]}")
                break
    return found[:3]


def png_extras(f: Path) -> list[str]:
    """The parts of a PNG that are not the picture: text, EXIF, time, records of where it came from. A picture in the
    repository has none of them."""
    data, at, out = f.read_bytes(), 8, []
    while at + 8 <= len(data):
        size, kind = int.from_bytes(data[at:at + 4], "big"), data[at + 4:at + 8].decode("latin1")
        if kind not in ("IHDR", "PLTE", "IDAT", "IEND", "tRNS", "sRGB", "gAMA", "cHRM", "pHYs", "sBIT", "bKGD") and kind not in out:
            out.append(kind)
        at += 12 + size
    return out


def main(wanted: list[str]) -> int:
    errors, warnings = defaultdict(list), defaultdict(list)
    never, ours = patterns("never.txt"), patterns("ours.txt")
    f = OUT / ".private/accepted.txt"
    accepted = [l.strip() for l in f.read_text().splitlines() if l.strip() and not l.startswith("#")] if f.exists() else []
    sources = sorted(d.name for d in DOCS.iterdir() if d.is_dir()) if DOCS.exists() else []
    for s in wanted:
        if s not in sources:
            errors["no such source"].append(s)
    anchors: dict[str, set[str]] = {}

    def anchors_of(path: Path) -> set[str]:
        key = str(path)
        if key not in anchors:
            count, found = Counter(), set()
            for _, _, text in headings(read_page(path)[1]):
                a = slug(text)
                found.add(a if not count[a] else f"{a}-{count[a]}")
                count[a] += 1
            anchors[key] = found
        return anchors[key]

    total = 0
    for s in sources:
        if wanted and s not in wanted:
            continue
        if s.endswith(".new"):
            errors["a collector stopped halfway"].append(f"docs/{s}")
            continue
        entry = CATALOG / "sources" / f"{s}.json"
        if not entry.exists():
            errors["no catalog entry"].append(s)
        elif missing := [k for k in ("name", "homepage", "license", "kind", "description", "attribution", "upstream", "revision", "date") if not json.loads(entry.read_text()).get(k)]:
            errors["catalog entry incomplete"].append(f"{s}: {', '.join(missing)}")
        if not (LICENSES / f"{s}.txt").exists() or (LICENSES / f"{s}.txt").stat().st_size < 200:
            errors["no licence text"].append(s)
        seen: dict[str, str] = {}
        for f in sorted((DOCS / s).rglob("*")):
            rel = f.relative_to(OUT).as_posix()
            if f.is_dir():
                continue
            if f.suffix != ".md":
                errors["not a Markdown page"].append(rel)
                continue
            total += 1
            if rel.lower() in seen:
                errors["paths differ only in capitals"].append(f"{rel} and {seen[rel.lower()]}")
            seen[rel.lower()] = rel
            if re.search(r'[<>:"|?*\\\x00-\x1f]', rel) or any(p.endswith((".", " ")) for p in rel[:-3].split("/")):
                errors["path doesn't work on every system"].append(rel)
            try:
                fields, body = read_page(f)
            except (ValueError, UnicodeDecodeError) as e:
                errors["front matter unreadable"].append(f"{rel}: {e}")
                continue
            if [k for k in NEEDED if not fields.get(k)] or fields.get("source") != s or not str(fields.get("url", "")).startswith("http"):
                errors["front matter incomplete"].append(rel)
            if not re.match(r"#\s+\S", body):
                errors["doesn't start with its title"].append(rel)
            if len(body) > MAX_PAGE * 1.3:
                warnings["very long"].append(f"{rel} ({len(body):,} characters)")
            if len(body.strip()) < 80 and "part_of" not in fields:
                warnings["nearly empty"].append(rel)
            text = prose(body)
            if re.search(r"</?(div|span|table|tr|td|font|center|script|style|iframe)\b", text):
                warnings["HTML left over"].append(rel)
            if re.search(r"\{\{[^{}\n]{1,80}\}\}|\[\[[^\[\]\n]{1,80}\]\]|^\{\||__NOTOC__|<ref\b", text, re.M):
                warnings["wiki markup left over"].append(rel)
            for m in LINK.finditer(text):
                link = m[1]
                if link.startswith("nixlib:"):
                    errors["link not worked out"].append(f"{rel}: {link}")
                if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", link):
                    continue
                path, _, frag = link.partition("#")
                target = f if not path else (f.parent / urllib.parse.unquote(path))
                target = Path(posixpath.normpath(target.as_posix()))
                if DOCS not in target.parents or not target.is_file():
                    errors["link to a page that isn't there"].append(f"{rel}: {link}")
                elif frag and target.suffix == ".md" and urllib.parse.unquote(frag).lower() not in anchors_of(target):
                    warnings["anchor doesn't exist"].append(f"{rel}: {link}")
            for hit in private(f.read_text(encoding="utf-8"), never, accepted):
                errors["private word"].append(f"{rel}: {hit}")
    if not wanted:
        for f in sorted(OUT.rglob("*")):
            parts = f.relative_to(OUT).parts
            if not f.is_file() or parts[0] in (".git", ".work", ".private", "docs") or "__pycache__" in parts or f.suffix in (".sqlite", ".pyc"):
                continue
            if f.suffix == ".png":
                if extra := png_extras(f):
                    errors["picture with hidden data"].append(f"{f.relative_to(OUT).as_posix()}: {', '.join(extra)}")
                continue
            try:
                t = f.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                errors["not text"].append(f.relative_to(OUT).as_posix())
                continue
            upstream = parts[:2] in (("catalog", "pages.jsonl"), ("catalog", "pages")) or parts == ("sitemap.xml",)  # titles, headings and paths of pages in docs/
            for hit in private(t, never if upstream else never + ours, accepted):
                errors["private word"].append(f"{f.relative_to(OUT).as_posix()}: {hit}")
        for f in sorted((CATALOG / "sources").glob("*.json")) if (CATALOG / "sources").exists() else []:
            if f.stem not in sources:
                errors["catalog entry without pages"].append(f.stem)
        import catalog  # tools/catalog.py: the files it generates have to match what is in docs/ now
        for what in catalog.stale():
            errors["catalog not up to date (run: python3 -I tools/catalog.py)"].append(what)
    for kind, found in (("WARNING", warnings), ("ERROR", errors)):
        for what, where in sorted(found.items()):
            print(f"{kind} {what}: {len(where)}")
            for w in where[:SHOWN]:
                print(f"    {w}")
            if len(where) > SHOWN:
                print(f"    ... and {len(where) - SHOWN} more")
    print(f"{total} pages checked, {sum(map(len, errors.values()))} errors, {sum(map(len, warnings.values()))} warnings" + ("" if never else " (no private lists: that check was skipped)"))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
