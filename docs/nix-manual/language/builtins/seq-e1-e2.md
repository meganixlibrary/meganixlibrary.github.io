---
title: "Built-ins: seq e1 e2"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-seq"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: seq e1 e2

Evaluate *e1*, then evaluate and return *e2*. This ensures that a computation is strict in the value of *e1*.
