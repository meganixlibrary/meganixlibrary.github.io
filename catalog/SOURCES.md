# The sources

12,129 pages from 41 sources, 89.7 MB of Markdown.

The library describes NixOS 26.11, with Nixpkgs at commit `2b3e32f383b898dd2d63f0133062d3f176925674`, Home Manager at `release-26.11`. The pins are in `tools/pins.json`.

- Each source is one folder in `docs/`. The link in the first column goes to the list of its pages.
- Kind is what the source is about. "By its project" is yes when the text is written by the project it describes, such as the NixOS manual, and no when others wrote it, such as the ArchWiki or a book by one author.
- Revision is the commit or version of upstream that was copied, and date is the date of that revision.
- The same for a program: [sources.json](sources.json). One entry per source, as the collector wrote it: `catalog/sources/<source>.json`.

## Overview

| Source | Name | Kind | By its project | Pages | Size | Licence | Revision | Date |
|---|---|---|---|---:|---:|---|---|---|
| [`nixos-manual`](pages/nixos-manual.md) | NixOS Manual | nixos | yes | 226 | 806 kB | MIT | `2b3e32f383b8` | 2026-12-29 |
| [`nixos-release-notes`](pages/nixos-release-notes.md) | NixOS Release Notes | nixos | yes | 64 | 1.0 MB | MIT | `2b3e32f383b8` | 2026-12-29 |
| [`nixpkgs-manual`](pages/nixpkgs-manual.md) | Nixpkgs Manual | nixos | yes | 221 | 1.4 MB | MIT | `2b3e32f383b8` | 2026-12-29 |
| [`nixos-options`](pages/nixos-options.md) | NixOS options | reference | yes | 2,072 | 12.3 MB | MIT | `2b3e32f383b8` | 2026-12-29 |
| [`nixpkgs-lib`](pages/nixpkgs-lib.md) | Nixpkgs Library Functions | reference | yes | 21 | 349 kB | MIT | `2b3e32f383b8` | 2026-12-29 |
| [`nixpkgs-packages`](pages/nixpkgs-packages.md) | Nixpkgs packages | reference | yes | 666 | 22.3 MB | MIT | `2b3e32f383b8` | 2026-12-29 |
| [`nix-dev`](pages/nix-dev.md) | nix.dev | nix | yes | 54 | 370 kB | CC-BY-SA-4.0 | `9ad7442bd604` | 2026-12-29 |
| [`nix-manual`](pages/nix-manual.md) | Nix Reference Manual | nix | yes | 598 | 2.6 MB | LGPL-2.1-or-later | `4c9c2490ff10` | 2026-11-09 |
| [`nix-pills`](pages/nix-pills.md) | Nix Pills | nix | yes | 21 | 189 kB | CC-BY-SA-4.0 | `4df971884fa9` | 2026-05-28 |
| [`nix-rfcs`](pages/nix-rfcs.md) | Nix RFCs | nix | yes | 45 | 469 kB | CC-BY-SA-4.0 | `32c871cae67f` | 2026-06-05 |
| [`home-manager-manual`](pages/home-manager-manual.md) | Home Manager manual | home-manager | yes | 59 | 215 kB | MIT | `aa0a6b14241f` | 2026-12-29 |
| [`home-manager-options`](pages/home-manager-options.md) | Home Manager options | home-manager | yes | 657 | 2.8 MB | MIT | `aa0a6b14241f` | 2026-12-29 |
| [`arch-wiki`](pages/arch-wiki.md) | ArchWiki | wiki | no | 2,823 | 23.9 MB | GFDL-1.3-or-later | `20261101-1` | 2026-11-01 |
| [`nixos-wiki`](pages/nixos-wiki.md) | NixOS Wiki | wiki | yes | 947 | 4.4 MB | MIT | `oldid-36145` | 2026-12-29 |
| [`agenix`](pages/agenix.md) | agenix | ecosystem | yes | 17 | 29 kB | CC0-1.0 | `60b6a60f2503` | 2026-11-27 |
| [`awesome-nix`](pages/awesome-nix.md) | Awesome Nix | ecosystem | no | 1 | 27 kB | CC0-1.0 | `ecbb552376ae` | 2026-07-23 |
| [`deploy-rs`](pages/deploy-rs.md) | deploy-rs | ecosystem | yes | 1 | 13 kB | MPL-2.0 | `0ce0cab976b2` | 2026-12-23 |
| [`disko`](pages/disko.md) | disko | ecosystem | yes | 10 | 52 kB | MIT | `2e99380b326b` | 2026-12-22 |
| [`flake-parts`](pages/flake-parts.md) | flake-parts | ecosystem | yes | 2 | 9 kB | MIT | `63bf28d1422c` | 2026-12-01 |
| [`impermanence`](pages/impermanence.md) | impermanence | ecosystem | yes | 1 | 15 kB | MIT | `2d2055b71d42` | 2026-12-18 |
| [`lanzaboote`](pages/lanzaboote.md) | Lanzaboote | ecosystem | yes | 16 | 43 kB | GPL-3.0-only | `c2b00e2b0e7f` | 2026-12-30 |
| [`nh`](pages/nh.md) | nh | ecosystem | yes | 2 | 32 kB | EUPL-1.2 | `69abbc2cd446` | 2026-11-28 |
| [`nix-direnv`](pages/nix-direnv.md) | nix-direnv | ecosystem | yes | 1 | 10 kB | MIT | `7a8340f74786` | 2026-07-28 |
| [`nix-index`](pages/nix-index.md) | nix-index | ecosystem | yes | 1 | 5 kB | BSD-3-Clause | `6b5092fcffae` | 2026-07-02 |
| [`nix-ld`](pages/nix-ld.md) | nix-ld | ecosystem | yes | 1 | 9 kB | MIT | `af1a6c38d6a9` | 2026-10-28 |
| [`nixos-and-flakes-book`](pages/nixos-and-flakes-book.md) | NixOS & Flakes Book | ecosystem | no | 44 | 276 kB | CC-BY-SA-4.0 | `d15250a1fbe2` | 2026-11-01 |
| [`nixos-anywhere`](pages/nixos-anywhere.md) | nixos-anywhere | ecosystem | yes | 20 | 85 kB | MIT | `1216c610c2fe` | 2026-12-30 |
| [`nixos-hardware`](pages/nixos-hardware.md) | nixos-hardware | ecosystem | yes | 160 | 394 kB | CC0-1.0 | `d53962be76d4` | 2026-12-29 |
| [`nixos-wsl`](pages/nixos-wsl.md) | NixOS-WSL | ecosystem | yes | 10 | 13 kB | Apache-2.0 | `bd3c54998610` | 2026-12-06 |
| [`nixvim`](pages/nixvim.md) | Nixvim | ecosystem | yes | 8 | 39 kB | MIT | `f77d715be35f` | 2026-12-27 |
| [`sops-nix`](pages/sops-nix.md) | sops-nix | ecosystem | yes | 1 | 43 kB | MIT | `031cadb3ecf1` | 2026-12-08 |
| [`stylix`](pages/stylix.md) | Stylix | ecosystem | yes | 4 | 19 kB | MIT | `2968f1adbf95` | 2026-12-28 |
| [`hyprland-wiki`](pages/hyprland-wiki.md) | Hyprland Wiki | desktop | yes | 120 | 497 kB | BSD-3-Clause | `d8e780c65dbb` | 2026-10-28 |
| [`niri`](pages/niri.md) | niri | desktop | yes | 44 | 299 kB | GPL-3.0-or-later | `8ed0da44d974` | 2026-04-25 |
| [`uwsm`](pages/uwsm.md) | UWSM | desktop | yes | 1 | 47 kB | MIT | `05da94b3da62` | 2026-11-09 |
| [`btrfs-docs`](pages/btrfs-docs.md) | Btrfs documentation | linux | yes | 113 | 877 kB | GPL-2.0-only | `afdc3a65e33f` | 2026-10-23 |
| [`cryptsetup`](pages/cryptsetup.md) | cryptsetup manual pages and FAQ | linux | yes | 45 | 423 kB | GPL-2.0-or-later AND CC-BY-SA-4.0 | `f1dbcce19071` | 2026-09-07 |
| [`flatpak-docs`](pages/flatpak-docs.md) | Flatpak documentation | linux | yes | 34 | 242 kB | CC-BY-4.0 | `5a6b0c1df092` | 2026-12-01 |
| [`linux-kernel-docs`](pages/linux-kernel-docs.md) | Linux kernel documentation | linux | yes | 2,119 | 6.8 MB | GPL-2.0-only | `7d0a66e4bb90` | 2025-11-30 |
| [`systemd-docs`](pages/systemd-docs.md) | systemd.io | linux | yes | 95 | 950 kB | LGPL-2.1-or-later | `63511d7283d7` | 2026-11-04 |
| [`systemd-man`](pages/systemd-man.md) | systemd manual pages | linux | yes | 784 | 5.3 MB | LGPL-2.1-or-later AND MIT-0 | `63511d7283d7` | 2026-11-04 |

