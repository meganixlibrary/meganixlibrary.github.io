---
title: "Built-ins: placeholder output"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-placeholder"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: placeholder output

Return an [output placeholder string](../../store/derivation/index.md#output-placeholder) for the specified *output* that will be substituted by the corresponding [output path](../../glossary.md#output-path) at build time.

Typical outputs would be `"out"`, `"bin"` or `"dev"`.
