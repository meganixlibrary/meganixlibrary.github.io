---
title: "Built-ins: replaceStrings from to s"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-replaceStrings"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: replaceStrings from to s

Given string *s*, replace every occurrence of the strings in *from* with the corresponding string in *to*.

The argument *to* is lazy, that is, it is only evaluated when its corresponding pattern in *from* is matched in the string *s*

Example:

```nix
builtins.replaceStrings ["oo" "a"] ["a" "i"] "foobar"
```

evaluates to `"fabir"`.

Has `O(n k)` time complexity, where `n` is the length of *s* and `k` is the number of replacements.