## NixOS and Nixpkgs: manuals and release notes

Kind `nixos`.

### nixos-manual

**NixOS Manual.** The NixOS manual of release 26.11: installing, configuring and administering NixOS, the chapters on single services and programs that live beside their modules, and how to write modules and tests.

- Pages: 226 in `docs/nixos-manual/`, 806 kB. List: [pages/nixos-manual.md](pages/nixos-manual.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/nixos-manual.txt](../LICENSES/nixos-manual.txt).
- Upstream: <https://github.com/NixOS/nixpkgs.git>, revision `2b3e32f383b898dd2d63f0133062d3f176925674`, 2026-12-29.
- To read it upstream: <https://nixos.org/manual/nixos/stable/>.

### nixos-release-notes

**NixOS Release Notes.** The release notes of every NixOS release up to 26.11, one page per release: highlights, new modules, what breaks when upgrading and other changes.

- Pages: 64 in `docs/nixos-release-notes/`, 1.0 MB. List: [pages/nixos-release-notes.md](pages/nixos-release-notes.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/nixos-release-notes.txt](../LICENSES/nixos-release-notes.txt).
- Upstream: <https://github.com/NixOS/nixpkgs.git>, revision `2b3e32f383b898dd2d63f0133062d3f176925674`, 2026-12-29.
- To read it upstream: <https://nixos.org/manual/nixos/stable/release-notes>.

