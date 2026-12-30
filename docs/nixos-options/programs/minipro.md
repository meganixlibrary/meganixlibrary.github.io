---
title: "programs.minipro"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.minipro"
license: "MIT"
options: 2
---

# programs.minipro

## `programs.minipro.enable`

Whether to enable minipro and its udev rules. Users of the `plugdev` group can interact with connected MiniPRO chip programmers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/minipro.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/minipro.nix)

## `programs.minipro.package`

The minipro package to use.

**Type:** `package`

**Default:**

```nix
pkgs.minipro
```

**Declared in:** [nixos/modules/programs/minipro.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/minipro.nix)
