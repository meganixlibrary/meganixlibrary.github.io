---
title: "programs.btrfs-heatmap"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.btrfs-heatmap"
license: "MIT"
options: 2
---

# programs.btrfs-heatmap

## `programs.btrfs-heatmap.enable`

Whether to enable btrfs-heatmap + setcap wrapper.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/btrfs-heatmap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/btrfs-heatmap.nix)

## `programs.btrfs-heatmap.package`

The btrfs-heatmap package to use.

**Type:** `package`

**Default:**

```nix
pkgs.btrfs-heatmap
```

**Declared in:** [nixos/modules/programs/btrfs-heatmap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/btrfs-heatmap.nix)
