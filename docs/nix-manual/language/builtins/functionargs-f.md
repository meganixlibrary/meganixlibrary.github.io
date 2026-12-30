---
title: "Built-ins: functionArgs f"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-functionArgs"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: functionArgs f

Return a set containing the names of the formal arguments expected by the function *f*. The value of each attribute is a Boolean denoting whether the corresponding argument has a default value. For instance, `functionArgs ({ x, y ? 123}: ...) = { x = false; y = true; }`.

"Formal argument" here refers to the attributes pattern-matched by the function. Plain lambdas are not included, e.g. `functionArgs (x: ...) = { }`.

Has constant time complexity.
