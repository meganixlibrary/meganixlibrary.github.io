---
title: "programs.uwsm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.uwsm"
license: "MIT"
options: 7
---

# programs.uwsm

## `programs.uwsm.enable`

Whether to enable uwsm, which wraps standalone Wayland compositors with a set of Systemd units on the fly. This essentially binds the wayland compositor into `graphical-session-pre.target`, `graphical-session.target`, `xdg-desktop-autostart.target`.

This is useful for Wayland compositors like Hyprland, Sway, Wayfire, etc. that do not start these targets and services on their own.

> **Note:** You must configure `waylandCompositors` suboptions as well so that UWSM knows which compositors to manage.
>
> Additionally, this by default uses `dbus-broker` as the dbus implementation for better compatibility. If you dislike this behavior you can set `services.dbus.implementation = lib.mkForce "dbus"` in your configuration.

If you are having trouble starting a service that depends on `graphical-session.target`, while using a WM, enabling this option might help .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/uwsm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/uwsm.nix)

## `programs.uwsm.package`

The uwsm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.uwsm
```

**Declared in:** [nixos/modules/programs/wayland/uwsm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/uwsm.nix)

## `programs.uwsm.waylandCompositors`

Configuration for UWSM-managed Wayland Compositors. This creates a desktop entry file which will be used by Display Managers like GDM, to allow starting the UWSM managed session.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
hyprland = {
  prettyName = "Hyprland";
  comment = "Hyprland compositor managed by UWSM";
  binPath = "/run/current-system/sw/bin/Hyprland";
};
sway = {
  prettyName = "Sway";
  comment = "Sway compositor managed by UWSM";
  binPath = "/run/current-system/sw/bin/sway";
};
```

**Declared in:** [nixos/modules/programs/wayland/uwsm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/uwsm.nix)

## `programs.uwsm.waylandCompositors.<name>.binPath`

The wayland-compositor binary path that will be called by UWSM.

It is recommended to use the `/run/current-system/sw/bin/` path instead of `lib.getExe pkgs.<compositor>` to avoid version mismatch of the compositor used by UWSM and the one installed in the system.

**Type:** `absolute path`

**Example:**

```nix
"/run/current-system/sw/bin/ExampleCompositor"
```

**Declared in:** [nixos/modules/programs/wayland/uwsm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/uwsm.nix)

## `programs.uwsm.waylandCompositors.<name>.comment`

The comment field of the desktop entry file.

**Type:** `string`

**Default:**

```nix
"An intelligent Wayland compositor managed by UWSM."
```

**Declared in:** [nixos/modules/programs/wayland/uwsm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/uwsm.nix)

## `programs.uwsm.waylandCompositors.<name>.extraArgs`

Extra command-line arguments pass to to the compsitor.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/programs/wayland/uwsm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/uwsm.nix)

## `programs.uwsm.waylandCompositors.<name>.prettyName`

The full name of the desktop entry file.

**Type:** `string`

**Example:**

```nix
"ExampleWaylandCompositor"
```

**Declared in:** [nixos/modules/programs/wayland/uwsm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/uwsm.nix)
