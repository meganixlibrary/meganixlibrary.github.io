---
title: "hardware.ubertooth"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.ubertooth"
license: "MIT"
options: 2
---

# hardware.ubertooth

## `hardware.ubertooth.enable`

Whether to enable Ubertooth software and its udev rules.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/ubertooth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/ubertooth.nix)

## `hardware.ubertooth.group`

Group for Ubertooth's udev rules.

**Type:** `string`

**Default:**

```nix
"ubertooth"
```

**Example:**

```nix
"wheel"
```

**Declared in:** [nixos/modules/hardware/ubertooth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/ubertooth.nix)
