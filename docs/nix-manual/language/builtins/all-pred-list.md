---
title: "Built-ins: all pred list"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-all"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: all pred list

Return `true` if the function *pred* returns `true` for all elements of *list*, and `false` otherwise. Short-circuits and does not evaluate elements that appear later in the list if `pred` evaluates to `false`.