### nixpkgs-manual

**Nixpkgs Manual.** The Nixpkgs manual of release 26.11: the standard environment, build helpers, fetchers, hooks, languages and frameworks, overrides, overlays, contributing, and the release notes of Nixpkgs.

- Pages: 221 in `docs/nixpkgs-manual/`, 1.4 MB. List: [pages/nixpkgs-manual.md](pages/nixpkgs-manual.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/nixpkgs-manual.txt](../LICENSES/nixpkgs-manual.txt).
- Upstream: <https://github.com/NixOS/nixpkgs.git>, revision `2b3e32f383b898dd2d63f0133062d3f176925674`, 2026-12-29.
- To read it upstream: <https://nixos.org/manual/nixpkgs/stable/>.

## Reference: options, packages, library functions

Kind `reference`.

### nixos-options

**NixOS options.** Every option of NixOS 26.11 with its description, type, default, example and the file that declares it.

- Pages: 2,072 in `docs/nixos-options/`, 12.3 MB. List: [pages/nixos-options.md](pages/nixos-options.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/nixos-options.txt](../LICENSES/nixos-options.txt).
- Upstream: <https://github.com/NixOS/nixpkgs.git>, revision `2b3e32f383b898dd2d63f0133062d3f176925674`, 2026-12-29.
- To read it upstream: <https://search.nixos.org/options?channel=26.11>.

### nixpkgs-lib

**Nixpkgs Library Functions.** The reference of the Nixpkgs library (lib.strings, lib.attrsets, lib.lists and the others) of release 26.11, made from the doc comments in lib/: a page per set, a heading per function with its type, arguments and examples.

- Pages: 21 in `docs/nixpkgs-lib/`, 349 kB. List: [pages/nixpkgs-lib.md](pages/nixpkgs-lib.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/nixpkgs-lib.txt](../LICENSES/nixpkgs-lib.txt).
- Upstream: <https://github.com/NixOS/nixpkgs.git>, revision `2b3e32f383b898dd2d63f0133062d3f176925674`, 2026-12-29.
- To read it upstream: <https://nixos.org/manual/nixpkgs/stable/#sec-functions-library>.

### nixpkgs-packages

**Nixpkgs packages.** Every package of Nixpkgs for NixOS 26.11: attribute name, version, description, homepage, licence, flags and main program, in tables made for searching.

- Pages: 666 in `docs/nixpkgs-packages/`, 22.3 MB. List: [pages/nixpkgs-packages.md](pages/nixpkgs-packages.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/nixpkgs-packages.txt](../LICENSES/nixpkgs-packages.txt).
- Upstream: <https://github.com/NixOS/nixpkgs.git>, revision `2b3e32f383b898dd2d63f0133062d3f176925674`, 2026-12-29.
- To read it upstream: <https://search.nixos.org/packages?channel=26.11>.

## Nix: the package manager and its language

Kind `nix`.

### nix-dev

**nix.dev.** The official Nix documentation site: tutorials (first steps, the Nix language, packaging, the module system, NixOS), guides and recipes, concepts, a glossary and how to contribute.

- Pages: 54 in `docs/nix-dev/`, 370 kB. List: [pages/nix-dev.md](pages/nix-dev.md).
- By its project: yes.
- Licence: CC-BY-SA-4.0. Text: [LICENSES/nix-dev.txt](../LICENSES/nix-dev.txt).
- Upstream: <https://github.com/NixOS/nix.dev.git>, revision `9ad7442bd6040115267fbb9a72263608699aa14f`, 2026-12-29.
- To read it upstream: <https://nix.dev/>.

### nix-manual

**Nix Reference Manual.** The reference manual of Nix 2.35.6, the Nix of NixOS 26.11: every command, the settings of nix.conf, the Nix language and its built-ins, the store, formats and protocols, and the release notes.

- Pages: 598 in `docs/nix-manual/`, 2.6 MB. List: [pages/nix-manual.md](pages/nix-manual.md).
- By its project: yes.
- Licence: LGPL-2.1-or-later. Text: [LICENSES/nix-manual.txt](../LICENSES/nix-manual.txt).
- Upstream: <https://github.com/NixOS/nix.git>, revision `4c9c2490ff10c6fc30f9675273af989569cf37da`, 2026-11-09.
- To read it upstream: <https://nix.dev/manual/nix/2.35/>.

