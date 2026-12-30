---
title: "Built-ins: fromTOML e"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-fromTOML"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: fromTOML e

Convert a TOML string to a Nix value. For example,

```nix
builtins.fromTOML ''
  x=1
  s="a"
  [table]
  y=2
''
```

returns the value `{ s = "a"; table = { y = 2; }; x = 1; }`.
