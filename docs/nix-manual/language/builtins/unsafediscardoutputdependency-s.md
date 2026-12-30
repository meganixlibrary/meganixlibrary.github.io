---
title: "Built-ins: unsafeDiscardOutputDependency s"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-unsafeDiscardOutputDependency"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: unsafeDiscardOutputDependency s

Create a copy of the given string where every [derivation deep](../string-context.md#derivation-deep) string context element is turned into a [constant](../string-context.md#deriving-path) string context element.

This is the opposite of [`builtins.addDrvOutputDependencies`](adddrvoutputdependencies-s.md).

This is unsafe because it allows us to "forget" store objects we would have otherwise referred to with the string context, whereas Nix normally tracks all dependencies consistently. Safe operations "grow" but never "shrink" string contexts. [`builtins.addDrvOutputDependencies`](adddrvoutputdependencies-s.md) in contrast is safe because "derivation deep" string context element always refers to the underlying derivation (among many more things). Replacing a constant string context element with a "derivation deep" element is a safe operation that just enlargens the string context without forgetting anything.
