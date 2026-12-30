# How this library is made

Every page in `docs/` is made by a script from an upstream source. Nobody edits a page by hand: a correction goes upstream, or into
the collector that made the page. Running a collector again on the same upstream revision gives the same files, byte for byte.
The catalog, the lists of pages and the licence overview are made by a script too, from what is in `docs/`.

## Layout

Made by a collector, one set per source:

| Path | What |
|---|---|
| `docs/<source>/` | the pages, one folder per source, Markdown only |
| `catalog/sources/<source>.json` | what a source is: licence, upstream, revision, date, number of pages |
| `LICENSES/<source>.txt` | the licence text of that source, as upstream gives it |

Made by `tools/catalog.py` from the above:

| Path | What |
|---|---|
| `catalog/pages.jsonl` | one line of JSON per page: path, title, source, kind, license, url, headings |
| `catalog/pages/<source>.md` | the pages of a source as links, in reading order |
| `catalog/SOURCES.md`, `catalog/sources.json` | every source, for a person and for a program |
| `catalog/ELSEWHERE.md` | the pointers of `catalog/elsewhere.json`, grouped |
| `LICENSES/README.md` | the licence of each source, who to credit, what was changed |
| `llms.txt` | the files a language model should read first |
| `index.html`, `.nojekyll` | the front page of the website, and the file that makes GitHub Pages serve everything as it is |
| `robots.txt`, `sitemap.xml` | for a search engine: everything may be read, and the address of every file worth reading |
| in `README.md` and `AGENTS.md` | what is between `<!-- catalog:NAME -->` and `<!-- /catalog:NAME -->`: the numbers, the version, the table of sources |

Written by hand:

| Path | What |
|---|---|
| `tools/common.py` | fetching and writing, shared by all collectors |
| `tools/collectors/<source>.py` | one collector per source; `_name.py` is a helper that several share |
| `tools/catalog.py` | makes the catalog files |
| `tools/build.py` | runs collectors, then the catalog, then the checks, and says what changed |
| `tools/check.py` | the checks before a commit |
| `tools/nixlib.py` | the search tool |
| `tools/pins.json` | the NixOS release this library describes, and the Nixpkgs commit |
| `catalog/elsewhere.json` | places that are linked and not copied, one line each |
| `README.md`, `AGENTS.md`, `CONTRIBUTING.md` | for a person, for a language model, for whoever changes the library |

## A page

```markdown
---
title: "Flakes"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Flakes"
license: "MIT"
---

# Flakes

The text, as upstream wrote it.
```

- The front matter has one field per line and every value is JSON, so it reads without a YAML parser. `title`, `source`, `url` and
  `license` are always there. `url` is where a person reads this exact page upstream, with the anchor when the page is a part.
  `part_of` is there when a long page was cut. A collector may add a few short fields of its own. In use now: `updated`,
  `revision`, `categories` and `aliases` on wiki pages, `summary` on manual pages, `nav`, `category`, `options`, `packages`.
  `aliases`, `updated` and `summary` also go into `catalog/pages.jsonl`.
- The first line of the text is the title as a level 1 heading.
- A page is what a reader would call one page upstream: a wiki page, a chapter or section of a manual, a manual page, a group of settings.
- A page has at most 60,000 characters, about 15,000 tokens. `common.py` cuts a longer one at its headings: the page keeps its
  start and a list of its parts, and each part gets a file in a folder with the page's name.
- The path can be guessed from the title or from the upstream path. It works on Linux, macOS and Windows; `common.py` sees to that.
  `AGENTS.md` has the rule for each source: keep it true when a collector changes its paths.
- A page that lists names to look up writes each name in one fixed form, so that one `grep` finds it: an option, a function or a
  setting is a heading with the name in backticks, a package is a table row that starts with the name in backticks.

## A collector

