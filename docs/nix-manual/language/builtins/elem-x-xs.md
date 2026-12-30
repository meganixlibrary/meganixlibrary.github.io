---
title: "Built-ins: elem x xs"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-elem"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: elem x xs

Return `true` if a value equal to *x* occurs in the list *xs*, and `false` otherwise. Short-circuits and does not evaluate elements that occur in the list after the first match.
