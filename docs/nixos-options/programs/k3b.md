---
title: "programs.k3b"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.k3b"
license: "MIT"
options: 1
---

# programs.k3b

## `programs.k3b.enable`

Whether to enable k3b, the KDE disk burning application.

Additionally to installing `k3b` enabling this will add `setuid` wrappers in `/run/wrappers/bin` for both `cdrdao` and `cdrecord`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/k3b.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/k3b.nix)