### nix-pills

**Nix Pills.** A tutorial in 20 short chapters that builds up Nix from the ground: the store, the language, derivations by hand, generic builders, callPackage, overrides, search paths and the standard environment of Nixpkgs.

- Pages: 21 in `docs/nix-pills/`, 189 kB. List: [pages/nix-pills.md](pages/nix-pills.md).
- By its project: yes.
- Licence: CC-BY-SA-4.0. Text: [LICENSES/nix-pills.txt](../LICENSES/nix-pills.txt).
- Upstream: <https://github.com/NixOS/nix-pills.git>, revision `4df971884fa974c49b944ba648f2e48a82404c84`, 2026-05-28.
- To read it upstream: <https://nixos.org/guides/nix-pills/>.

### nix-rfcs

**Nix RFCs.** The accepted RFCs of the Nix community, and how the RFC process works: flakes-era design decisions on Nix, Nixpkgs and NixOS, such as content-addressed paths, by-name packages, formatting, release schedules, bootspec.

- Pages: 45 in `docs/nix-rfcs/`, 469 kB. List: [pages/nix-rfcs.md](pages/nix-rfcs.md).
- By its project: yes.
- Licence: CC-BY-SA-4.0. Text: [LICENSES/nix-rfcs.txt](../LICENSES/nix-rfcs.txt).
- Upstream: <https://github.com/NixOS/rfcs.git>, revision `32c871cae67fec997c9af2bf15f4a9e41d885109`, 2026-06-05.
- To read it upstream: <https://github.com/NixOS/rfcs>.

## Home Manager

Kind `home-manager`.

### home-manager-manual

**Home Manager manual.** The Home Manager manual: installing, using, Nix flakes, writing modules, contributing, FAQ, and the release notes of every release.

- Pages: 59 in `docs/home-manager-manual/`, 215 kB. List: [pages/home-manager-manual.md](pages/home-manager-manual.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/home-manager-manual.txt](../LICENSES/home-manager-manual.txt).
- Upstream: <https://github.com/nix-community/home-manager.git>, revision `aa0a6b14241f00d344e1a56a9992a61be71b335a`, 2026-12-29.
- To read it upstream: <https://nix-community.github.io/home-manager/>.

### home-manager-options

**Home Manager options.** Every option of Home Manager 26.11 and of its NixOS module, with its description, type, default, example and the file that declares it.

- Pages: 657 in `docs/home-manager-options/`, 2.8 MB. List: [pages/home-manager-options.md](pages/home-manager-options.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/home-manager-options.txt](../LICENSES/home-manager-options.txt).
- Upstream: <https://github.com/nix-community/home-manager.git>, revision `aa0a6b14241f00d344e1a56a9992a61be71b335a`, 2026-12-29.
- To read it upstream: <https://nix-community.github.io/home-manager/options/home-manager/index.html>.

## Wikis

Kind `wiki`.

### arch-wiki

**ArchWiki.** The English pages of the wiki of Arch Linux: hardware, laptops, drivers, kernel, boot, file systems, desktops, sound, networks, applications and system administration on Linux. Not written for NixOS: its install commands and packaging advice don't apply there.

- Pages: 2,823 in `docs/arch-wiki/`, 23.9 MB. List: [pages/arch-wiki.md](pages/arch-wiki.md).
- By its project: no.
- Licence: GFDL-1.3-or-later. Text: [LICENSES/arch-wiki.txt](../LICENSES/arch-wiki.txt).
- Upstream: <https://archlinux.org/packages/extra/any/arch-wiki-docs/>, revision `20261101-1`, 2026-11-01.
- To read it upstream: <https://wiki.archlinux.org>.

### nixos-wiki

**NixOS Wiki.** The official NixOS wiki: guides by the community for Nix, Nixpkgs and NixOS, about installing, hardware, desktops, programs, programming languages, servers and what to do when something fails.

- Pages: 947 in `docs/nixos-wiki/`, 4.4 MB. List: [pages/nixos-wiki.md](pages/nixos-wiki.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/nixos-wiki.txt](../LICENSES/nixos-wiki.txt).
- Upstream: <https://wiki.nixos.org/wikidump.xml.zst>, revision `oldid-36145`, 2026-12-29.
- To read it upstream: <https://wiki.nixos.org/>.

## Community projects around NixOS

Kind `ecosystem`.

### agenix

**agenix.** Secrets for NixOS and Home Manager, encrypted with age and SSH keys: installation, tutorial, module and command reference, rekeying, threat model.

