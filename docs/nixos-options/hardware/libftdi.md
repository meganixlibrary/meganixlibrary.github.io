---
title: "hardware.libftdi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.libftdi"
license: "MIT"
options: 2
---

# hardware.libftdi

## `hardware.libftdi.enable`

Whether to enable udev rules for devices supported by libftdi.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/libftdi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/libftdi.nix)

## `hardware.libftdi.package`

The libftdi1 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.libftdi1
```

**Declared in:** [nixos/modules/hardware/libftdi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/libftdi.nix)
