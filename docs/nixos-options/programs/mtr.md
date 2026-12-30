---
title: "programs.mtr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.mtr"
license: "MIT"
options: 2
---

# programs.mtr

## `programs.mtr.enable`

Whether to add mtr to the global environment and configure a setcap wrapper for it.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/mtr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/mtr.nix)

## `programs.mtr.package`

The mtr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mtr
```

**Declared in:** [nixos/modules/programs/mtr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/mtr.nix)
