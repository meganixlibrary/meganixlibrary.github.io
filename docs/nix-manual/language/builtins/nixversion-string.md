---
title: "Built-ins: nixVersion (string)"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-nixVersion"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: nixVersion (string)

The version of Nix.

For example, where the command line returns the current Nix version,

```shell-session
$ nix --version
nix (Nix) 2.16.0
```

the Nix language evaluator returns the same value:

```nix-repl
nix-repl> builtins.nixVersion
"2.16.0"
```
