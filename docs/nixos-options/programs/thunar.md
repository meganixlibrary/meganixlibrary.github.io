---
title: "programs.thunar"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.thunar"
license: "MIT"
options: 3
---

# programs.thunar

## `programs.thunar.enable`

Whether to enable Thunar, the Xfce file manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/thunar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/thunar.nix)

## `programs.thunar.package`

The thunar package to use.

**Type:** `package`

**Default:**

```nix
pkgs.thunar
```

**Declared in:** [nixos/modules/programs/thunar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/thunar.nix)

## `programs.thunar.plugins`

List of thunar plugins to install.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ thunar-archive-plugin thunar-volman ]
```

**Declared in:** [nixos/modules/programs/thunar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/thunar.nix)
