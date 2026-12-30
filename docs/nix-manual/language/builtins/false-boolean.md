---
title: "Built-ins: false (Boolean)"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-false"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: false (Boolean)

Primitive value.

It can be returned by [comparison operators](../operators.md#comparison) and used in [conditional expressions](../syntax.md#conditionals).

The name `false` is not special, and can be shadowed:

```nix-repl
nix-repl> let false = 1; in false
1
```
