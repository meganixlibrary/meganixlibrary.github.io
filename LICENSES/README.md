# Licences

This repository is a collection. Every source keeps its own licence. No licence covers the repository as a whole.

- A source is one folder in `docs/`. Its licence text, as upstream gives it, is `LICENSES/<source>.txt`.
- Every page names its licence in the `license` field of its front matter, as an SPDX expression, and its upstream address in `url`. For a page, that field decides. In 4 sources some pages have another licence than the source as a whole; they are named below.
- The text of a page is upstream's. It was converted to Markdown and nothing was rewritten. What the conversion changed is said for each source below.
- Every page in `docs/` is therefore a changed copy of an upstream file. The change is that conversion, made by the scripts in `tools/`. Its date is the date of the commit in this repository that added or last changed the page, and the history of this repository is the record of the changes.
- The authors to credit are named for each source below. Where the authors are the contributors of a wiki or a repository, the record of who wrote what is the history upstream, at the `url` of the page.
- The scripts in `tools/`, the files in `catalog/` and the texts at the top of the repository are not part of any source. They are MegaNix's own work, under MIT No Attribution (MIT-0): [tools/LICENSE](../tools/LICENSE).
- What is linked and not copied, often because of its licence: [catalog/ELSEWHERE.md](../catalog/ELSEWHERE.md).

## Overview

