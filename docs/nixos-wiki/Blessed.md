---
title: "Blessed"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Blessed"
license: "MIT"
updated: "2026-12-28"
revision: 36131
categories: ["Nix"]
---

# Blessed

> **This article or section is a candidate for merging with [Applications](Applications.md).**

Nix has a vast ecosystem, struggling to find the current best practice for a specific task is a common complaint from new Nix users. This list attempts to answer those questions.

## Tooling

Developer tools for working with Nix projects.

### Linting

- [statix](https://github.com/nerdypepper/statix) - Lints and suggestions for the Nix programming language
- [deadnix](https://github.com/astro/deadnix) - Scan Nix files for dead code

### Code Formatting

- [nixfmt](https://github.com/NixOS/nixfmt) - Nix code formatter for nixpkgs

### Editor Integration

- [nil](https://github.com/oxalica/nil) - NIx Language server, an incremental analysis assistent for writing in Nix
- [tree-sitter-nix](https://github.com/cstrahan/tree-sitter-nix) - Nix grammar for tree-sitter

## Language and Frameworks

Developer tools for working with other language and frameworks.

### Rust

- [rust-overlay](https://github.com/oxalica/rust-overlay) - Pure and reproducible nix overlay of binary distributed rust toolchains

### Haskell

- [haskell-template](https://github.com/srid/haskell-template) - Haskell project template using Nix + Flakes + VSCode (HLS)
