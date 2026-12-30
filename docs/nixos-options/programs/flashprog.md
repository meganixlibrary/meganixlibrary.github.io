---
title: "programs.flashprog"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.flashprog"
license: "MIT"
options: 2
---

# programs.flashprog

## `programs.flashprog.enable`

Whether to enable configuring flashprog udev rules and installing flashprog as system package .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/flashprog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/flashprog.nix)

## `programs.flashprog.package`

The flashprog package to use.

**Type:** `package`

**Default:**

```nix
pkgs.flashprog
```

**Declared in:** [nixos/modules/programs/flashprog.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/flashprog.nix)