```python
#!/usr/bin/env python3
"""nix.dev: the official tutorials and guides."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import Source, collect, git_source  # noqa: E402


def main() -> None:
    src = git_source("nix.dev", "https://github.com/NixOS/nix.dev.git")
    source = Source(id="nix-dev", name="nix.dev", homepage="https://nix.dev", license="CC-BY-SA-4.0", kind="nix", official=True,
                    description="Official tutorials, guides and concepts for Nix.", attribution="nix.dev contributors")
    with collect(source, checkout=src, license_files=["LICENSE.md"]) as c:
        for f in sorted((src.path / "source").rglob("*.md")):
            name = f.relative_to(src.path / "source").with_suffix("").as_posix()
            c.page(name, title=..., body=..., url=f"https://nix.dev/{name}")


if __name__ == "__main__":
    main()
```

Run it with `python3 -I -B tools/collectors/nix-dev.py`. Downloads and checkouts go to `.work/`, or to the folder in `NIXLIB_WORK`.
`NIXLIB_OUT=/some/folder` writes the result there instead of into the repository, for a trial. A collector with many pages reads
`NIXLIB_LIMIT` and stops after that many, also for a trial.

Rules for a collector:

1. **Only official downloads.** A shallow git clone, an official dump or package, a release file, or a Nix build of a pinned
   upstream attribute. Never a crawl of a website page by page, and nothing from the computer it runs on: no installed manual
   pages, no local configuration.
2. **Nothing from upstream gets run.** Their files are data. Python runs with `-I`.
3. **A licence that allows passing it on, confirmed from upstream's own licence file, not from memory.** `collect()` refuses without that file.
   The identifier is SPDX. A source with no licence, or one that doesn't allow copies, gets no collector: it gets a line in
   `catalog/elsewhere.json`, a pointer (see "A pointer" below).
4. **The text stays as it is.** Converting the format is all a collector does to it. What was changed is in `changes` of the
   catalog entry, because several licences ask for that.
5. **Links inside the source keep working.** Write them as `(nixlib:KEY)` or `(nixlib:KEY#anchor)`, with the keys given to
   `page()`; they become relative links at the end, also into the parts of a page that was cut. A link to anything else is the
   full upstream URL. The one exception: a link from a manual to an option leads to that option's heading in this library,
   as a relative link into the options source.
6. **The same result every time.** Sorted loops, no dates of today, no temporary paths in the output.

## Converting

- GitHub-flavoured Markdown without HTML. Code in fenced blocks, with the language when upstream says it. Tables as pipe tables.
  The one piece of HTML that stays is `<br>` for a line break inside a table cell, which a pipe table can't have otherwise.
- Notes and warnings as a quote: `> **Warning:** ...`.
- No navigation: sidebars, breadcrumbs, "edit this page", footers, tables of contents that only repeat the headings.
- No pictures. The text of a picture's description stays when it says something; a diagram that matters gets a link to its full URL.
- Templates and macros of a wiki or site generator are worked out or taken away, never left as `{{...}}`.
- Translations are left out: English only.

## A pointer

A place worth knowing that is not copied gets one line in `catalog/elsewhere.json`:

```json
{"group": "licence", "name": "Example wiki", "url": "https://example.org/wiki", "what": "One sentence on what it is good for.", "why_not_copied": "One sentence on why."}
```

The groups are in `GROUPS` at the top of `tools/catalog.py`. `python3 -I tools/catalog.py` puts the list in order, leaves out
an address that is there twice or that is a page of the library by now, and writes `catalog/ELSEWHERE.md`.
`python3 -I tools/catalog.py --merge FILE.json` adds the pointers of a file in the same form; one without a group gets a group by its words.

## The catalog

`python3 -I tools/catalog.py` reads `docs/`, `catalog/sources/`, `catalog/elsewhere.json` and `tools/pins.json` and writes
every generated file again. It uses no network and no clock, so the same input gives the same files.

