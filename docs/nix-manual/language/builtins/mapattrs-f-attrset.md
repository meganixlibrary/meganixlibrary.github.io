---
title: "Built-ins: mapAttrs f attrset"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-mapAttrs"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: mapAttrs f attrset

Apply function *f* to every element of *attrset*. For example,

```nix
builtins.mapAttrs (name: value: value * 10) { a = 1; b = 2; }
```

evaluates to `{ a = 10; b = 20; }`.

Has `O(n)` time complexity, where `n` is the size of the *attrset*. Note that no calls to *f* are performed by the builtin. The function *f* is called on demand when a resulting attribute value is evaluated.
