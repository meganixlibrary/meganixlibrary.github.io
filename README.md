# MegaNix: a large, LLM-friendly library of NixOS documentation, offline and in Markdown

<img src="logo.png" alt="The logo of the MegaNix Library: an open book with a snowflake above it" width="180" align="right">

<!-- catalog:numbers -->
12,129 pages from 41 sources, 89.7 MB of Markdown.
<!-- /catalog:numbers -->

This repository holds documentation for NixOS, copied from its upstream sources and converted to plain Markdown.
There is one page per file, and every page names its source, its upstream address and its licence.
It is made for reading without a network, for `grep`, and for language models that work with files: an AI coding agent such as Claude Code, Codex or Cursor can search it and answer from the real manuals, and it serves as a corpus for retrieval (RAG).

## Get it

```sh
git clone --depth 1 https://github.com/meganixlibrary/meganixlibrary.github.io meganix
cd meganix
python3 tools/nixlib.py find enable flakes
```

It needs Python 3 and nothing else. The first search builds an index, which takes about 15 seconds.

Without a clone: <https://meganixlibrary.github.io> serves every file of this repository as it is. Its front page looks in the titles and headings of all pages, and a program can start at `https://meganixlibrary.github.io/llms.txt` and follow the links.

## What it is, and what it is not

