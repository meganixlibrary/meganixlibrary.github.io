---
title: "programs.cpu-energy-meter"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.cpu-energy-meter"
license: "MIT"
options: 2
---

# programs.cpu-energy-meter

## `programs.cpu-energy-meter.enable`

Whether to enable CPU Energy Meter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/cpu-energy-meter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/cpu-energy-meter.nix)

## `programs.cpu-energy-meter.package`

The cpu-energy-meter package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cpu-energy-meter
```

**Declared in:** [nixos/modules/programs/cpu-energy-meter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/cpu-energy-meter.nix)