- The order in `catalog/pages/<source>.md`: a start page (`index`, `_index`, `README`) first, then the pages that the page
  above them lists, in its order, then the rest by path. A wiki is in the order of the alphabet. `ORDER` in `tools/catalog.py`
  gives the order of the top level for a manual that has no start page.
- `README.md`, `AGENTS.md` and this file are written by hand. `tools/catalog.py` fills the marked parts of the first two, and
  reports a path in them that no longer exists.

## Adding a source

1. Read upstream's licence file. No licence, or one that doesn't allow copies: a pointer, and stop here.
2. Write `tools/collectors/<source>.py`. Try it with `NIXLIB_OUT` set to a folder outside the repository, and `NIXLIB_LIMIT` if it is large.
3. `python3 -I tools/check.py <source>` on the trial, then read pages, then run it twice and compare.
4. `python3 -I tools/build.py <source>`: the collector for real, the catalog, all checks, and a list of what changed.
5. If the source answers a kind of question better than the others, or forms its paths in a new way, add it to the tables in `AGENTS.md`.

## Refreshing

```sh
python3 -I tools/build.py               # every collector, two at a time, then the catalog and the checks
python3 -I tools/build.py nix-dev niri  # only these
python3 -I tools/build.py --no-collect  # only the catalog and the checks
```

The search tool builds its index again by itself when pages changed. A new NixOS release: change `tools/pins.json` first. A collector that failed leaves the pages it made before as they were; its
output is in `logs/<source>.log` in the work folder.

## Checking

`python3 -I tools/check.py` for everything, or with the names of sources. It has to end without errors. Then read some pages:
the longest, the one with the biggest table, one with nested lists and code. A page that reads badly is a bug in the collector.

Without names it also fails when a generated catalog file doesn't match `docs/`: run `python3 -I tools/catalog.py` and check again.
The top of `tools/check.py` says how to keep lists of words that must never get into the repository.

## Publishing your own edition

Anyone may fork this library, refresh it and publish the result, under this name or another. That is what it is for: more copies,
and newer ones, make NixOS easier for everyone. Nothing has to be asked and nothing has to be sent back.

1. Fork the repository, or clone it and push it elsewhere.
2. A newer NixOS release: change the release, the Nixpkgs commit and the Home Manager branch in `tools/pins.json`.
3. `python3 -I tools/build.py`. A collector that fails keeps the pages it made before, and the build says which one failed:
   upstream moved something, and that collector needs a change.
4. Put the address of your edition in these places:
   - `REPOSITORY` and `SITE` in `tools/catalog.py`, which are the links of the front page and the addresses in `robots.txt` and `sitemap.xml`. `python3 -I tools/catalog.py` writes those three files again.
   - the clone command and the website address under "Get it" in `README.md`
   - the website address at the top of `AGENTS.md`
   - the notice in `tools/collectors/arch-wiki.py` that says who changed and publishes this copy of the ArchWiki. Its licence, the
     GNU Free Documentation License, asks for the publisher of a modified version, and for your edition that is you. Run that collector after the change.
   - `indexnow-key.txt` is the key of this edition for IndexNow, a way to tell search engines about a change. Take it out, or put a key of your own in it.
5. `python3 -I tools/check.py` has to end without errors. Then commit and push.
6. For a website on GitHub: Settings, Pages, "Deploy from a branch", your branch and the folder `/`. A repository named
   `<account>.github.io` is served at that address, any other at `https://<account>.github.io/<repository>/`.
   The file `.nojekyll` makes GitHub serve every file as it is.

What stays as it is:

- Every page keeps its front matter, and `LICENSES/` keeps the licence text of every source. The build writes both, so this only
  needs care when you take a part out by hand.
- The rules for a collector, above all the third: a source goes in only when upstream's own licence file allows passing it on.
- `tools/LICENSE` asks nothing of you. The tools, the catalog and these texts are under MIT No Attribution: change them as you like.
