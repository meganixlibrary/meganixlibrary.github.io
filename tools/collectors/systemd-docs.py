#!/usr/bin/env python3
"""systemd: the documents of systemd.io, from docs/ of the version that the pinned Nixpkgs ships."""
import html
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Source, collect, headings  # noqa: E402
from _pandoc_ast import anchors, el, links_in_long_page, markdown, read, single_title, text_of, title_of, tree, walk  # noqa: E402
from _part_anchors import Anchors  # noqa: E402
from _systemd import ATTRIBUTION, checkout  # noqa: E402

SITE = "https://systemd.io"


def front_matter(text: str) -> tuple[dict[str, str], str]:
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    return dict(re.findall(r"^([\w-]+):\s*(.*?)\s*$", m[1], re.M)), text[m.end():]


def liquid(text: str) -> str:
    """The little of Jekyll's template language that the documents use: text between raw and endraw is meant as it
    stands, and {{ '...' }} gives the quoted text."""
    out, rest = [], text
    while "{% raw %}" in rest:
        before, _, rest = rest.partition("{% raw %}")
        inside, _, rest = rest.partition("{% endraw %}")
        out += [re.sub(r"\{\{\s*'([^']*)'\s*\}\}", r"\1", before), inside]
    return "".join(out) + re.sub(r"\{\{\s*'([^']*)'\s*\}\}", r"\1", rest)


def site_markdown(text: str) -> str:
    """HTML that the documents use inside Markdown, as Markdown."""
    def pre(m: re.Match) -> str:
        return "\n```\n" + html.unescape(re.sub(r"<[^>]+>", "", m[1])).strip("\n") + "\n```\n"
    text = re.sub(r"<pre[^>]*>\n?(.*?)</pre>", pre, text, flags=re.S)
    text = re.sub(r"<br\s*/?>[ \t]*\n(?=[ \t]*\S)", "\\\\\n", text)   # a line break, where another line follows
    lines = re.sub(r"<br\s*/?>", "", text).split("\n")
    for i in range(1, len(lines)):   # the site's Markdown accepts a table whose first row has fewer cells than the others
        cells = lambda l: len(re.findall(r"(?<!\\)\|", l.strip().strip("|"))) + 1
        if re.fullmatch(r"\|[-:| ]+\|?\s*", lines[i]) and lines[i - 1].startswith("|") and cells(lines[i - 1]) < cells(lines[i]):
            lines[i - 1] = lines[i - 1].rstrip().rstrip("|") + "|" + " |" * (cells(lines[i]) - cells(lines[i - 1]))
    return "\n".join(lines)


def kramdown_ids(titles: list[str]) -> list[str]:
    """The anchors that the site gives to headings."""
    seen: Counter[str] = Counter()
    out = []
    for t in titles:
        base = re.sub(r"[^a-zA-Z0-9 -]", "", re.sub(r"^[^a-zA-Z]+", "", t)).replace(" ", "-").lower() or "section"
        out.append(base if not seen[base] else f"{base}-{seen[base]}")
        seen[base] += 1
    return out


def alike(a: str, b: str) -> bool:
    """Two titles that say the same: the words of one are all in the other."""
    words = lambda text: {w for w in re.findall(r"\w+", text.lower()) if w != "the"}
    return words(a) <= words(b) or words(b) <= words(a)


def index(text: str, pages: dict[str, dict[str, str]], extra: list[dict[str, str]]) -> str:
    """The front page lists every document by category with a loop in Jekyll's template language: the same list, worked out."""
    groups: dict[str, list[tuple[str, str]]] = {}
    for name, fields in pages.items():
        if fields.get("category") and fields.get("title"):
            groups.setdefault(fields["category"], []).append((fields["title"], f"/{name}"))
    for e in extra:
        groups.setdefault(e["category"], []).append((e["title"], e["url"]))
    lists = "\n\n".join(f"## {name}\n\n" + "\n".join(f"* [{t}]({u})" for t, u in sorted(items)) for name, items in sorted(groups.items()))
    return re.sub(r"\{% assign by_category.*\{% endfor %\}", lambda m: lists, text, flags=re.S)


