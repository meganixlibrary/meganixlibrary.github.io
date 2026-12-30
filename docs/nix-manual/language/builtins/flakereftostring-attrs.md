---
title: "Built-ins: flakeRefToString attrs"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-flakeRefToString"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: flakeRefToString attrs

> **Note:** This function is only available if the [`flakes` experimental feature](../../development/experimental-features.md#flakes) is enabled.
>
> For example, include the following in [`nix.conf`](../../command-ref/conf-file.md):
>
> ```
> extra-experimental-features = flakes
> ```

Convert a flake reference from attribute set format to URL format.

For example:

```nix
builtins.flakeRefToString {
  dir = "lib"; owner = "NixOS"; ref = "23.05"; repo = "nixpkgs"; type = "github";
}
```

evaluates to

```nix
"github:NixOS/nixpkgs/23.05?dir=lib"
```
