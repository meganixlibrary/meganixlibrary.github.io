---
title: "Built-ins: lessThan e1 e2"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-lessThan"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: lessThan e1 e2

Return `true` if the value *e1* is less than the value *e2*, and `false` otherwise. Evaluation aborts if either *e1* or *e2* does not evaluate to a number, string or path. Furthermore, it aborts if *e2* does not match *e1*'s type according to the aforementioned classification of number, string or path.
