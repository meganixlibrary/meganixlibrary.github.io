---
title: "programs.river-classic"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.river-classic"
license: "MIT"
options: 4
---

# programs.river-classic

## `programs.river-classic.enable`

Whether to enable river-classic, a dynamic tiling Wayland compositor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/river.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/river.nix)

## `programs.river-classic.package`

The river-classic package to use. If the package is not overridable with `xwaylandSupport`, then the module option `xwayland` will have no effect.

Set to `null` to not add any River package to your path. This should be done if you want to use the Home Manager River module to install River.

**Type:** `null or package`

**Default:**

```nix
pkgs.river-classic
```

**Declared in:** [nixos/modules/programs/wayland/river.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/river.nix)

## `programs.river-classic.extraPackages`

Extra packages to be installed system wide. See [Common X11 apps used on i3 with Wayland alternatives](https://github.com/swaywm/sway/wiki/i3-Migration-Guide#common-x11-apps-used-on-i3-with-wayland-alternatives) for a list of useful software.

**Type:** `list of package`

**Default:**

```nix
with pkgs; [ swaylock foot dmenu ];
```

**Example:**

```nix
with pkgs; [ alacritty rofi light ]
```

**Declared in:** [nixos/modules/programs/wayland/river.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/river.nix)

## `programs.river-classic.xwayland.enable`

Whether to enable XWayland.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/river.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/river.nix)
