---
title: "programs.librepods"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.librepods"
license: "MIT"
options: 1
---

# programs.librepods

## `programs.librepods.enable`

Whether to configure system to enable librepods. To grant access to a user, it must be part of librepods group: `users.users.alice.extraGroups = ["librepods"];`

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/librepods.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/librepods.nix)
