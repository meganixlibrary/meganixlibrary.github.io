---
title: "Built-ins: concatMap f list"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-concatMap"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: concatMap f list

This function is equivalent to `builtins.concatLists (map f list)` but is more efficient.
