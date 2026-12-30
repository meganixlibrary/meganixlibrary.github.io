---
title: "Built-ins: builtins (set)"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-builtins"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: builtins (set)

Contains all the built-in functions and values.

Since built-in functions were added over time, [testing for attributes](../operators.md#has-attribute) in `builtins` can be used for graceful fallback on older Nix installations:

```nix
# if hasContext is not available, we assume `s` has a context
if builtins ? hasContext then builtins.hasContext s else true
```
