---
title: "programs.niri"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.niri"
license: "MIT"
options: 3
---

# programs.niri

## `programs.niri.enable`

Whether to enable Niri, a scrollable-tiling Wayland compositor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/niri.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/niri.nix)

## `programs.niri.package`

The niri package to use.

**Type:** `package`

**Default:**

```nix
pkgs.niri
```

**Declared in:** [nixos/modules/programs/wayland/niri.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/niri.nix)

## `programs.niri.useNautilus`

Whether to enable Nautilus as file-chooser for xdg-desktop-portal-gnome.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/niri.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/niri.nix)
