---
title: "programs.waybar"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.waybar"
license: "MIT"
options: 3
---

# programs.waybar

## `programs.waybar.enable`

Whether to enable waybar, a highly customizable Wayland bar for Sway and Wlroots based compositors.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/waybar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/waybar.nix)

## `programs.waybar.package`

The waybar package to use.

**Type:** `package`

**Default:**

```nix
pkgs.waybar
```

**Declared in:** [nixos/modules/programs/wayland/waybar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/waybar.nix)

## `programs.waybar.systemd.target`

The systemd target that will automatically start the Waybar service.

**Type:** `string`

**Default:**

```nix
"graphical-session.target"
```

**Declared in:** [nixos/modules/programs/wayland/waybar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/waybar.nix)