- Pages: 17 in `docs/agenix/`, 29 kB. List: [pages/agenix.md](pages/agenix.md).
- By its project: yes.
- Licence: CC0-1.0. Text: [LICENSES/agenix.txt](../LICENSES/agenix.txt).
- Upstream: <https://github.com/ryantm/agenix.git>, revision `60b6a60f2503f93d131b74c2f7f8600dc6ffbb28`, 2026-11-27.
- To read it upstream: <https://ryantm.github.io/agenix/>.

### awesome-nix

**Awesome Nix.** A curated list of the best Nix resources, each with a link and one line: learning material, tools for the command line, development, deployment, desktop, NixOS modules, overlays, programming languages.

- Pages: 1 in `docs/awesome-nix/`, 27 kB. List: [pages/awesome-nix.md](pages/awesome-nix.md).
- By its project: no.
- Licence: CC0-1.0. Text: [LICENSES/awesome-nix.txt](../LICENSES/awesome-nix.txt).
- Upstream: <https://github.com/nix-community/awesome-nix.git>, revision `ecbb552376aef2bcf1614c0879dcd4268f59da6b`, 2026-07-23.
- To read it upstream: <https://github.com/nix-community/awesome-nix>.

### deploy-rs

**deploy-rs.** deploy-rs, a tool that deploys NixOS systems and other Nix profiles from a flake to remote machines over SSH, with automatic rollback (magic rollback): usage, the deploy output of a flake, options per node and profile.

- Pages: 1 in `docs/deploy-rs/`, 13 kB. List: [pages/deploy-rs.md](pages/deploy-rs.md).
- By its project: yes.
- Licence: MPL-2.0. Text: [LICENSES/deploy-rs.txt](../LICENSES/deploy-rs.txt).
- Upstream: <https://github.com/serokell/deploy-rs.git>, revision `0ce0cab976b2b9fad4ebbe21d366300830f4a67a`, 2026-12-23.
- To read it upstream: <https://github.com/serokell/deploy-rs>.

### disko

**disko.** Declarative disk partitioning and formatting with Nix: quickstart, how-to guides, disko-install, disk images, reference and upgrade guide.

- Pages: 10 in `docs/disko/`, 52 kB. List: [pages/disko.md](pages/disko.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/disko.txt](../LICENSES/disko.txt).
- Upstream: <https://github.com/nix-community/disko.git>, revision `2e99380b326b8007a24c3ab27551a9de8c652e1c`, 2026-12-22.
- To read it upstream: <https://github.com/nix-community/disko>.

### flake-parts

**flake-parts.** The module system for flakes: what flake-parts is, how to start with it, and its changelog. The guides and the list of options are only on flake.parts.

- Pages: 2 in `docs/flake-parts/`, 9 kB. List: [pages/flake-parts.md](pages/flake-parts.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/flake-parts.txt](../LICENSES/flake-parts.txt).
- Upstream: <https://github.com/hercules-ci/flake-parts.git>, revision `63bf28d1422cb81de4e64a29cb4c7b92ca5d97fc`, 2026-12-01.
- To read it upstream: <https://flake.parts>.

### impermanence

**impermanence.** NixOS and Home Manager modules for a root file system that is wiped at every boot: how to set it up (tmpfs, Btrfs) and how to say what stays.

- Pages: 1 in `docs/impermanence/`, 15 kB. List: [pages/impermanence.md](pages/impermanence.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/impermanence.txt](../LICENSES/impermanence.txt).
- Upstream: <https://github.com/nix-community/impermanence.git>, revision `2d2055b71d42671d37737ca52deb45851d4ed51b`, 2026-12-18.
- To read it upstream: <https://github.com/nix-community/impermanence>.

### lanzaboote

**Lanzaboote.** Secure Boot for NixOS: preparing the system, creating and enrolling keys, measured boot with the TPM, dual boot with Windows and BitLocker, troubleshooting, changelog.

- Pages: 16 in `docs/lanzaboote/`, 43 kB. List: [pages/lanzaboote.md](pages/lanzaboote.md).
- By its project: yes.
- Licence: GPL-3.0-only. Text: [LICENSES/lanzaboote.txt](../LICENSES/lanzaboote.txt).
- Upstream: <https://github.com/nix-community/lanzaboote.git>, revision `c2b00e2b0e7f3d2610bafd780fe7adbb04b0b5ef`, 2026-12-30.
- To read it upstream: <https://nix-community.github.io/lanzaboote/>.

### nh

**nh.** nh, a command that wraps nixos-rebuild, home-manager and darwin-rebuild with build diffs and confirmation, plus search and garbage collection: usage, configuration, remote builds. Describes version 4.5.2, the one in NixOS 26.11.

- Pages: 2 in `docs/nh/`, 32 kB. List: [pages/nh.md](pages/nh.md).
- By its project: yes.
- Licence: EUPL-1.2. Text: [LICENSES/nh.txt](../LICENSES/nh.txt).
- Upstream: <https://github.com/nix-community/nh.git>, revision `69abbc2cd44609b649fbf00d6c387f4f7fc56c94`, 2026-11-28.
- To read it upstream: <https://github.com/nix-community/nh>.

