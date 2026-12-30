---
title: "Resources"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Resources"
license: "MIT"
updated: "2026-12-18"
revision: 35935
categories: ["Guide"]
aliases: ["Bookmarks", "Resource Overview"]
---

# Resources

> **Note:** Reference documentation and learning materials for using Nix standalone are maintained at [nix.dev](https://nix.dev/).

This article is an overview of resources available both within the NixOS Wiki and elsewhere. For communication channels, support and information of contributing, see the community menu.

## Searching by topic

While most people just search for the article they want to read, there is also a way to reach almost all arcticles via 2 to 3 clicks from the starting page via the main 5 topic categories:

1. [Software](https://wiki.nixos.org/wiki/Category:Software)
2. [Hardware](https://wiki.nixos.org/wiki/Category:Hardware)
3. [Desktop](https://wiki.nixos.org/wiki/Category:Desktop) - how to setup PCs
4. [Server](https://wiki.nixos.org/wiki/Category:Server) - how to setup servers
5. [Community](https://wiki.nixos.org/wiki/Category:Community) - people, communication, work on NixOS

## Searching by article type

The NixOS Wiki's core articles are divided into [five type categories](https://wiki.nixos.org/wiki/Category:Resource). Each category link will list all pages in that category:

1. [Pedias](https://wiki.nixos.org/wiki/Category:Pedias), for encyclopedic description
2. [Guides](https://wiki.nixos.org/wiki/Category:Guide), for broad hands-on understanding and connections to other learning resources
3. [Tutorials](https://wiki.nixos.org/wiki/Category:Tutorial), intended to teach a particular process or project
4. [Cookbooks](https://wiki.nixos.org/wiki/Category:Cookbook), collections of tips and tricks
5. [Reference](https://wiki.nixos.org/wiki/Category:Reference), full manuals and technical coverage

Pages are also organized by the six most prominent components of the [Nix Ecosystem](Nix_ecosystem.md) — NixOS, [ Nix: the package manager](Nix_(package_manager).md), [ Nix: the language (Nix Expressions)](Nix_(language).md), Nixpkgs, NixOps and Hydra.

| | | | | | | |
|---|---|---|---|---|---|---|
| **NixOS Wiki Resources** | | | | | | |
| **Category** | **[NixOS](https://wiki.nixos.org/wiki/Category:NixOS)** | **[Nix](https://wiki.nixos.org/wiki/Category:Nix)** | **[Nix Expressions](https://wiki.nixos.org/wiki/Category:Nix_Language)** | **[Nixpkgs](https://wiki.nixos.org/wiki/Category:Nixpkgs)** | **[NixOps](https://wiki.nixos.org/wiki/Category:NixOps)** | **Hydra** |
| **[Pedia](https://wiki.nixos.org/wiki/Category:Pedias)** | [NixOS](NixOS.md) | [ Nix](Nix_(package_manager).md) | [Nix Expression Language](Nix_(language).md) | [Nixpkgs](Nixpkgs.md) | [NixOps](NixOps.md) | [Hydra](Hydra.md) |
| **[Cookbook](https://wiki.nixos.org/wiki/Category:Cookbook)** | [NixOS Cheatsheet](Cheatsheet.md) | [Nix Cookbook](Nix_Cookbook.md) | [Nix Language: Tips & Tricks](Nix_Language-_Tips_&_Tricks.md) | | | |
| **NixOS Official Resources** | | | | | | |
| **Category** | **NixOS** | **Nix** | **Nix Expressions** | **Nixpkgs** | **NixOps** | **Hydra** |
| **[Reference](https://wiki.nixos.org/wiki/Category:Reference)** | [NixOS Manual](https://nixos.org/nixos/manual/) | [Nix Manual](https://nixos.org/nix/manual/) | [Nix Manual: Writing Nix Expressions](https://nixos.org/nix/manual/#chap-writing-nix-expressions) | [Nixpkgs Manual](https://nixos.org/manual/nixpkgs/stable/) | [Nixops Manual](https://nixops.readthedocs.io/en/latest/release-notes/index.html) | [Hydra Manual](https://nixos.org/hydra/manual/) |

> **Note:** [Home Manager](Home_Manager.md) is also a major community project to make user environment management in NixOS easier. It is intended to replace much of what you would do with *nix-env*, to reduce hard-to-track [imperative](https://en.wikipedia.org/wiki/Imperative_programming) actions.\
> [Official Home Manager manual](https://nix-community.github.io/home-manager/)

Also, see [Applications](Applications.md) for an overview of tools in the extended ecosystem.

## More documentation

- [awesome-nix](https://github.com/nix-community/awesome-nix) - community-curated list of Nix learning resources and tools
- [Nixpkgs/Manuals](Nixpkgs/Manuals.md) - Links to all the manuals.

## News

- [planet.nixos.org](http://planet.nixos.org/) - Aggregator for blogs related to nix/nixOS
- [NixOS Discourse](https://discourse.nixos.org/) - Official forum
- [nixpkgs.news](https://nixpkgs.news) - news feed for nixpkgs, Inactive since July 7 2024

## Interactive websites

- [NixOS Packages Search](https://search.nixos.org/packages) - full-text search through all packages of NixOS
- [NixOS Option Search](https://search.nixos.org/options) - full-text search through all options of NixOS
- [Home Manager Option Search](https://home-manager-options.extranix.com/) - full-text search through all options of home-manager
- [Noogle](Noogle.md) - Nix API search engine that lets you search nix functions
- [A tour of nix](https://nixcloud.io/tour/?id=1) - interactive Nix tutorial
- [Nix Channel Status](https://status.nixos.org/) - when nixpkgs/nixos channels were updated last
- [Hydra](https://hydra.nixos.org/) - official Nixpkgs CI/CD
- [Nix Review Tools Reports](https://malob.github.io/nix-review-tools-reports/) - reports showing problematic dependencies for major Hydra jobsets
- [mynixos](https://mynixos.com) - full-text search through packages in nixpkgs and all options of NixOS, home-manager, nix-darwin

## Tutorials

- [How to learn Nix](https://ianthehenry.com/posts/how-to-learn-nix/) - A set of over 40 posts from 2021, looking at — as the author describes — not just what Nix does, but what it ***does***. It is their notes from reading the manual, doing experiments, and trying to deeply understand Nix.
- [Tutorial Introduction to Nix](https://rgoswami.me/posts/ccon-tut-nix/) - An introduction focused on the use of shell environments, for Python and with links to R versions as well
- [Interactive Tour of Nix](https://nixcloud.io/tour) - An interactive tutorial of the Nix Expression Language by Joachim Schiele and Paul Seitz
- [Nix shell workshop](https://github.com/nixcloud/nix-shell-workshop)
- [Scrive workshop](https://scrive.github.io/nix-workshop/) - Nix language and packaging workshop
- [Wombat's Book of Nix](https://mhwombat.codeberg.page/nix-book) - A book on Nix language and flakes for newcomers
- [NixOS & Flakes Book - An unofficial book for beginners](https://nixos-and-flakes.thiscute.world/) - A beginner friendly tutorial about NixOS and Flakes. By Ryan Yin
- [NixOS in Production](https://leanpub.com/nixos-in-production) - A NixOS handbook for professional use. By Gabriella Gonzalez
- [nix-1p](https://code.tvl.fyi/about/nix/nix-1p) - A (more or less) one page introduction to Nix, the language.
- [Nixcademy Blog](https://nixcademy.com/posts/) - high quality Nix and NixOS guides and tutorials

### Video tutorials

- [Wil T Nix Guides](Wil_T_Nix_Guides.md) - A video series in 8 parts, covering the Nix ecosystem from foundations, providing orientation with all available resources, and showing hands on how to get NixOS installed and running (including managing all your configuration through git and using Flakes).
- [Nix Friday](https://www.youtube.com/playlist?list=PLuVXx3vBwgelE9hbg5lH4w-JFU7llOqtI) - a series of 24 video streams of 1-2 hours on learning Nix and meeting community members
- [The Nix Hour](https://www.youtube.com/playlist?list=PLyzwHTVJlRc8yjlx4VR4LU5A5O44og9in) - A weekly beginner-oriented improvised QA-style lecture on Nix
- [Vimjoyer's Nix Tutorials](https://www.youtube.com/playlist?list=PLko9chwSoP-15ZtZxu64k_CuTzXrFpxPE) - A regularly released tutorial series about configuring things with Nix.
- [NixOS Config Guides for Nerds and Other Cool People](https://www.youtube.com/playlist?list=PL_WcXIXdDWWpuypAEKzZF2b5PijTluxRG) - A tutorial series geared towards people that have some Linux command line experience.
- [Nixology](https://www.youtube.com/playlist?list=PLRGI9KQ3_HP_OFRG6R-p4iFgMSK1t5BHs) - A tutorial series by Burke Libbey, originally released internally at Shopify
- [Informal intro to the Nix language, derivations and nixpkgs](https://youtu.be/9DJtHIpdp0Y) - A thorough introduction to the Nix language
- [EmergentMind's Nix Tutorials](https://m.youtube.com/playlist?list=PLAWyx2BxU4OyERRTbzNAaRHK08DQ0DD_l) - A tutorial series for Nix configuration and secrets management

## Examples

- [Configuration Collection](Configuration_Collection.md)
- [Comparison of NixOS setups](Comparison_of_NixOS_setups.md)

## Talks

### NixCon

- [NixCon 2025 Talks](https://www.youtube.com/@NixCon/videos)
- [NixCon 2024 Talks](https://www.youtube.com/@NixCon/videos)
- [NixCon 2023 Talks](https://media.ccc.de/c/nixcon2023)
- [NixCon 2022 Talks](https://www.youtube.com/playlist?list=PLgknCdxP89ReD6gxl755B6G_CI65z4J2e)
- [NixCon 2020 Talks](https://www.youtube.com/playlist?list=PLgknCdxP89RcXpf7xLU7tuWXTOsL1rSHU)
- [NixCon 2019 Talks](https://www.youtube.com/playlist?list=PLgknCdxP89Re9oFsLnAb5iLO0XG_rMuAo)
- [NixCon 2018 Talks](https://www.youtube.com/playlist?list=PLgknCdxP89ReJKWX3sthcsbBYsoihzSQX)
- [NixCon 2017 Talks](https://www.youtube.com/playlist?list=PLgknCdxP89ReQzhfKwMYjLdwWsc7us8ns&index=1)
- [NixCon 2015 Talks](https://media.ccc.de/c/nixcon2015) produced and hosted by the CCC Video Operation Center

### Other

- [FOSDEM 2024 - Nix and NixOS devroom](https://fosdem.org/2024/schedule/track/nix-devroom/)
- [Summer of Nix 2023 Talks](https://www.youtube.com/playlist?list=PLt4-_lkyRrOPcBuz_tjm6ZQb-6rJjU3cf)
- [FOSDEM 2023 - Nix and NixOS devroom](https://archive.fosdem.org/2023/schedule/track/nix_and_nixos/)
- [Summer of Nix 2022 Talks](https://www.youtube.com/playlist?list=PLt4-_lkyRrOMWyp5G-m_d1wtTcbBaOxZk)
- [ZFS NAS](https://danielunderwood.dev/post/nixos-nas/)
