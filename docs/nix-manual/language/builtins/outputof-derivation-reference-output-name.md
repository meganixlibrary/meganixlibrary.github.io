---
title: "Built-ins: outputOf derivation-reference output-name"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-outputOf"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: outputOf derivation-reference output-name

> **Note:** This function is only available if the [`dynamic-derivations` experimental feature](../../development/experimental-features.md#dynamic-derivations) is enabled.
>
> For example, include the following in [`nix.conf`](../../command-ref/conf-file.md):
>
> ```
> extra-experimental-features = dynamic-derivations
> ```

Return the output path of a derivation, literally or using an [input placeholder string](../../store/derivation/index.md#input-placeholder) if needed.

If the derivation has a statically-known output path (i.e. the derivation output is input-addressed, or fixed content-addressed), the output path is returned. But if the derivation is content-addressed or if the derivation is itself not-statically produced (i.e. is the output of another derivation), an input placeholder is returned instead.

*`derivation reference`* must be a string that may contain a regular store path to a derivation, or may be an input placeholder reference. If the derivation is produced by a derivation, you must explicitly select `drv.outPath`. This primop can be chained arbitrarily deeply. For instance,

```nix
builtins.outputOf
  (builtins.outputOf myDrv "out")
  "out"
```

returns an input placeholder for the output of the output of `myDrv`.

This primop corresponds to the `^` sigil for [deriving paths](../../glossary.md#deriving-path), e.g. as part of installable syntax on the command line.
