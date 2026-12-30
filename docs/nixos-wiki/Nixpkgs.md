---
title: "Nixpkgs"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Nixpkgs"
license: "MIT"
updated: "2026-05-13"
revision: 31746
categories: ["Pedias", "Nixpkgs", "Nix", "Software"]
---

# Nixpkgs

**Nixpkgs** is the largest repository of [Nix](Nix.md) packages and [NixOS](NixOS.md) modules. The repository is [hosted on GitHub](https://github.com/nixos/nixpkgs) and maintained by the community, with official backing from the [NixOS Foundation](Nix_Community.md#nixos-foundation).

To search among available packages and options, see [Searching packages](Searching_packages.md).

As highlighted in [the announcement](https://nixos.org/blog/announcements/2024/nixos-2411/) of the NixOS 24.11 release, *"NixOS is already known as [the most up to date distribution](https://repology.org/repositories/statistics/newest) while also being [the distribution with the most packages](https://repology.org/repositories/statistics/total)."* This is thanks to the community's continued dedication to making Nixpkgs the preeminent Linux package repository.

## Subpages

There are a number of articles especially related to working with `nixpkgs`:

- [Automatic Updates](Nixpkgs/Automatic_Updates.md)
- [Building RPM DEB with nixpkgs](Nixpkgs/Building_RPM_DEB_with_nixpkgs.md)
- [Contributing](Nixpkgs/Contributing.md)
- [Create and debug packages](Nixpkgs/Create_and_debug_packages.md)
- [Manuals](Nixpkgs/Manuals.md)
- [Modifying packages](Nixpkgs/Modifying_packages.md)
- [Patching Nixpkgs](Nixpkgs/Patching_Nixpkgs.md)
- [Reviewing changes](Nixpkgs/Reviewing_changes.md)

## Releases

*Main article: [Channel branches](Channel_branches.md)*

The packages and modules hosted on Nixpkgs are distributed through various [channel branches](Channel_branches.md) intended for particular use-cases. In practice they are differentiated by the level of testing updates must pass on the official [nixos.org Hydra instance](https://nixos.org/hydra/manual/#idm140737315980672) and the number of updates they receive.

For [NixOS](NixOS.md) users, `nixos-unstable` channel branch is the rolling release, where packages pass build tests and [integration tests on a VM](NixOS_VM_tests.md), and are tested from the perspective of being an operative system (this means things like the [X server](Xorg.md), [KDE](KDE.md), various servers, and lower level details like installing [bootloaders](Bootloader.md) and running the NixOS installation steps are also tested).

For standalone [Nix](Nix.md) users, `nixpkgs-unstable` channel branch is the rolling release, where packages pass only basic build tests and are upgraded continuously.

Both [NixOS](NixOS.md) and [Nix](Nix.md) users can use stable channel branches (see <https://status.nixos.org/> for the current channels) to receive only conservative updates for fixing critical bugs and security vulnerabilities. Stable channel branches are released bi-annually at the end of May and the end of November.

Using stable channels on NixOS is comparable to the user experience on other Linux distributions.

## Alternatives

Due to the fact that Nixpkgs is *only* a Nix expression, it is possible to extend or replace the logic with your own sources. In fact, there are a number of extensions as well as complete replacements for Nixpkgs, see the [Alternative Package Sets](Alternative_Package_Sets.md) article.