### nix-direnv

**nix-direnv.** direnv with Nix: development shells that load when you enter a folder, are cached and are safe from garbage collection. Installation on NixOS and Home Manager, use with flakes, options. Describes version 3.2.0, the one in NixOS 26.11.

- Pages: 1 in `docs/nix-direnv/`, 10 kB. List: [pages/nix-direnv.md](pages/nix-direnv.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/nix-direnv.txt](../LICENSES/nix-direnv.txt).
- Upstream: <https://github.com/nix-community/nix-direnv.git>, revision `7a8340f7478661c9a28b9014d0575a171f49dbce`, 2026-07-28.
- To read it upstream: <https://github.com/nix-community/nix-direnv>.

### nix-index

**nix-index.** nix-index and nix-locate: find which Nixpkgs package has a file, and a command-not-found replacement for the shell. Describes version 0.1.11, the one in NixOS 26.11.

- Pages: 1 in `docs/nix-index/`, 5 kB. List: [pages/nix-index.md](pages/nix-index.md).
- By its project: yes.
- Licence: BSD-3-Clause. Text: [LICENSES/nix-index.txt](../LICENSES/nix-index.txt).
- Upstream: <https://github.com/nix-community/nix-index.git>, revision `6b5092fcffae5c5fe2d001afddad4f535355df63`, 2026-07-02.
- To read it upstream: <https://github.com/nix-community/nix-index>.

### nix-ld

