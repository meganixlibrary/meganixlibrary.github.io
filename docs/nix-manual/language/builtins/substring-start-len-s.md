---
title: "Built-ins: substring start len s"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-substring"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: substring start len s

Return the substring of *s* from byte position *start* (zero-based) up to but not including *start + len*. If *start* is greater than the length of the string, an empty string is returned. If *start + len* lies beyond the end of the string or *len* is `-1`, only the substring up to the end of the string is returned. *start* must be non-negative. For example,

```nix
builtins.substring 0 3 "nixos"
```

evaluates to `"nix"`.