| Source | Name | Licence | Licence text | Pages |
|---|---|---|---|---:|
| `agenix` | agenix | CC0-1.0 | [agenix.txt](agenix.txt) | 17 |
| `arch-wiki` | ArchWiki | GFDL-1.3-or-later | [arch-wiki.txt](arch-wiki.txt) | 2,823 |
| `awesome-nix` | Awesome Nix | CC0-1.0 | [awesome-nix.txt](awesome-nix.txt) | 1 |
| `btrfs-docs` | Btrfs documentation | GPL-2.0-only | [btrfs-docs.txt](btrfs-docs.txt) | 113 |
| `cryptsetup` | cryptsetup manual pages and FAQ | GPL-2.0-or-later AND CC-BY-SA-4.0 | [cryptsetup.txt](cryptsetup.txt) | 45 |
| `deploy-rs` | deploy-rs | MPL-2.0 | [deploy-rs.txt](deploy-rs.txt) | 1 |
| `disko` | disko | MIT | [disko.txt](disko.txt) | 10 |
| `flake-parts` | flake-parts | MIT | [flake-parts.txt](flake-parts.txt) | 2 |
| `flatpak-docs` | Flatpak documentation | CC-BY-4.0 | [flatpak-docs.txt](flatpak-docs.txt) | 34 |
| `home-manager-manual` | Home Manager manual | MIT | [home-manager-manual.txt](home-manager-manual.txt) | 59 |
| `home-manager-options` | Home Manager options | MIT | [home-manager-options.txt](home-manager-options.txt) | 657 |
| `hyprland-wiki` | Hyprland Wiki | BSD-3-Clause | [hyprland-wiki.txt](hyprland-wiki.txt) | 120 |
| `impermanence` | impermanence | MIT | [impermanence.txt](impermanence.txt) | 1 |
| `lanzaboote` | Lanzaboote | GPL-3.0-only | [lanzaboote.txt](lanzaboote.txt) | 16 |
| `linux-kernel-docs` | Linux kernel documentation | GPL-2.0-only | [linux-kernel-docs.txt](linux-kernel-docs.txt) | 2,119 |
| `nh` | nh | EUPL-1.2 | [nh.txt](nh.txt) | 2 |
| `niri` | niri | GPL-3.0-or-later | [niri.txt](niri.txt) | 44 |
| `nix-dev` | nix.dev | CC-BY-SA-4.0 | [nix-dev.txt](nix-dev.txt) | 54 |
| `nix-direnv` | nix-direnv | MIT | [nix-direnv.txt](nix-direnv.txt) | 1 |
| `nix-index` | nix-index | BSD-3-Clause | [nix-index.txt](nix-index.txt) | 1 |
| `nix-ld` | nix-ld | MIT | [nix-ld.txt](nix-ld.txt) | 1 |
| `nix-manual` | Nix Reference Manual | LGPL-2.1-or-later | [nix-manual.txt](nix-manual.txt) | 598 |
| `nix-pills` | Nix Pills | CC-BY-SA-4.0 | [nix-pills.txt](nix-pills.txt) | 21 |
| `nix-rfcs` | Nix RFCs | CC-BY-SA-4.0 | [nix-rfcs.txt](nix-rfcs.txt) | 45 |
| `nixos-and-flakes-book` | NixOS & Flakes Book | CC-BY-SA-4.0 | [nixos-and-flakes-book.txt](nixos-and-flakes-book.txt) | 44 |
| `nixos-anywhere` | nixos-anywhere | MIT | [nixos-anywhere.txt](nixos-anywhere.txt) | 20 |
| `nixos-hardware` | nixos-hardware | CC0-1.0 | [nixos-hardware.txt](nixos-hardware.txt) | 160 |
| `nixos-manual` | NixOS Manual | MIT | [nixos-manual.txt](nixos-manual.txt) | 226 |
| `nixos-options` | NixOS options | MIT | [nixos-options.txt](nixos-options.txt) | 2,072 |
| `nixos-release-notes` | NixOS Release Notes | MIT | [nixos-release-notes.txt](nixos-release-notes.txt) | 64 |
| `nixos-wiki` | NixOS Wiki | MIT | [nixos-wiki.txt](nixos-wiki.txt) | 947 |
| `nixos-wsl` | NixOS-WSL | Apache-2.0 | [nixos-wsl.txt](nixos-wsl.txt) | 10 |
| `nixpkgs-lib` | Nixpkgs Library Functions | MIT | [nixpkgs-lib.txt](nixpkgs-lib.txt) | 21 |
| `nixpkgs-manual` | Nixpkgs Manual | MIT | [nixpkgs-manual.txt](nixpkgs-manual.txt) | 221 |
| `nixpkgs-packages` | Nixpkgs packages | MIT | [nixpkgs-packages.txt](nixpkgs-packages.txt) | 666 |
| `nixvim` | Nixvim | MIT | [nixvim.txt](nixvim.txt) | 8 |
| `sops-nix` | sops-nix | MIT | [sops-nix.txt](sops-nix.txt) | 1 |
| `stylix` | Stylix | MIT | [stylix.txt](stylix.txt) | 4 |
| `systemd-docs` | systemd.io | LGPL-2.1-or-later | [systemd-docs.txt](systemd-docs.txt) | 95 |
| `systemd-man` | systemd manual pages | LGPL-2.1-or-later AND MIT-0 | [systemd-man.txt](systemd-man.txt) | 784 |
| `uwsm` | UWSM | MIT | [uwsm.txt](uwsm.txt) | 1 |

## Sources by licence

- Apache-2.0: nixos-wsl
- BSD-3-Clause: hyprland-wiki, nix-index
- CC-BY-4.0: flatpak-docs
- CC-BY-SA-4.0: nix-dev, nix-pills, nix-rfcs, nixos-and-flakes-book
- CC0-1.0: agenix, awesome-nix, nixos-hardware
- EUPL-1.2: nh
- GFDL-1.3-or-later: arch-wiki
- GPL-2.0-only: btrfs-docs, linux-kernel-docs
- GPL-2.0-or-later AND CC-BY-SA-4.0: cryptsetup
- GPL-3.0-only: lanzaboote
- GPL-3.0-or-later: niri
- LGPL-2.1-or-later: nix-manual, systemd-docs
- LGPL-2.1-or-later AND MIT-0: systemd-man
- MIT: disko, flake-parts, home-manager-manual, home-manager-options, impermanence, nix-direnv, nix-ld, nixos-anywhere, nixos-manual, nixos-options, nixos-release-notes, nixos-wiki, nixpkgs-lib, nixpkgs-manual, nixpkgs-packages, nixvim, sops-nix, stylix, uwsm
- MPL-2.0: deploy-rs

