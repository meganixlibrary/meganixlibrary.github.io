---
title: "Built-ins: intersectAttrs e1 e2"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-intersectAttrs"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: intersectAttrs e1 e2

Return a set consisting of the attributes in the set *e2* which have the same name as some attribute in *e1*.

Has `O(n log m)` time complexity, where `n` and `m` are the sizes of the smallest and largest set respectively.
