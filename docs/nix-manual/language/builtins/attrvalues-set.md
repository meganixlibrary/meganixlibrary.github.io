---
title: "Built-ins: attrValues set"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-attrValues"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: attrValues set

Return the values of the attributes in the set *set* in the order corresponding to the sorted attribute names.

Has `O(n log n)` time complexity, where `n` is number of attributes in the *set*.