**nix-ld.** Running unpatched programs on NixOS (downloaded binaries, editors' language servers, pip wheels): how nix-ld gives them a dynamic linker and libraries, installation, usage, FAQ. Describes version 2.0.7, the one in NixOS 26.11.

- Pages: 1 in `docs/nix-ld/`, 9 kB. List: [pages/nix-ld.md](pages/nix-ld.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/nix-ld.txt](../LICENSES/nix-ld.txt).
- Upstream: <https://github.com/nix-community/nix-ld.git>, revision `af1a6c38d6a9889f7acfd14cece8ea1834ee8035`, 2026-10-28.
- To read it upstream: <https://github.com/nix-community/nix-ld>.

### nixos-and-flakes-book

**NixOS & Flakes Book.** An unofficial, opinionated book for beginners: NixOS with flakes, Home Manager, the module system, Nixpkgs overrides and overlays, the Nix store and binary caches, development environments, best practices.

- Pages: 44 in `docs/nixos-and-flakes-book/`, 276 kB. List: [pages/nixos-and-flakes-book.md](pages/nixos-and-flakes-book.md).
- By its project: no.
- Licence: CC-BY-SA-4.0. Text: [LICENSES/nixos-and-flakes-book.txt](../LICENSES/nixos-and-flakes-book.txt).
- Upstream: <https://github.com/ryan4yin/nixos-and-flakes-book.git>, revision `d15250a1fbe298087fd73eb748afc28773201d04`, 2026-11-01.
- To read it upstream: <https://nixos-and-flakes.thiscute.world/>.

### nixos-anywhere

**nixos-anywhere.** Installing NixOS on a remote machine over SSH, with disko for the disks: quickstart, how-to guides (no operating system, secrets, IPv6, limited memory), command reference, Terraform modules.

- Pages: 20 in `docs/nixos-anywhere/`, 85 kB. List: [pages/nixos-anywhere.md](pages/nixos-anywhere.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/nixos-anywhere.txt](../LICENSES/nixos-anywhere.txt).
- Upstream: <https://github.com/nix-community/nixos-anywhere.git>, revision `1216c610c2fe8e301d41bf6867b63d6ed1f96e4d`, 2026-12-30.
- To read it upstream: <https://nix-community.github.io/nixos-anywhere/>.

### nixos-hardware

**nixos-hardware.** NixOS profiles for specific hardware: how to use them, the list of all profiles with their module names, and the notes that come with a device (laptops, boards, servers).

- Pages: 160 in `docs/nixos-hardware/`, 394 kB. List: [pages/nixos-hardware.md](pages/nixos-hardware.md).
- By its project: yes.
- Licence: CC0-1.0. Text: [LICENSES/nixos-hardware.txt](../LICENSES/nixos-hardware.txt).
- Upstream: <https://github.com/NixOS/nixos-hardware.git>, revision `d53962be76d4a0852b24401eb6c65904cfb3b7fb`, 2026-12-29.
- To read it upstream: <https://github.com/NixOS/nixos-hardware>.

### nixos-wsl

**NixOS-WSL.** NixOS on the Windows Subsystem for Linux: installation, design, building the tarball, VS Code remote, changing the user name, flakes, recovery shell. Taken from upstream's branch for NixOS 26.11.

- Pages: 10 in `docs/nixos-wsl/`, 13 kB. List: [pages/nixos-wsl.md](pages/nixos-wsl.md).
- By its project: yes.
- Licence: Apache-2.0. Text: [LICENSES/nixos-wsl.txt](../LICENSES/nixos-wsl.txt).
- Upstream: <https://github.com/nix-community/NixOS-WSL.git>, revision `bd3c54998610e86ff6531b879fb8d70b6cfda271`, 2026-12-06.
- To read it upstream: <https://nix-community.github.io/NixOS-WSL/>.

### nixvim

**Nixvim.** Neovim configured with Nix modules: installation on NixOS, Home Manager and standalone, lazy loading, configuration examples, FAQ. The list of options is only on the site. Taken from upstream's branch for NixOS 26.11.

- Pages: 8 in `docs/nixvim/`, 39 kB. List: [pages/nixvim.md](pages/nixvim.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/nixvim.txt](../LICENSES/nixvim.txt).
- Upstream: <https://github.com/nix-community/nixvim.git>, revision `f77d715be35f67f1d79eedda0fc65adb8951a9d2`, 2026-12-27.
- To read it upstream: <https://nix-community.github.io/nixvim/26.11/>.

### sops-nix

**sops-nix.** Secrets in a NixOS or Home Manager configuration, encrypted with sops (age, GPG, cloud keys): setup, key handling, permissions, templates, file formats.

- Pages: 1 in `docs/sops-nix/`, 43 kB. List: [pages/sops-nix.md](pages/sops-nix.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/sops-nix.txt](../LICENSES/sops-nix.txt).
- Upstream: <https://github.com/Mic92/sops-nix.git>, revision `031cadb3ecf121a36c6808fd920bc7475e4215e7`, 2026-12-08.
- To read it upstream: <https://github.com/Mic92/sops-nix>.

### stylix

**Stylix.** Theming for NixOS, Home Manager and nix-darwin from one colour scheme, wallpaper and set of fonts: installation, configuration, tips and tricks. Taken from upstream's branch for NixOS 26.11.

- Pages: 4 in `docs/stylix/`, 19 kB. List: [pages/stylix.md](pages/stylix.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/stylix.txt](../LICENSES/stylix.txt).
- Upstream: <https://github.com/nix-community/stylix.git>, revision `2968f1adbf953d522a5eb2b2c463b887a8c048de`, 2026-12-28.
- To read it upstream: <https://nix-community.github.io/stylix/>.

## Desktops

Kind `desktop`.

### hyprland-wiki

**Hyprland Wiki.** The Hyprland wiki as it was when Hyprland 0.57.0 came out (NixOS 26.11 has Hyprland 0.57.2): configuration, binds, dispatchers, window rules, monitors, layouts, the hypr* tools (hyprlock, hypridle, hyprpaper), plugins, Nix and NVIDIA.

- Pages: 120 in `docs/hyprland-wiki/`, 497 kB. List: [pages/hyprland-wiki.md](pages/hyprland-wiki.md).
- By its project: yes.
- Licence: BSD-3-Clause. Text: [LICENSES/hyprland-wiki.txt](../LICENSES/hyprland-wiki.txt).
- Upstream: <https://github.com/hyprwm/hyprland-wiki.git>, revision `d8e780c65dbb7b903b104b7739f3970d27c98b62`, 2026-10-28.
- To read it upstream: <https://wiki.hypr.land/0.57.0/>.

### niri

**niri.** The scrollable-tiling Wayland compositor niri: getting started, every section of the configuration (input, outputs, key bindings, layout, window rules, animations), IPC, screencasting, Xwayland, NVIDIA, FAQ. Describes version 26.04, the one in NixOS 26.11.

- Pages: 44 in `docs/niri/`, 299 kB. List: [pages/niri.md](pages/niri.md).
- By its project: yes.
- Licence: GPL-3.0-or-later. Text: [LICENSES/niri.txt](../LICENSES/niri.txt).
- Upstream: <https://github.com/niri-wm/niri.git>, revision `8ed0da44d974c32c6877d2f4630c314da0717ecb`, 2026-04-25.
- To read it upstream: <https://niri-wm.github.io/niri/>.

### uwsm

**UWSM.** Universal Wayland Session Manager: starting a Wayland compositor (Hyprland, Sway, niri, labwc) as a systemd user session, with environment handling, XDG autostart and applications as units. Describes version 0.27.2, the one in NixOS 26.11.

- Pages: 1 in `docs/uwsm/`, 47 kB. List: [pages/uwsm.md](pages/uwsm.md).
- By its project: yes.
- Licence: MIT. Text: [LICENSES/uwsm.txt](../LICENSES/uwsm.txt).
- Upstream: <https://github.com/Vladimir-csp/uwsm.git>, revision `05da94b3da620ebd41432eba5eac6c81354e30fa`, 2026-11-09.
- To read it upstream: <https://github.com/Vladimir-csp/uwsm>.

## Linux: kernel, systemd, file systems

Kind `linux`.

### btrfs-docs

**Btrfs documentation.** The documentation of Btrfs from btrfs-progs 7.3: the manual pages of btrfs, mkfs.btrfs and the other commands, mount options, and guides to subvolumes, snapshots, compression, scrub, balance, RAID profiles and send/receive.

- Pages: 113 in `docs/btrfs-docs/`, 877 kB. List: [pages/btrfs-docs.md](pages/btrfs-docs.md).
- By its project: yes.
- Licence: GPL-2.0-only. Text: [LICENSES/btrfs-docs.txt](../LICENSES/btrfs-docs.txt).
- Upstream: <https://github.com/kdave/btrfs-progs.git>, revision `afdc3a65e33f4d42f768ad50dca20c32e5ee1496`, 2026-10-23.
- To read it upstream: <https://btrfs.readthedocs.io/en/latest/>.

### cryptsetup

**cryptsetup manual pages and FAQ.** The manual pages of cryptsetup 2.8.8 (cryptsetup, its commands such as open, luksFormat, luksAddKey and reencrypt, integritysetup, veritysetup) and the cryptsetup FAQ about disk encryption with LUKS and dm-crypt: setup, common problems, security, backup and recovery.

- Pages: 45 in `docs/cryptsetup/`, 423 kB. List: [pages/cryptsetup.md](pages/cryptsetup.md).
- By its project: yes.
- Licence: GPL-2.0-or-later AND CC-BY-SA-4.0. Text: [LICENSES/cryptsetup.txt](../LICENSES/cryptsetup.txt).
- Upstream: <https://gitlab.com/cryptsetup/cryptsetup.git>, revision `f1dbcce190719c9e177e8fbaf3df0b908f87d920`, 2026-09-07.
- To read it upstream: <https://gitlab.com/cryptsetup/cryptsetup>.

### flatpak-docs

**Flatpak documentation.** The documentation of Flatpak for people who build and publish applications: basic concepts, using the flatpak command, building with flatpak-builder, manifests, sandbox permissions, portals, repositories and debugging.

- Pages: 34 in `docs/flatpak-docs/`, 242 kB. List: [pages/flatpak-docs.md](pages/flatpak-docs.md).
- By its project: yes.
- Licence: CC-BY-4.0. Text: [LICENSES/flatpak-docs.txt](../LICENSES/flatpak-docs.txt).
- Upstream: <https://github.com/flatpak/flatpak-docs.git>, revision `5a6b0c1df0921e503b75b2f6e4bdf335404c0989`, 2026-12-01.
- To read it upstream: <https://docs.flatpak.org/en/latest/>.

### linux-kernel-docs

**Linux kernel documentation.** The documentation of Linux 6.18 for administrators: the kernel's command-line parameters, sysctl settings, hardware vulnerabilities, device mapper, memory management, power management and the file systems.

- Pages: 2,119 in `docs/linux-kernel-docs/`, 6.8 MB. List: [pages/linux-kernel-docs.md](pages/linux-kernel-docs.md).
- By its project: yes.
- Licence: GPL-2.0-only. Text: [LICENSES/linux-kernel-docs.txt](../LICENSES/linux-kernel-docs.txt).
- Upstream: <https://github.com/torvalds/linux.git>, revision `7d0a66e4bb9081d75c82ec4957c50034cb0ea449`, 2025-11-30.
- To read it upstream: <https://www.kernel.org/doc/html/v6.18/>.

### systemd-docs

**systemd.io.** The documents of systemd.io for systemd 262.2: interfaces and specifications, concepts, guides for users, administrators and developers.

- Pages: 95 in `docs/systemd-docs/`, 950 kB. List: [pages/systemd-docs.md](pages/systemd-docs.md).
- By its project: yes.
- Licence: LGPL-2.1-or-later. Text: [LICENSES/systemd-docs.txt](../LICENSES/systemd-docs.txt).
- Upstream: <https://github.com/systemd/systemd.git>, revision `63511d7283d7d0e2a2fc28075481afaf1a7be8f5`, 2026-11-04.
- To read it upstream: <https://systemd.io>.

### systemd-man

**systemd manual pages.** Every manual page of systemd 262.2: the settings of unit files, the commands, the services and their configuration files, the library and the D-Bus interfaces.

- Pages: 784 in `docs/systemd-man/`, 5.3 MB. List: [pages/systemd-man.md](pages/systemd-man.md).
- By its project: yes.
- Licence: LGPL-2.1-or-later AND MIT-0. Text: [LICENSES/systemd-man.txt](../LICENSES/systemd-man.txt).
- Upstream: <https://github.com/systemd/systemd.git>, revision `63511d7283d7d0e2a2fc28075481afaf1a7be8f5`, 2026-11-04.
- To read it upstream: <https://www.freedesktop.org/software/systemd/man/262/>.
