---
title: "programs.hyprlock"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.hyprlock"
license: "MIT"
options: 2
---

# programs.hyprlock

## `programs.hyprlock.enable`

Whether to enable hyprlock, Hyprland's GPU-accelerated screen locking utility.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/hyprlock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/hyprlock.nix)

## `programs.hyprlock.package`

The hyprlock package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hyprlock
```

**Declared in:** [nixos/modules/programs/wayland/hyprlock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/hyprlock.nix)
