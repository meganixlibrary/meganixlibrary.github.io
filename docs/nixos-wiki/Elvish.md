---
title: "Elvish"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Elvish"
license: "MIT"
updated: "2024-05-04"
revision: 12640
categories: ["Shell", "Languages"]
---

# Elvish

Elvish is a cross-platform shell suitable for both interactive use and scripting. It features a full-fledged, non-POSIX-shell programming language with advanced features like namespacing and anonymous functions, and a powerful, fully programmable user interface that works well out of the box.

## Usage

There is an [elvish module](https://github.com/zzamboni/elvish-modules/blob/master/nix.elv), that can be stored in `$HOME/.elvish/lib/nix.elv`. After that it can loaded by adding `use nix` in `$HOME/.elvish/rc.elv`.
