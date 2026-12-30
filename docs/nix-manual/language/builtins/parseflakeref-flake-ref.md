---
title: "Built-ins: parseFlakeRef flake-ref"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-parseFlakeRef"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: parseFlakeRef flake-ref

> **Note:** This function is only available if the [`flakes` experimental feature](../../development/experimental-features.md#flakes) is enabled.
>
> For example, include the following in [`nix.conf`](../../command-ref/conf-file.md):
>
> ```
> extra-experimental-features = flakes
> ```

Parse a flake reference, and return its exploded form.

For example:

```nix
builtins.parseFlakeRef "github:NixOS/nixpkgs/23.05?dir=lib"
```

evaluates to:

```nix
{ dir = "lib"; owner = "NixOS"; ref = "23.05"; repo = "nixpkgs"; type = "github"; }
```
