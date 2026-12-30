---
title: "hardware.libjaylink"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.libjaylink"
license: "MIT"
options: 2
---

# hardware.libjaylink

## `hardware.libjaylink.enable`

Whether to enable udev rules for devices supported by libjaylink. Add users to the `jlink` group in order to grant them access .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/libjaylink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/libjaylink.nix)

## `hardware.libjaylink.package`

The libjaylink package to use.

**Type:** `package`

**Default:**

```nix
pkgs.libjaylink
```

**Declared in:** [nixos/modules/hardware/libjaylink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/libjaylink.nix)
