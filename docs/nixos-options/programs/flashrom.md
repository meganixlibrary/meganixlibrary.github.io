---
title: "programs.flashrom"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.flashrom"
license: "MIT"
options: 2
---

# programs.flashrom

## `programs.flashrom.enable`

Installs flashrom and configures udev rules for programmers used by flashrom. Grants access to users in the "flashrom" group.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/flashrom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/flashrom.nix)

## `programs.flashrom.package`

The flashrom package to use.

**Type:** `package`

**Default:**

```nix
pkgs.flashrom
```

**Declared in:** [nixos/modules/programs/flashrom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/flashrom.nix)
