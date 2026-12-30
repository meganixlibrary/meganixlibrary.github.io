---
title: "programs.iio-hyprland"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.iio-hyprland"
license: "MIT"
options: 2
---

# programs.iio-hyprland

## `programs.iio-hyprland.enable`

Whether to enable iio-hyprland and iio-sensor-proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/iio-hyprland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/iio-hyprland.nix)

## `programs.iio-hyprland.package`

The iio-hyprland package to use.

**Type:** `package`

**Default:**

```nix
pkgs.iio-hyprland
```

**Declared in:** [nixos/modules/programs/iio-hyprland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/iio-hyprland.nix)
