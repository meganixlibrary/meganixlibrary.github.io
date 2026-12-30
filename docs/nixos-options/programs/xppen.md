---
title: "programs.xppen"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.xppen"
license: "MIT"
options: 2
---

# programs.xppen

## `programs.xppen.enable`

Whether to enable XPPen PenTablet application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/xppen.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xppen.nix)

## `programs.xppen.package`

The xppen_4 package to use. Use xppen_4 for newer and xppen_3 for older tablets. To check which version of the driver you need, go to https://www.xp-pen.com/download/ then select your tablet and look for the major version in the available files for Linux.

**Type:** `package`

**Default:**

```nix
pkgs.xppen_4
```

**Example:**

```nix
pkgs.xppen_3
```

**Declared in:** [nixos/modules/programs/xppen.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xppen.nix)
