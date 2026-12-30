---
title: "Built-ins: null (null)"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-null"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: null (null)

Primitive value.

The name `null` is not special, and can be shadowed:

```nix-repl
nix-repl> let null = 1; in null
1
```
