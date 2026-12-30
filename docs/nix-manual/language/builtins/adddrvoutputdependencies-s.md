---
title: "Built-ins: addDrvOutputDependencies s"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-addDrvOutputDependencies"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: addDrvOutputDependencies s

Create a copy of the given string where a single [constant](../string-context.md#deriving-path) string context element is turned into a [derivation deep](../string-context.md#derivation-deep) string context element.

The store path that is the constant string context element should point to a valid derivation, and end in `.drv`.

The original string context element must not be empty or have multiple elements, and it must not have any other type of element other than a constant or derivation deep element. The latter is supported so this function is idempotent.

This is the opposite of [`builtins.unsafeDiscardOutputDependency`](unsafediscardoutputdependency-s.md).
