---
title: "Built-ins: getFlake args"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-getFlake"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: getFlake args

> **Note:** This function is only available if the [`flakes` experimental feature](../../development/experimental-features.md#flakes) is enabled.
>
> For example, include the following in [`nix.conf`](../../command-ref/conf-file.md):
>
> ```
> extra-experimental-features = flakes
> ```

Fetch a flake from a flake reference or a path, and return its output attributes and some metadata. For example:

```nix
(builtins.getFlake "nix/55bc52401966fbffa525c574c14f67b00bc4fb3a").packages.x86_64-linux.nix
```

Unless impure evaluation is allowed (`--impure`), the flake reference must be "locked", e.g. contain a Git revision or content hash. An example of an unlocked usage is:

```nix
(builtins.getFlake "github:edolstra/dwarffs").rev
```
