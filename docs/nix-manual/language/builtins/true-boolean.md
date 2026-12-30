---
title: "Built-ins: true (Boolean)"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-true"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: true (Boolean)

Primitive value.

It can be returned by [comparison operators](../operators.md#comparison) and used in [conditional expressions](../syntax.md#conditionals).

The name `true` is not special, and can be shadowed:

```nix-repl
nix-repl> let true = 1; in true
1
```