- **A collection.** The manuals of NixOS, Nixpkgs, Nix and Home Manager; every option and every package of one release; the NixOS wiki and the ArchWiki; the documentation of systemd, the kernel, Btrfs and cryptsetup; the guides of community projects. The full list is [below](#the-sources).
- **Converted, not rewritten.** A page says what upstream says. The format changed, navigation and pictures went, and a long page was cut at its headings. Nothing is summarised, corrected or added.
- **Organised.** One layout for every source, one catalog of all pages, a list of pages for each source, and a search tool.
- **One version.** It describes one NixOS release, named in the next section. It does not follow upstream day by day.
- **Not official.** The NixOS project and the other sources did not make this collection and do not endorse it.
- **Not complete.** What could not be copied, mostly because of its licence, has a link in [catalog/ELSEWHERE.md](catalog/ELSEWHERE.md).
- **Made to be copied.** Clone it, mirror it, give it to your tools and your language model: that is what it is for. Fork it, refresh it and publish a newer edition of your own: [how](#make-your-own-edition). Every licence in it allows that; some ask that the licence and the credit go along with the pages, and every page carries both.
- **Without a licence of its own.** Every source keeps its own licence. See [Licences](#licences).

## Which version

<!-- catalog:pins -->
NixOS 26.11, with Nixpkgs at commit `2b3e32f383b898dd2d63f0133062d3f176925674`, Home Manager at `release-26.11`. The pins are in `tools/pins.json`.
<!-- /catalog:pins -->

- The manuals, the options and the packages are made from that Nixpkgs commit.
- Programs that NixOS ships, such as Nix, systemd and the kernel, are documented at the version that commit has. The description of each source says which version that is.
- Wikis and projects without versions are as they were on the date in the table of sources. A wiki page has the date of its last edit in its front matter (`updated`).

## Layout

| Path | What |
|---|---|
| `docs/<source>/` | the pages, one folder per source, Markdown only |
| `catalog/SOURCES.md` | every source: what it is, size, licence, upstream revision and date |
| `catalog/pages/<source>.md` | the pages of one source as links, in reading order |
| `catalog/pages.jsonl` | one line of JSON per page: path, title, source, kind, licence, address, headings |
| `catalog/ELSEWHERE.md` | places worth knowing that are linked and not copied |
| `LICENSES/` | the licence text of each source, and an overview in `LICENSES/README.md` |
| `tools/` | the scripts that make and check all of this, and the search tool |
| `AGENTS.md`, `llms.txt` | instructions and an entry point for a language model |
| `index.html`, `.nojekyll` | the front page of the website, made by `tools/catalog.py`, and the file that tells GitHub Pages to serve everything as it is |
| `robots.txt`, `sitemap.xml` | for search engines: everything may be read, and the address of every file worth reading; made by `tools/catalog.py` |
| `indexnow-key.txt` | the key with which this edition tells search engines that it changed (IndexNow); public by design |
| `logo.png`, `favicon.png` | the logo, and its book as a small icon |
| `CONTRIBUTING.md` | how a page is made, how to add a source, and how to publish an edition of your own |

## A page

```markdown
---
title: "Flakes"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Flakes"
license: "MIT"
updated: "2026-10-25"
---

# Flakes

The text, as upstream wrote it.
```

The front matter has one field per line and every value is JSON. `title`, `source`, `url` and `license` are always there.
`part_of` names the page that a part was cut from. Wiki pages also have `updated`, `revision`, `categories` and `aliases` (the names that redirect to the page).

Every page is a changed copy of an upstream file: the scripts in `tools/` converted it, on the date of the commit that added or last changed it.

## Searching by hand

Run these from the top of the repository. `rg` (ripgrep) takes the same patterns as `grep -rn` here and is faster.

```sh
# An option of NixOS by its name. An option is a heading: two hash signs, a space, the name in backticks.
grep -rn -x -F '## `services.openssh.enable`' docs/nixos-options
rg -n -x -F '## `services.openssh.enable`' docs/nixos-options

# Every option under a name.
grep -rn '^## `services\.openssh\.' docs/nixos-options

# An option of Home Manager.
grep -rn -x -F '## `programs.git.enable`' docs/home-manager-options

# A package by its attribute name. A package is a table row that starts with the name in backticks.
grep -rn '^| `firefox` |' docs/nixpkgs-packages

# Packages by words of their description.
grep -rni 'pdf viewer' docs/nixpkgs-packages

# A function of the Nixpkgs library.
grep -rn -x -F '## `lib.strings.concatMapStrings`' docs/nixpkgs-lib

# A page by its title, in every source. The catalog has one line per page; field 4 is the path.
grep -F '"title": "Flakes"' catalog/pages.jsonl | cut -d '"' -f 4

# Pages with a word in their title.
grep -i '"title": "[^"]*bluetooth' catalog/pages.jsonl | cut -d '"' -f 4

# The page that has a heading, here an option: the same lookup without reading docs/.
grep -F '"`services.openssh.enable`"' catalog/pages.jsonl | cut -d '"' -f 4

# A manual page. The file is NAME.SECTION.md.
ls docs/systemd-man/systemd.timer.5.md docs/cryptsetup/cryptsetup-open.8.md

# A setting in a manual page. Settings are headings.
grep -rn '^#* `OnCalendar=`' docs/systemd-man

# A kernel parameter. Each has a file.
ls docs/linux-kernel-docs/admin-guide/kernel-parameters | grep mitigations

# A setting of nix.conf. Each has a file.
ls docs/nix-manual/command-ref/conf-file/available-settings | grep substituters

# A wiki page by a name that redirects to it.
grep -rl '^aliases: .*"Flake"' docs/nixos-wiki

# Words anywhere: the files that have them, most hits first.
grep -rci 'secure boot' docs | grep -v ':0$' | sort -t : -k 2 -nr | head
```

With `jq`, the catalog answers more exact questions:

```sh
jq -r 'select(.source == "nixos-wiki" and .updated >= "2026-10-01") | .path' catalog/pages.jsonl
```

## Searching with the tool

`tools/nixlib.py` searches all pages and puts the best answers first. It uses only the Python standard library.

```sh
python3 tools/nixlib.py find secure boot                   # the sections that answer these words, best first
python3 tools/nixlib.py find services.openssh.enable       # an exact name works too
python3 tools/nixlib.py find -n 5 -s nixos-wiki bluetooth  # five results, from one source
python3 tools/nixlib.py find -k reference openssh          # from one kind of source
python3 tools/nixlib.py find --json flake inputs           # one JSON object per line
python3 tools/nixlib.py show docs/nixos-wiki/Flakes.md     # prints a page; PATH#ANCHOR prints one section
python3 tools/nixlib.py sources                            # the sources and their kinds
python3 tools/nixlib.py index                              # builds the index again; find does that itself when it is needed
python3 tools/nixlib.py test                               # the tool's own test questions
```

The names for `-s` are in the first column of the table below, and the kinds for `-k` in the third.
The index is one file in `.cache/`, which is not in git.

How good it is: `test` asks 346 questions and looks for the right page among the first five results. That holds for 97% of the questions the tool was tuned on, and for 90% and 83% of two sets that were kept apart from the tuning. It is strongest on exact names (an option, a setting, a command, an error message) and weakest on vague questions and on "what is the difference between".

## The sources

<!-- catalog:sources -->
| Source | Name | Kind | By its project | Pages | Size | Licence | Revision | Date |
|---|---|---|---|---:|---:|---|---|---|
| [`nixos-manual`](catalog/pages/nixos-manual.md) | NixOS Manual | nixos | yes | 226 | 806 kB | MIT | `2b3e32f383b8` | 2026-12-29 |
| [`nixos-release-notes`](catalog/pages/nixos-release-notes.md) | NixOS Release Notes | nixos | yes | 64 | 1.0 MB | MIT | `2b3e32f383b8` | 2026-12-29 |
| [`nixpkgs-manual`](catalog/pages/nixpkgs-manual.md) | Nixpkgs Manual | nixos | yes | 221 | 1.4 MB | MIT | `2b3e32f383b8` | 2026-12-29 |
| [`nixos-options`](catalog/pages/nixos-options.md) | NixOS options | reference | yes | 2,072 | 12.3 MB | MIT | `2b3e32f383b8` | 2026-12-29 |
| [`nixpkgs-lib`](catalog/pages/nixpkgs-lib.md) | Nixpkgs Library Functions | reference | yes | 21 | 349 kB | MIT | `2b3e32f383b8` | 2026-12-29 |
| [`nixpkgs-packages`](catalog/pages/nixpkgs-packages.md) | Nixpkgs packages | reference | yes | 666 | 22.3 MB | MIT | `2b3e32f383b8` | 2026-12-29 |
| [`nix-dev`](catalog/pages/nix-dev.md) | nix.dev | nix | yes | 54 | 370 kB | CC-BY-SA-4.0 | `9ad7442bd604` | 2026-12-29 |
| [`nix-manual`](catalog/pages/nix-manual.md) | Nix Reference Manual | nix | yes | 598 | 2.6 MB | LGPL-2.1-or-later | `4c9c2490ff10` | 2026-11-09 |
| [`nix-pills`](catalog/pages/nix-pills.md) | Nix Pills | nix | yes | 21 | 189 kB | CC-BY-SA-4.0 | `4df971884fa9` | 2026-05-28 |
| [`nix-rfcs`](catalog/pages/nix-rfcs.md) | Nix RFCs | nix | yes | 45 | 469 kB | CC-BY-SA-4.0 | `32c871cae67f` | 2026-06-05 |
| [`home-manager-manual`](catalog/pages/home-manager-manual.md) | Home Manager manual | home-manager | yes | 59 | 215 kB | MIT | `aa0a6b14241f` | 2026-12-29 |
| [`home-manager-options`](catalog/pages/home-manager-options.md) | Home Manager options | home-manager | yes | 657 | 2.8 MB | MIT | `aa0a6b14241f` | 2026-12-29 |
| [`arch-wiki`](catalog/pages/arch-wiki.md) | ArchWiki | wiki | no | 2,823 | 23.9 MB | GFDL-1.3-or-later | `20261101-1` | 2026-11-01 |
| [`nixos-wiki`](catalog/pages/nixos-wiki.md) | NixOS Wiki | wiki | yes | 947 | 4.4 MB | MIT | `oldid-36145` | 2026-12-29 |
| [`agenix`](catalog/pages/agenix.md) | agenix | ecosystem | yes | 17 | 29 kB | CC0-1.0 | `60b6a60f2503` | 2026-11-27 |
| [`awesome-nix`](catalog/pages/awesome-nix.md) | Awesome Nix | ecosystem | no | 1 | 27 kB | CC0-1.0 | `ecbb552376ae` | 2026-07-23 |
| [`deploy-rs`](catalog/pages/deploy-rs.md) | deploy-rs | ecosystem | yes | 1 | 13 kB | MPL-2.0 | `0ce0cab976b2` | 2026-12-23 |
| [`disko`](catalog/pages/disko.md) | disko | ecosystem | yes | 10 | 52 kB | MIT | `2e99380b326b` | 2026-12-22 |
| [`flake-parts`](catalog/pages/flake-parts.md) | flake-parts | ecosystem | yes | 2 | 9 kB | MIT | `63bf28d1422c` | 2026-12-01 |
| [`impermanence`](catalog/pages/impermanence.md) | impermanence | ecosystem | yes | 1 | 15 kB | MIT | `2d2055b71d42` | 2026-12-18 |
| [`lanzaboote`](catalog/pages/lanzaboote.md) | Lanzaboote | ecosystem | yes | 16 | 43 kB | GPL-3.0-only | `c2b00e2b0e7f` | 2026-12-30 |
| [`nh`](catalog/pages/nh.md) | nh | ecosystem | yes | 2 | 32 kB | EUPL-1.2 | `69abbc2cd446` | 2026-11-28 |
| [`nix-direnv`](catalog/pages/nix-direnv.md) | nix-direnv | ecosystem | yes | 1 | 10 kB | MIT | `7a8340f74786` | 2026-07-28 |
| [`nix-index`](catalog/pages/nix-index.md) | nix-index | ecosystem | yes | 1 | 5 kB | BSD-3-Clause | `6b5092fcffae` | 2026-07-02 |
| [`nix-ld`](catalog/pages/nix-ld.md) | nix-ld | ecosystem | yes | 1 | 9 kB | MIT | `af1a6c38d6a9` | 2026-10-28 |
| [`nixos-and-flakes-book`](catalog/pages/nixos-and-flakes-book.md) | NixOS & Flakes Book | ecosystem | no | 44 | 276 kB | CC-BY-SA-4.0 | `d15250a1fbe2` | 2026-11-01 |
| [`nixos-anywhere`](catalog/pages/nixos-anywhere.md) | nixos-anywhere | ecosystem | yes | 20 | 85 kB | MIT | `1216c610c2fe` | 2026-12-30 |
| [`nixos-hardware`](catalog/pages/nixos-hardware.md) | nixos-hardware | ecosystem | yes | 160 | 394 kB | CC0-1.0 | `d53962be76d4` | 2026-12-29 |
| [`nixos-wsl`](catalog/pages/nixos-wsl.md) | NixOS-WSL | ecosystem | yes | 10 | 13 kB | Apache-2.0 | `bd3c54998610` | 2026-12-06 |
| [`nixvim`](catalog/pages/nixvim.md) | Nixvim | ecosystem | yes | 8 | 39 kB | MIT | `f77d715be35f` | 2026-12-27 |
| [`sops-nix`](catalog/pages/sops-nix.md) | sops-nix | ecosystem | yes | 1 | 43 kB | MIT | `031cadb3ecf1` | 2026-12-08 |
| [`stylix`](catalog/pages/stylix.md) | Stylix | ecosystem | yes | 4 | 19 kB | MIT | `2968f1adbf95` | 2026-12-28 |
| [`hyprland-wiki`](catalog/pages/hyprland-wiki.md) | Hyprland Wiki | desktop | yes | 120 | 497 kB | BSD-3-Clause | `d8e780c65dbb` | 2026-10-28 |
| [`niri`](catalog/pages/niri.md) | niri | desktop | yes | 44 | 299 kB | GPL-3.0-or-later | `8ed0da44d974` | 2026-04-25 |
| [`uwsm`](catalog/pages/uwsm.md) | UWSM | desktop | yes | 1 | 47 kB | MIT | `05da94b3da62` | 2026-11-09 |
| [`btrfs-docs`](catalog/pages/btrfs-docs.md) | Btrfs documentation | linux | yes | 113 | 877 kB | GPL-2.0-only | `afdc3a65e33f` | 2026-10-23 |
| [`cryptsetup`](catalog/pages/cryptsetup.md) | cryptsetup manual pages and FAQ | linux | yes | 45 | 423 kB | GPL-2.0-or-later AND CC-BY-SA-4.0 | `f1dbcce19071` | 2026-09-07 |
| [`flatpak-docs`](catalog/pages/flatpak-docs.md) | Flatpak documentation | linux | yes | 34 | 242 kB | CC-BY-4.0 | `5a6b0c1df092` | 2026-12-01 |
| [`linux-kernel-docs`](catalog/pages/linux-kernel-docs.md) | Linux kernel documentation | linux | yes | 2,119 | 6.8 MB | GPL-2.0-only | `7d0a66e4bb90` | 2025-11-30 |
| [`systemd-docs`](catalog/pages/systemd-docs.md) | systemd.io | linux | yes | 95 | 950 kB | LGPL-2.1-or-later | `63511d7283d7` | 2026-11-04 |
| [`systemd-man`](catalog/pages/systemd-man.md) | systemd manual pages | linux | yes | 784 | 5.3 MB | LGPL-2.1-or-later AND MIT-0 | `63511d7283d7` | 2026-11-04 |
<!-- /catalog:sources -->

"By its project" is yes when the text is written by the project it describes. More about each source: [catalog/SOURCES.md](catalog/SOURCES.md).

## Refreshing it

Every page is made by a collector, a script in `tools/collectors/` that fetches one source from upstream and converts it.

```sh
python3 -I tools/build.py               # every collector, then the catalog, then the checks
python3 -I tools/build.py nixos-wiki    # one source, or several
python3 -I tools/build.py --no-collect  # only the catalog and the checks
```

- A collector needs the network, `git` and `pandoc`. The manuals, the options and the Nix manual also need Nix.
- Many collectors read the pinned Nixpkgs to see which version of a program NixOS ships. The first of them fetches that commit once: about 80 MB to download, 400 MB on disk, in `.work/`.
- The release and the Nixpkgs commit are in `tools/pins.json`. The collectors read them from there.
- The search tool sees that pages changed and builds its index again at the next search.
- `tools/build.py` says which pages were added, removed or changed. Run on the same upstream revision, a collector gives the same files.
- Never edit a page in `docs/` or a generated file in `catalog/` by hand. [CONTRIBUTING.md](CONTRIBUTING.md) says how to change a collector and how to add a source.

## Make your own edition

MegaNix is there to help the NixOS community, and it helps most when many people keep a copy and some keep theirs newer than this one.
You are invited to fork it, refresh it and publish the result. No permission is needed, and nothing has to come back here.

1. Fork the repository, or clone it and push it to a place of your own.
2. For a newer NixOS release, change `tools/pins.json`.
3. Run `python3 -I tools/build.py`. It fetches every source again, makes the pages and the catalog, and runs the checks.
4. Put your own address in. [CONTRIBUTING.md](CONTRIBUTING.md#publishing-your-own-edition) lists the places.
5. Commit and push. With GitHub Pages turned on, your edition is a website too.

The licence of each source goes along with its pages: the build writes it into every page and into `LICENSES/`.
The version and the dates in this README are filled in by the build, so your edition says by itself how new it is.

## Licences

This repository is a collection. Every source keeps its own licence, and no licence covers the repository as a whole.

- [LICENSES/README.md](LICENSES/README.md) lists, for each source, its licence, who to credit and what the conversion changed. The licence text of a source is `LICENSES/<source>.txt`.
- Every page names its licence in the `license` field of its front matter. Some sources have pages under more than one licence; the field of the page decides.
- If you pass on a part of this collection, pass on the licence text of each source you take, keep the front matter of the pages, and follow each licence.
- The scripts in `tools/`, the files in `catalog/` and the texts at the top of the repository (this README, `AGENTS.md`, `CONTRIBUTING.md`, `llms.txt`, `index.html`, the logo) are MegaNix's own work. Their licence is MIT No Attribution (MIT-0): [tools/LICENSE](tools/LICENSE). Copy them, change them and pass them on, with or without credit.
