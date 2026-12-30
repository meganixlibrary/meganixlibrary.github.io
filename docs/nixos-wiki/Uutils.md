---
title: "Uutils"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Uutils"
license: "MIT"
updated: "2026-11-04"
revision: 35316
categories: ["CLI Applications", "Applications", "Rust"]
---

# Uutils

The [Uutils](https://uutils.github.io/) project reimplements ubiquitous command line utilities in memory-safe Rust.

## Coreutils

### Introduction

[Uutils Coreutils](https://uutils.github.io/coreutils/) is a cross-platform memory-safe reimplementation of [GNU Coreutils](https://www.gnu.org/s/coreutils/) in Rust

While all programs have been implemented, some options might be missing or different behavior might be experienced

For details, see [Uutils Coreutils - GNU Coreutils Test Coverage](https://uutils.github.io/coreutils/docs/test_coverage.html)

Though the main goal of the project is compatibility, [Uutils Coreutils](https://uutils.github.io/coreutils/) supports a few features that are not supported by [GNU Coreutils](https://www.gnu.org/s/coreutils/)

For details, see [Uutils Coreutils - Extensions](https://github.com/uutils/coreutils/blob/main/docs/src/extensions.md)

[Nixpkgs - `uutils-coreutils`](https://search.nixos.org/packages?show=uutils-diffutils)

If you want a prefixed package for some reason, use [`uutils-coreutils`](https://search.nixos.org/packages?show=uutils-coreutils) instead

## Findutils

> **This section needs to be expanded.**

[Uutils Findutils](https://uutils.github.io/findutils/) is a cross-platform memory-safe reimplementation of GNU findutils: `xargs`, `find`, `locate` and `updatedb`

It aims to be a drop-in replacement of the original GNU findutils commands

[Nixpkgs - `uutils-findutils`](https://search.nixos.org/packages?show=uutils-findutils)

## Diffutils

> **This section needs to be expanded.**

[Uutils Diffutils](https://uutils.github.io/diffutils/) is is a cross-platform memory-safe reimplementation of GNU findutils: `diff`, `cmp`, `diff3` and `sdiff`

It aims to be a drop-in replacement of the original GNU diffutils commands

[Nixpkgs - `uutils-diffutils`](https://search.nixos.org/packages?show=uutils-diffutils)

## Installation

To use uutils as your system coreutils, just add it to PATH with high priority.

`/etc/nixos/configuration.nix`
```nix
{ pkgs, ... }: {
  environment.systemPackages = [
    (lib.hiPrio pkgs.uutils-coreutils-noprefix)
    (lib.hiPrio pkgs.uutils-diffutils)
    (lib.hiPrio pkgs.uutils-findutils)
  ];
}
```

Attempting to replace all with a hacky replaceDependencies solution is not recommended or will be supported.
