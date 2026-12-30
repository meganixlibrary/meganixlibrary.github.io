---
title: "Built-ins: getContext s"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-getContext"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: getContext s

Return the string context of *s*.

The string context tracks references to derivations within a string. It is represented as an attribute set of [store derivation](../../glossary.md#store-derivation) paths mapping to output names.

Using [string interpolation](../string-interpolation.md) on a derivation adds that derivation to the string context. For example,

```nix
builtins.getContext "${derivation { name = "a"; builder = "b"; system = "c"; }}"
```

evaluates to

```
{ "/nix/store/arhvjaf6zmlyn8vh8fgn55rpwnxq0n7l-a.drv" = { outputs = [ "out" ]; }; }
```
