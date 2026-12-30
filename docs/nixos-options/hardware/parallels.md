---
title: "hardware.parallels"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.parallels"
license: "MIT"
options: 2
---

# hardware.parallels

## `hardware.parallels.enable`

This enables Parallels Tools for Linux guests.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/parallels-guest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/parallels-guest.nix)

## `hardware.parallels.package`

The prl-tools package to use.

**Type:** `package`

**Default:**

```nix
pkgs.prl-tools
```

**Declared in:** [nixos/modules/virtualisation/parallels-guest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/parallels-guest.nix)
