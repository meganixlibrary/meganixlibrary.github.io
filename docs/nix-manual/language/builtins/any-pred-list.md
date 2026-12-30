---
title: "Built-ins: any pred list"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-any"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: any pred list

Return `true` if the function *pred* returns `true` for at least one element of *list*, and `false` otherwise. Short-circuits and does not evaluate elements that appear later in the list if `pred` evaluates to `true`.
