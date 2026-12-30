---
title: "The Standard Environment"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#chap-stdenv"
license: "MIT"
---

# The Standard Environment

The standard build environment in the Nix Packages collection provides an environment for building Unix packages that does a lot of common build tasks automatically. In fact, for Unix packages that use the standard `./configure; make; make install` build interface, you don’t need to write a build script at all; the standard environment does everything automatically. If `stdenv` doesn’t do what you need automatically, you can easily customise or override the various build phases.

## Parts of this page

- [Using stdenv](stdenv/using-stdenv.md)
- [Tools provided by stdenv](stdenv/tools-provided-by-stdenv.md)
- [Specifying dependencies](stdenv/specifying-dependencies.md)
- [Attributes](stdenv/attributes.md)
- [Phases](stdenv/phases.md)
- [Shell functions and utilities](stdenv/shell-functions-and-utilities.md)
- [Package setup hooks](stdenv/package-setup-hooks.md)
- [Purity in Nixpkgs](stdenv/purity-in-nixpkgs.md)
- [Hardening in Nixpkgs](stdenv/hardening-in-nixpkgs.md)