## Each source

### agenix

- Name: agenix
- Licence: CC0-1.0
- Licence text: [agenix.txt](agenix.txt)
- Credit: Ryan Mulligan and the agenix contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/ryantm/agenix.git>, revision `60b6a60f2503f93d131b74c2f7f8600dc6ffbb28`, 2026-11-27

### arch-wiki

- Name: ArchWiki
- Licence: GFDL-1.3-or-later
- Licence text: [arch-wiki.txt](arch-wiki.txt)
- Credit: ArchWiki contributors; the authors of a page are in its history on wiki.archlinux.org (the page's url with ?action=history)
- Changed: Converted from the HTML of the arch-wiki-docs package to Markdown; navigation, tables of contents, edit links, category bars, footers, icons and notices for editors about the wiki's style left out; long pages cut into parts at their headings; links between pages made relative, links to wiki pages that are not in this copy point to wiki.archlinux.org; front matter added. Pages in other languages and pages only about Arch Linux as a project (administration, package manager, repositories, packaging guidelines, installer) are not included. The text itself is unchanged.
- Copied from: <https://archlinux.org/packages/extra/any/arch-wiki-docs/>, revision `20261101-1`, 2026-11-01

### awesome-nix

- Name: Awesome Nix
- Licence: CC0-1.0
- Licence text: [awesome-nix.txt](awesome-nix.txt)
- Credit: The awesome-nix contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/nix-community/awesome-nix.git>, revision `ecbb552376aef2bcf1614c0879dcd4268f59da6b`, 2026-07-23

### btrfs-docs

- Name: Btrfs documentation
- Licence: GPL-2.0-only
- Licence text: [btrfs-docs.txt](btrfs-docs.txt)
- Credit: The Btrfs developers and contributors
- Changed: Converted from reStructuredText to Markdown: the chapters that several pages include are worked in, Sphinx directives worked out, references between the documents turned into links, pictures replaced by links, two links in the syntax of the former wiki replaced by their text. Front matter added. The text itself is unchanged.
- Copied from: <https://github.com/kdave/btrfs-progs.git>, revision `afdc3a65e33f4d42f768ad50dca20c32e5ee1496`, 2026-10-23

### cryptsetup

- Name: cryptsetup manual pages and FAQ
- Licence: GPL-2.0-or-later AND CC-BY-SA-4.0
- Licence text: [cryptsetup.txt](cryptsetup.txt)
- Credit: The cryptsetup project and its contributors; the FAQ is maintained by Arno Wagner and names its contributors in its last section
- Changed: Manual pages converted from AsciiDoc to Markdown: the options that all pages share are worked in for the command of each page, references between the manual pages are links. FAQ: every question is a heading where upstream has a list item, the sections are one level lower, the list of sections at the start is left out. Front matter added. The text itself is unchanged.
- Copied from: <https://gitlab.com/cryptsetup/cryptsetup.git>, revision `f1dbcce190719c9e177e8fbaf3df0b908f87d920`, 2026-09-07
- Licence per page: CC-BY-SA-4.0 on 13 pages; GPL-2.0-or-later on 32 pages

### deploy-rs

- Name: deploy-rs
- Licence: MPL-2.0
- Licence text: [deploy-rs.txt](deploy-rs.txt)
- Credit: Serokell, Yannik Sander and the deploy-rs contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/serokell/deploy-rs.git>, revision `0ce0cab976b2b9fad4ebbe21d366300830f4a67a`, 2026-12-23

### disko

- Name: disko
- Licence: MIT
- Licence text: [disko.txt](disko.txt)
- Credit: Nix community projects (the disko contributors)
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/nix-community/disko.git>, revision `2e99380b326b8007a24c3ab27551a9de8c652e1c`, 2026-12-22

### flake-parts

- Name: flake-parts
- Licence: MIT
- Licence text: [flake-parts.txt](flake-parts.txt)
- Credit: Hercules CI and the flake-parts contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/hercules-ci/flake-parts.git>, revision `63bf28d1422cb81de4e64a29cb4c7b92ca5d97fc`, 2026-12-01

### flatpak-docs

- Name: Flatpak documentation
- Licence: CC-BY-4.0
- Licence text: [flatpak-docs.txt](flatpak-docs.txt)
- Credit: Flatpak Team
- Changed: Converted from reStructuredText to Markdown: Sphinx directives worked out, references between the documents turned into links, pictures replaced by links. Every page starts with its title as its only top heading: a further top heading is one level lower. Front matter added. The text itself is unchanged.
- Copied from: <https://github.com/flatpak/flatpak-docs.git>, revision `5a6b0c1df0921e503b75b2f6e4bdf335404c0989`, 2026-12-01

### home-manager-manual

- Name: Home Manager manual
- Licence: MIT
- Licence text: [home-manager-manual.txt](home-manager-manual.txt)
- Credit: Home Manager contributors
- Changed: Converted from the Markdown of nixos-render-docs to plain Markdown, one page for each file as on upstream's site, front matter added, links adjusted; the text itself is unchanged.
- Copied from: <https://github.com/nix-community/home-manager.git>, revision `aa0a6b14241f00d344e1a56a9992a61be71b335a`, 2026-12-29

### home-manager-options

- Name: Home Manager options
- Licence: MIT
- Licence text: [home-manager-options.txt](home-manager-options.txt)
- Credit: Home Manager contributors
- Changed: Made from the options.json that docs/default.nix of the release branch builds, with the pinned Nixpkgs: one page for each group of options, descriptions converted from the Markdown of nixos-render-docs to plain Markdown, links between options added; the text itself is unchanged.
- Copied from: <https://github.com/nix-community/home-manager.git>, revision `aa0a6b14241f00d344e1a56a9992a61be71b335a`, 2026-12-29

### hyprland-wiki

- Name: Hyprland Wiki
- Licence: BSD-3-Clause
- Licence text: [hyprland-wiki.txt](hyprland-wiki.txt)
- Credit: vaxerski and the contributors of the Hyprland wiki
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged. The lists of sub-pages that the site makes are written out as lists of links.
- Copied from: <https://github.com/hyprwm/hyprland-wiki.git>, revision `d8e780c65dbb7b903b104b7739f3970d27c98b62`, 2026-10-28

### impermanence

- Name: impermanence
- Licence: MIT
- Licence text: [impermanence.txt](impermanence.txt)
- Credit: Nix community projects (the impermanence contributors)
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged. The README is written in Org: pandoc made Markdown of it first.
- Copied from: <https://github.com/nix-community/impermanence.git>, revision `2d2055b71d42671d37737ca52deb45851d4ed51b`, 2026-12-18

### lanzaboote

- Name: Lanzaboote
- Licence: GPL-3.0-only
- Licence text: [lanzaboote.txt](lanzaboote.txt)
- Credit: The Lanzaboote contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/nix-community/lanzaboote.git>, revision `c2b00e2b0e7f3d2610bafd780fe7adbb04b0b5ef`, 2026-12-30

### linux-kernel-docs

- Name: Linux kernel documentation
- Licence: GPL-2.0-only
- Licence text: [linux-kernel-docs.txt](linux-kernel-docs.txt)
- Credit: The kernel development community
- Changed: Converted from reStructuredText to Markdown: Sphinx directives worked out, references between the documents turned into links, tables with nested content flattened, pictures replaced by links. The list of kernel parameters got a heading per parameter and the list of device numbers a heading per number, with the text below each heading as upstream has it. Every page starts with its title as its only top heading: further top headings of a document are one level lower. Front matter added. The text itself is unchanged.
- Copied from: <https://github.com/torvalds/linux.git>, revision `7d0a66e4bb9081d75c82ec4957c50034cb0ea449`, 2025-11-30
- Licence per page: GPL-2.0-only on 2,076 pages; GPL-2.0-only OR MIT on 1 page; GPL-2.0-or-later on 6 pages; GPL-2.0-or-later OR CC-BY-4.0 on 36 pages

### nh

- Name: nh
- Licence: EUPL-1.2
- Licence text: [nh.txt](nh.txt)
- Credit: The nh contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged. The HTML header of the README is replaced by the name and its one line of text.
- Copied from: <https://github.com/nix-community/nh.git>, revision `69abbc2cd44609b649fbf00d6c387f4f7fc56c94`, 2026-11-28

### niri

- Name: niri
- Licence: GPL-3.0-or-later
- Licence text: [niri.txt](niri.txt)
- Credit: Ivan Molodetskikh and the niri contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged. Titles are made from the file names, as the site does. The small 'Since' and 'Until' marks are written as (Since: version).
- Copied from: <https://github.com/niri-wm/niri.git>, revision `8ed0da44d974c32c6877d2f4630c314da0717ecb`, 2026-04-25

### nix-dev

- Name: nix.dev
- Licence: CC-BY-SA-4.0
- Licence text: [nix-dev.txt](nix-dev.txt)
- Credit: The Nix documentation team and the nix.dev contributors; copyright NixOS Foundation
- Changed: Converted from MyST Markdown to plain Markdown, front matter added, links adjusted. Notes and other boxes are quotes, tabs and cards are paragraphs under their title in bold, tables of contents are lists of links, the terms of the glossary are headings, included files are put in, a code block's caption is a line above it, and the words Expression and Value that the site prints on code blocks are lines above them. The text itself is unchanged.
- Copied from: <https://github.com/NixOS/nix.dev.git>, revision `9ad7442bd6040115267fbb9a72263608699aa14f`, 2026-12-29

### nix-direnv

- Name: nix-direnv
- Licence: MIT
- Licence text: [nix-direnv.txt](nix-direnv.txt)
- Credit: Nix community projects (the nix-direnv contributors)
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/nix-community/nix-direnv.git>, revision `7a8340f7478661c9a28b9014d0575a171f49dbce`, 2026-07-28

### nix-index

- Name: nix-index
- Licence: BSD-3-Clause
- Licence text: [nix-index.txt](nix-index.txt)
- Credit: Benno Fünfstück and the nix-index contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/nix-community/nix-index.git>, revision `6b5092fcffae5c5fe2d001afddad4f535355df63`, 2026-07-02

### nix-ld

- Name: nix-ld
- Licence: MIT
- Licence text: [nix-ld.txt](nix-ld.txt)
- Credit: Jörg Thalheim, Zhaofeng Li and the nix-ld contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/nix-community/nix-ld.git>, revision `af1a6c38d6a9889f7acfd14cece8ea1834ee8035`, 2026-10-28

### nix-manual

- Name: Nix Reference Manual
- Licence: LGPL-2.1-or-later
- Licence text: [nix-manual.txt](nix-manual.txt)
- Credit: Eelco Dolstra and the Nix contributors
- Changed: Converted from the HTML of the built manual to Markdown, front matter added, links adjusted. Quotes, dashes and dots are as upstream typed them, not as the HTML renderer shows them. Lists of named entries (settings, options, built-ins, glossary terms, environment variables) are headings with their text below, when nothing but a note follows the list in its section; that note stays below the last entry, under a line. Pages written like a manual page have their headings one level lower, under the title. A page that is only a title has the list of the pages below it, from the sidebar of the manual. Tables with code blocks in their cells are lists. Lists of contents that only repeat the headings are left out, the picture is a link, and mathematics is between $ signs. The text itself is unchanged.
- Copied from: <https://github.com/NixOS/nix.git>, revision `4c9c2490ff10c6fc30f9675273af989569cf37da`, 2026-11-09

### nix-pills

- Name: Nix Pills
- Licence: CC-BY-SA-4.0
- Licence text: [nix-pills.txt](nix-pills.txt)
- Credit: Luca Bruno (Lethalman); ported to the current format by Graham Christensen and other contributors
- Changed: Converted from mdBook Markdown to plain Markdown, front matter added, links adjusted. Boxes written as HTML are quotes, and terminal output written as HTML is a code block, without the bold it had in some places. The text itself is unchanged.
- Copied from: <https://github.com/NixOS/nix-pills.git>, revision `4df971884fa974c49b944ba648f2e48a82404c84`, 2026-05-28

### nix-rfcs

- Name: Nix RFCs
- Licence: CC-BY-SA-4.0
- Licence text: [nix-rfcs.txt](nix-rfcs.txt)
- Credit: The authors of each RFC, named at its start, and the NixOS/rfcs contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged. The header of an RFC (feature, start date, pull request, shepherds) is shown as a block of YAML, and the title of its page is made from the number and the feature.
- Copied from: <https://github.com/NixOS/rfcs.git>, revision `32c871cae67fec997c9af2bf15f4a9e41d885109`, 2026-06-05

### nixos-and-flakes-book

- Name: NixOS & Flakes Book
- Licence: CC-BY-SA-4.0
- Licence text: [nixos-and-flakes-book.txt](nixos-and-flakes-book.txt)
- Credit: Ryan Yin and the contributors of the NixOS & Flakes Book
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/ryan4yin/nixos-and-flakes-book.git>, revision `d15250a1fbe298087fd73eb748afc28773201d04`, 2026-11-01

### nixos-anywhere

- Name: nixos-anywhere
- Licence: MIT
- Licence text: [nixos-anywhere.txt](nixos-anywhere.txt)
- Credit: Numtide and the nixos-anywhere contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/nix-community/nixos-anywhere.git>, revision `1216c610c2fe8e301d41bf6867b63d6ed1f96e4d`, 2026-12-30

### nixos-hardware

- Name: nixos-hardware
- Licence: CC0-1.0
- Licence text: [nixos-hardware.txt](nixos-hardware.txt)
- Credit: The nixos-hardware contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged. The device notes that upstream wrote as MediaWiki text (README.wiki) are converted with pandoc; Markdown code marks and lists in them are read as code and lists, and three of these notes that have no name of their own are named after their device in the list of profiles.
- Copied from: <https://github.com/NixOS/nixos-hardware.git>, revision `d53962be76d4a0852b24401eb6c65904cfb3b7fb`, 2026-12-29

### nixos-manual

- Name: NixOS Manual
- Licence: MIT
- Licence text: [nixos-manual.txt](nixos-manual.txt)
- Credit: Eelco Dolstra and the Nixpkgs/NixOS contributors
- Changed: Converted from the Nixpkgs dialect of Markdown to plain Markdown, one page per chapter or section: include blocks, anchors, notes, examples, roles, definition lists and links by id worked out, front matter added; a page that only introduces a part or chapter got a list of the pages under it (Contents); links to files of Nixpkgs point to the pinned commit, links to NixOS options to the pages of nixos-options in this library. The text itself is unchanged.
- Copied from: <https://github.com/NixOS/nixpkgs.git>, revision `2b3e32f383b898dd2d63f0133062d3f176925674`, 2026-12-29

### nixos-options

- Name: NixOS options
- Licence: MIT
- Licence text: [nixos-options.txt](nixos-options.txt)
- Credit: Eelco Dolstra and the Nixpkgs/NixOS contributors
- Changed: Made from options.json, built from the pinned Nixpkgs commit with nixos/release.nix: one page for each group of options, descriptions converted from the Markdown of nixos-render-docs to plain Markdown, links between options added; the text itself is unchanged.
- Copied from: <https://github.com/NixOS/nixpkgs.git>, revision `2b3e32f383b898dd2d63f0133062d3f176925674`, 2026-12-29

### nixos-release-notes

- Name: NixOS Release Notes
- Licence: MIT
- Licence text: [nixos-release-notes.txt](nixos-release-notes.txt)
- Credit: Eelco Dolstra and the Nixpkgs/NixOS contributors
- Changed: Converted from the Nixpkgs dialect of Markdown to plain Markdown, one page per chapter or section: include blocks, anchors, notes, examples, roles, definition lists and links by id worked out, front matter added; a page that only introduces a part or chapter got a list of the pages under it (Contents); links to files of Nixpkgs point to the pinned commit, links to NixOS options to the pages of nixos-options in this library. The text itself is unchanged.
- Copied from: <https://github.com/NixOS/nixpkgs.git>, revision `2b3e32f383b898dd2d63f0133062d3f176925674`, 2026-12-29

### nixos-wiki

- Name: NixOS Wiki
- Licence: MIT
- Licence text: [nixos-wiki.txt](nixos-wiki.txt)
- Credit: NixOS Wiki contributors; copyright NixOS Foundation and contributors. The record of who wrote a page is its history on the wiki: the page's url with ?action=history behind it.
- Changed: Converted from MediaWiki markup to Markdown and front matter added. Templates are worked out and links adjusted. Left out: navigation, translation marks, headings with nothing under them, and pictures (a picture leaves a link to its file on the wiki; an icon or a logo leaves nothing). Numbered steps that the wiki starts again at 1 after a code block are numbered on. The words themselves are unchanged.
- Copied from: <https://wiki.nixos.org/wikidump.xml.zst>, revision `oldid-36145`, 2026-12-29

### nixos-wsl

- Name: NixOS-WSL
- Licence: Apache-2.0
- Licence text: [nixos-wsl.txt](nixos-wsl.txt)
- Credit: The NixOS-WSL contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/nix-community/NixOS-WSL.git>, revision `bd3c54998610e86ff6531b879fb8d70b6cfda271`, 2026-12-06

### nixpkgs-lib

- Name: Nixpkgs Library Functions
- Licence: MIT
- Licence text: [nixpkgs-lib.txt](nixpkgs-lib.txt)
- Credit: Eelco Dolstra and the Nixpkgs/NixOS contributors
- Changed: Converted from the Nixpkgs dialect of Markdown to plain Markdown, one page per chapter or section: include blocks, anchors, notes, examples, roles, definition lists and links by id worked out, front matter added; a page that only introduces a part or chapter got a list of the pages under it (Contents); links to files of Nixpkgs point to the pinned commit, links to NixOS options to the pages of nixos-options in this library. The title of a set is written as lib.<set>, where the official manual has the bare name. The text itself is unchanged.
- Copied from: <https://github.com/NixOS/nixpkgs.git>, revision `2b3e32f383b898dd2d63f0133062d3f176925674`, 2026-12-29

### nixpkgs-manual

- Name: Nixpkgs Manual
- Licence: MIT
- Licence text: [nixpkgs-manual.txt](nixpkgs-manual.txt)
- Credit: Eelco Dolstra and the Nixpkgs/NixOS contributors
- Changed: Converted from the Nixpkgs dialect of Markdown to plain Markdown, one page per chapter or section: include blocks, anchors, notes, examples, roles, definition lists and links by id worked out, front matter added; a page that only introduces a part or chapter got a list of the pages under it (Contents); links to files of Nixpkgs point to the pinned commit, links to NixOS options to the pages of nixos-options in this library. The text itself is unchanged.
- Copied from: <https://github.com/NixOS/nixpkgs.git>, revision `2b3e32f383b898dd2d63f0133062d3f176925674`, 2026-12-29

### nixpkgs-packages

- Name: Nixpkgs packages
- Licence: MIT
- Licence text: [nixpkgs-packages.txt](nixpkgs-packages.txt)
- Credit: Eelco Dolstra and the Nixpkgs/NixOS contributors
- Changed: Made from the packages.json that upstream builds for its channel: one table row for each package with its name, version, description, homepage, licence, flags and main program; the other fields, such as maintainers and platforms, are left out.
- Copied from: <https://github.com/NixOS/nixpkgs.git>, revision `2b3e32f383b898dd2d63f0133062d3f176925674`, 2026-12-29

### nixvim

- Name: Nixvim
- Licence: MIT
- Licence text: [nixvim.txt](nixvim.txt)
- Credit: The Nixvim contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/nix-community/nixvim.git>, revision `f77d715be35f67f1d79eedda0fc65adb8951a9d2`, 2026-12-27

### sops-nix

- Name: sops-nix
- Licence: MIT
- Licence text: [sops-nix.txt](sops-nix.txt)
- Credit: Jörg Thalheim and the sops-nix contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged. The titles of the five steps of the usage example, which are collapsed sections upstream, are headings here.
- Copied from: <https://github.com/Mic92/sops-nix.git>, revision `031cadb3ecf121a36c6808fd920bc7475e4215e7`, 2026-12-08

### stylix

- Name: Stylix
- Licence: MIT
- Licence text: [stylix.txt](stylix.txt)
- Credit: Daniel Thwaites and the Stylix contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/nix-community/stylix.git>, revision `2968f1adbf953d522a5eb2b2c463b887a8c048de`, 2026-12-28

### systemd-docs

- Name: systemd.io
- Licence: LGPL-2.1-or-later
- Licence text: [systemd-docs.txt](systemd-docs.txt)
- Credit: The systemd project and its contributors
- Changed: Front matter replaced, links between the documents adjusted, HTML and the template code of the site worked out, pictures replaced by links. Every page starts with its title as its only top heading: where a document has several top headings, the further ones are one level lower, or all of them are, under the title that the site lists the document with. The text itself is unchanged.
- Copied from: <https://github.com/systemd/systemd.git>, revision `63511d7283d7d0e2a2fc28075481afaf1a7be8f5`, 2026-11-04
- Licence per page: LGPL-2.1-or-later on 94 pages; LGPL-2.1-or-later AND MIT-0 on 1 page

### systemd-man

- Name: systemd manual pages
- Licence: LGPL-2.1-or-later AND MIT-0
- Licence text: [systemd-man.txt](systemd-man.txt)
- Credit: The systemd project and its contributors
- Changed: Converted from DocBook to Markdown: the snippets and example files that a page includes are worked in, the values that the build fills in are upstream's defaults, references between manual pages are links, and the name of every option and directive is a heading. Front matter added. The text itself is unchanged.
- Copied from: <https://github.com/systemd/systemd.git>, revision `63511d7283d7d0e2a2fc28075481afaf1a7be8f5`, 2026-11-04
- Licence per page: LGPL-2.1-or-later on 757 pages; LGPL-2.1-or-later AND MIT-0 on 27 pages

### uwsm

- Name: UWSM
- Licence: MIT
- Licence text: [uwsm.txt](uwsm.txt)
- Credit: Vladimir-csp and the uwsm contributors
- Changed: Converted to plain Markdown: front matter added; notes, tabs, collapsed sections and tables that were written in HTML or in the syntax of a site generator are written as Markdown; pictures, badges, menus and tables of contents are removed, and a picture with a description, or one that is what a table cell holds, is kept as a link to it; links are adjusted. The text itself is unchanged.
- Copied from: <https://github.com/Vladimir-csp/uwsm.git>, revision `05da94b3da620ebd41432eba5eac6c81354e30fa`, 2026-11-09
