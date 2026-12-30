---
title: "programs.hyprland"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.hyprland"
license: "MIT"
options: 6
---

# programs.hyprland

## `programs.hyprland.enable`

Whether to enable Hyprland, the dynamic tiling Wayland compositor that doesn't sacrifice on its looks. You can manually launch Hyprland by executing `start-hyprland` on a TTY. A configuration file will be generated in `~/.config/hypr/hyprland.conf`. See <https://wiki.hyprland.org> for more information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/hyprland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/hyprland.nix)

## `programs.hyprland.package`

The hyprland package to use. If the package is not overridable with `enableXWayland`, then the module option `xwayland` will have no effect.

**Type:** `package`

**Default:**

```nix
pkgs.hyprland
```

**Declared in:** [nixos/modules/programs/wayland/hyprland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/hyprland.nix)

## `programs.hyprland.portalPackage`

The xdg-desktop-portal-hyprland package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xdg-desktop-portal-hyprland
```

**Declared in:** [nixos/modules/programs/wayland/hyprland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/hyprland.nix)

## `programs.hyprland.systemd.setPath.enable`

Set environment path of systemd to include the current system's bin directory. This is needed in Hyprland setups, where opening links in applications do not work. Enabled by default for Hyprland versions older than 0.41.2.

**Type:** `boolean`

**Default:**

```nix
lib.versionOlder cfg.package.version "0.41.2"
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/programs/wayland/hyprland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/hyprland.nix)

## `programs.hyprland.withUWSM`

Launch Hyprland with the UWSM (Universal Wayland Session Manager) session manager. This has improved systemd support and is recommended for most users. This automatically starts appropriate targets like `graphical-session.target`, and `wayland-session@Hyprland.target`.

> **Note:** Some changes may need to be made to Hyprland configs depending on your setup, see [Hyprland wiki](https://wiki.hyprland.org/Useful-Utilities/Systemd-start/#uwsm).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/hyprland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/hyprland.nix)

## `programs.hyprland.xwayland.enable`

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

**Declared in:** [nixos/modules/programs/wayland/hyprland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/hyprland.nix)
