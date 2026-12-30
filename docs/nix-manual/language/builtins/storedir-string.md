---
title: "Built-ins: storeDir (string)"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-storeDir"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: storeDir (string)

Logical file system location of the [Nix store](../../glossary.md#store) currently in use.

This value is determined by the `store` parameter in [Store URLs](../../store/types/index.md#store-url-format):

```shell-session
$ nix-instantiate --store 'dummy://?store=/blah' --eval --expr builtins.storeDir
"/blah"
```
