---
title: "Lisp"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Lisp"
license: "MIT"
updated: "2026-05-20"
revision: 31946
categories: ["Languages", "Lisp"]
---

# Lisp

> **This article or section needs to be expanded.**

Also see the [Lisp section of the NixOS manual](https://nixos.org/manual/nixpkgs/stable/#lisp).

## About

Lisp is a family of typically interpreted functional languages with dynamic, minimal typing, and many parantheses.

## Common Lisp

The modern implementation is [SBCL](https://sbcl.org/). Nix can be used for library management with sbclPackages. External package management can be used with caution.

### Editor integration

#### Emacs

See [Emacs](Emacs.md).

#### VS Code

The [Alive extension for VS Code](https://marketplace.visualstudio.com/items?itemName=rheller.alive) can be used. Be careful to follow the instructions described on the marketplace. Refer to the [Lisp section of the NixOS manual](https://nixos.org/manual/nixpkgs/stable/#lisp) to start with quicklisp. VS Code can be launched from a Nix shell with required packages available but this may cause stability issues.