def main() -> None:
    src, version = checkout()
    folder = src.path / "docs"
    pages, moved, bodies = {}, {}, {}
    for f in sorted(folder.glob("*.md")):
        if folder.resolve() not in f.resolve().parents:   # a link in the checkout may point anywhere: only files inside it are read
            continue
        fields, body = front_matter(f.read_text(encoding="utf-8"))
        only_link = re.fullmatch(r"\s*\[[^\]]*\]\(([^)\s]+)\)\s*", body)
        if fields.get("layout") == "forward":
            moved[f.stem] = fields["target"]      # a page that only sends the reader on
        elif only_link:
            moved[f.stem] = only_link[1]
        else:
            pages[f.stem], bodies[f.stem] = fields, body
    extra = json.loads((folder / "_data/extra_pages.json").read_text(encoding="utf-8"))
    bodies["index"] = index(bodies["index"], pages, extra)
    docs = {name: tree(read(site_markdown(liquid(body)), "gfm"), image=lambda u: u if re.match(r"\w+:", u) else f"{SITE}/{u.lstrip('./')}")
            for name, body in bodies.items()}
    ids = {}
    for name, doc in docs.items():
        heads = [text_of(b["c"][2]) for b in doc["blocks"] if b["t"] == "Header"]
        ours = anchors(doc)
        ids[name] = dict(zip(kramdown_ids(heads), [ours[k] for k in list(ours)[: len(heads)]] if len(ours) >= len(heads) else []))

    def target(url: str, here: str) -> str:
        if re.match(r"[a-zA-Z][\w+.-]*:", url) or not url:
            return url
        path, _, frag = url.partition("#")
        name = path.strip("/").removesuffix(".md").removesuffix(".html")
        for _ in range(3):   # a page that moved, also twice
            if name in moved:
                new, _, new_frag = moved[name].partition("#")
                if re.match(r"\w+:", new):
                    return moved[name]
                name, frag = new.strip("/"), frag or new_frag
        if not path:
            return "#" + ids[here].get(frag, frag)
        if name in docs:
            frag = ids[name].get(frag, frag)
            return f"nixlib:{name}" + (f"#{frag}" if frag else "")
        return f"{SITE}/{path.lstrip('/')}" + (f"#{frag}" if frag else "")

    source = Source(
        id="systemd-docs", name="systemd.io", homepage=SITE, license="LGPL-2.1-or-later", kind="linux", official=True,
        description=f"The documents of systemd.io for systemd {version}: interfaces and specifications, concepts, guides for users, administrators and developers.",
        attribution=ATTRIBUTION,
        changes="Front matter replaced, links between the documents adjusted, HTML and the template code of the site worked out, pictures replaced by links. "
                "Every page starts with its title as its only top heading: where a document has several top headings, the further ones are one level lower, "
                "or all of them are, under the title that the site lists the document with. "
                "The text itself is unchanged.")
    limit = int(os.environ.get("NIXLIB_LIMIT") or 0)
    part_anchors = Anchors(lambda heading: kramdown_ids([heading])[0])
    with collect(source, checkout=src, license_files=["LICENSES/README.md", "LICENSE.LGPL2.1", "LICENSES/MIT-0.txt"], anchor=part_anchors) as c:
        for name in sorted(docs)[: limit or None]:
            doc, fields = docs[name], pages[name]
            doc["blocks"] = walk(doc["blocks"], lambda e, name=name: el("Link", [e["c"][0], e["c"][1], [target(e["c"][2][0], name), e["c"][2][1]]]) if e["t"] == "Link" else None)
            heads = [(b["c"][0], " ".join(text_of(b["c"][2]).split())) for b in doc["blocks"] if b["t"] == "Header"]
            tops = [text for level, text in heads if level == 1]
            listed = fields.get("title", "")   # the title that the site lists the document under
            # The document's own first heading is its title. When it has several top headings and the first one says something
            # else than the site does, they are its chapters, and the site's title stands above them.
            own = bool(heads) and heads[0][0] == 1 and doc["blocks"][0]["t"] == "Header" and (len(tops) == 1 or not listed or alike(tops[0], listed))
            title = tops[0] if own else listed or title_of(doc) or name
            body = single_title(title, links_in_long_page(doc, name, single_title(title, markdown(doc), own)), own)
            given = kramdown_ids([text for _, text in heads])[1 if own else 0 :]
            if len(given) == len(headings(body)) - 1:
                part_anchors.page(body, anchors=given)
            else:
                part_anchors.page(body)
            spdx = fields.get("SPDX-License-Identifier", "")
            assert spdx == "LGPL-2.1-or-later", f"{name}: {spdx or 'no licence line'}"
            c.page(name, title=title, body=body, url=f"{SITE}/{name}/" if name != "index" else f"{SITE}/",
                   license="LGPL-2.1-or-later AND MIT-0" if "SPDX-License-Identifier: MIT-0" in body else "", category=fields.get("category", ""),
                   aliases=[listed] if listed and listed != title else [])


if __name__ == "__main__":
    main()
