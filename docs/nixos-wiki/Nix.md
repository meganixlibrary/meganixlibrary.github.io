---
title: "Nix"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Nix"
license: "MIT"
updated: "2025-06-19"
revision: 23217
---

# Nix

While not immediately apparent, the name Nix refers to a number of different tools and concepts:

- [Nix (package manager)](Nix_(package_manager).md): tooling for managing packages and build processes using the Nix language;
- [Nix (language)](Nix_(language).md): a declarative language used for defining expressions that are evaluated by the various Nix tools;
- [Nix (command)](Nix_(command).md): the new experimental CLI interface that aims to unify the various Nix commands;
- Nix (command line utilities): a set of CLI tools that evaluate Nix expressions with the goal of producing various builds;
- [Nix store](Nix_(package_manager).md#nix-store): a place that can store file system data (such as packages), in particular, the Nix store found at `/nix/store`;
- The [Nix ecosystem](Nix_ecosystem.md), a set of tools and programs built upon the Nix language.

There are other related concepts that might also be relevant:

- [Nixpkgs](Nixpkgs.md): a repository of Nix packages;
- [NixOS](NixOS.md): the Linux distribution built on top of the Nix package manager and Nixpkgs repository;
- NixOS (command line utilities): a set of CLI tools used in managing a NixOS installation.
