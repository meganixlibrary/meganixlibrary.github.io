---
title: "hardware.saleae-logic"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.saleae-logic"
license: "MIT"
options: 2
---

# hardware.saleae-logic

## `hardware.saleae-logic.enable`

Whether to enable udev rules for Saleae Logic devices.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/saleae-logic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/saleae-logic.nix)

## `hardware.saleae-logic.package`

Saleae Logic package to use.

**Type:** `package`

**Default:**

```nix
pkgs.saleae-logic-2
```

**Declared in:** [nixos/modules/hardware/saleae-logic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/saleae-logic.nix)
