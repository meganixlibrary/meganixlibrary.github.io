---
title: "Nixtamal"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Nixtamal"
license: "MIT"
updated: "2026-10-13"
revision: 35124
---

# Nixtamal

[Nixtamal](https://nixtamal.toast.al) is an input pinner for Nix projects.

## Key features

- Automate the manual work of input pinning for dependency management
- Allow easy ways to lock & refresh those inputs
- Declarative KDL manifest file over imperative CLI flags
- diff/grep-friendly lockfile
- Declarative patch/diff management for inputs
- Host-, forge-, VCS-agnostic
- Choose eval time fetchers (builtins) or build time fetchers (Nixpkgs, default) — which opens up fetching now-supported Darcs, Pijul, & Fossil
- Supports mirrors, failing over when a server is down
- Override hash algorithm on a per-project & per-input basis — including BLAKE3 support [^1]
- Custom freshness commands
- Blueprints for opinionated, stable-Nix-compatible, base project structure setup
- No experimental Nix features required

## Notes

[^1]: Opting in requires enabling `blake3-hashes` [experimental feature](https://nix.dev/manual/nix/2.31/development/experimental-features.html#xp-feature-blake3-hashes) which requires Nix 2.31+
