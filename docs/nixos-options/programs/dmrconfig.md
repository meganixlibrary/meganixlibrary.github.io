---
title: "programs.dmrconfig"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.dmrconfig"
license: "MIT"
options: 2
---

# programs.dmrconfig

## `programs.dmrconfig.enable`

Whether to configure system to enable use of dmrconfig. This enables the required udev rules and installs the program.

**Type:** `boolean`

**Default:**

```nix
false
```

**Related packages:**

- [`pkgs.dmrconfig`](https://search.nixos.org/packages?show=dmrconfig&sort=relevance&query=dmrconfig)

**Declared in:** [nixos/modules/programs/dmrconfig.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dmrconfig.nix)

## `programs.dmrconfig.package`

The dmrconfig package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dmrconfig
```

**Declared in:** [nixos/modules/programs/dmrconfig.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dmrconfig.nix)
