---
title: "Built-ins: toString e"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-toString"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: toString e

Convert the expression *e* to a string. *e* can be:

- A string (in which case the string is returned unmodified).

- A path (e.g., `toString /foo/bar` yields `"/foo/bar"`.

- A set containing `{ __toString = self: ...; }` or `{ outPath = ...; }`.

- An integer.

- A list, in which case the string representations of its elements are joined with spaces.

- A Boolean (`false` yields `""`, `true` yields `"1"`).

- `null`, which yields the empty string.
