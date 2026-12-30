---
title: "Built-ins: catAttrs attr list"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-catAttrs"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: catAttrs attr list

Collect each attribute named *attr* from a list of attribute sets. Attrsets that don't contain the named attribute are ignored. For example,

```nix
builtins.catAttrs "a" [{a = 1;} {b = 0;} {a = 2;}]
```

evaluates to `[1 2]`.

Has `O(n)` time complexity, where `n` is the size of the *list*.
