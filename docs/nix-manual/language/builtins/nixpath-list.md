---
title: "Built-ins: nixPath (list)"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-nixPath"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: nixPath (list)

A list of search path entries used to resolve [lookup paths](../constructs/lookup-path.md). Its value is primarily determined by the [`nix-path` configuration setting](../../command-ref/conf-file/available-settings/nix-path.md), which are

- Overridden by the [`NIX_PATH`](../../command-ref/env-common.md#nix_path) environment variable or the `--nix-path` option
- Extended by the [`-I` option](../../command-ref/opt-common.md#-i----include-path) or `--extra-nix-path`

> **Example**
>
> ```bash
> $ NIX_PATH= nix-instantiate --eval --expr "builtins.nixPath" -I foo=bar --no-pure-eval
> [ { path = "bar"; prefix = "foo"; } ]
> ```

Lookup path expressions are [desugared](https://en.wikipedia.org/wiki/Syntactic_sugar) using this and [`builtins.findFile`](findfile-search-path-lookup-path.md):

```nix
<nixpkgs>
```

is equivalent to:

```nix
builtins.findFile builtins.nixPath "nixpkgs"
```
