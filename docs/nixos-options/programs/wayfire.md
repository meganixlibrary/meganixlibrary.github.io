---
title: "programs.wayfire"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.wayfire"
license: "MIT"
options: 4
---

# programs.wayfire

## `programs.wayfire.enable`

Whether to enable Wayfire, a wayland compositor based on wlroots.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/wayfire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/wayfire.nix)

## `programs.wayfire.package`

The wayfire package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wayfire
```

**Declared in:** [nixos/modules/programs/wayland/wayfire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/wayfire.nix)

## `programs.wayfire.plugins`

Additional plugins to use with the wayfire window manager.

**Type:** `list of package`

**Default:**

```nix
with pkgs.wayfirePlugins; [ wcm wf-shell ]
```

**Example:**

```nix
with pkgs.wayfirePlugins; [
  wcm
  wf-shell
  wayfire-plugins-extra
];
```

**Declared in:** [nixos/modules/programs/wayland/wayfire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/wayfire.nix)

## `programs.wayfire.xwayland.enable`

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

**Declared in:** [nixos/modules/programs/wayland/wayfire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/wayfire.nix)
