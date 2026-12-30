---
title: "Wayland"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Wayland"
license: "MIT"
updated: "2026-07-05"
revision: 32818
categories: ["Desktop"]
---

# Wayland

> **This article or section needs to be expanded.**

[Wayland](https://wayland.freedesktop.org/) is a modern display server protocol intended as a replacement for the legacy [ X11](Xorg.md) system.

For additional details, see [NixOS Manual: Chapter - Wayland](https://nixos.org/manual/nixos/stable/#sec-wayland).

## Checking for Wayland

To check if you are using Wayland, run the following command:

```console
$ echo $XDG_SESSION_TYPE
```

If `wayland` is returned, you are running Wayland.

## Setup

Two things are required for running Wayland: a compatible Display Manager, and a compatible Compositor.

> **This article or section needs to be expanded.**

## Display Managers

Display Managers are responsible for handling user login.

The following Display Managers support using both X and Wayland protocols:

#### Graphical

- [gdm](https://github.com/NixOS/nixpkgs/blob/592047fc9e4f7b74a4dc85d1b9f5243dfe4899e3/nixos/modules/services/x11/display-managers/gdm.nix) is the [GNOME](GNOME.md) Display Manager.
- [sddm](https://github.com/NixOS/nixpkgs/blob/592047fc9e4f7b74a4dc85d1b9f5243dfe4899e3/nixos/modules/services/x11/display-managers/sddm.nix) is the default Display Manager for [KDE](KDE.md). Wayland support is currently experimental.

#### Text-based

- [ly](https://github.com/NixOS/nixpkgs/blob/592047fc9e4f7b74a4dc85d1b9f5243dfe4899e3/pkgs/applications/display-managers/ly/default.nix)
- [emptty](https://github.com/NixOS/nixpkgs/blob/592047fc9e4f7b74a4dc85d1b9f5243dfe4899e3/pkgs/applications/display-managers/emptty/default.nix)
- [lemurs](https://github.com/NixOS/nixpkgs/blob/592047fc9e4f7b74a4dc85d1b9f5243dfe4899e3/pkgs/applications/display-managers/lemurs/default.nix)

## Compositors

For the purposes of this basic overview, a compositor can be thought of as equivalent to an X Desktop Environment.

> **Note:** It is important to remember that this is not actually the case as there are [multiple differences](https://en.wikipedia.org/wiki/Wayland_%28protocol%29#Differences_between_Wayland_and_X) between how X and Wayland work internally.

### Wayland Native

- [Sway](Sway.md) is an i3-like compositor.
- [Hyprland](Hyprland.md) the dynamic tiling Wayland compositor that doesn't sacrifice on its looks.
- [Niri](Niri.md) is a scrollable tiling compositor.

### X and Wayland support

- [Mutter](https://github.com/NixOS/nixpkgs/blob/nixos-23.11/pkgs/desktops/gnome/core/mutter/default.nix) is the default compositor for the [GNOME](GNOME.md) Desktop Environment.
- [KWin](https://github.com/NixOS/nixpkgs/blob/nixos-23.11/pkgs/desktops/plasma-5/kwin/default.nix) is the default compositor for the [KDE](KDE.md) Desktop Environment.

## Applications

Not all apps support running natively on Wayland. To work around this, Xwayland should be enabled.

> **Note:** Enabling XWayland varies slightly from Compositor to Compositor, and may already be enabled. Consult your Compositor's documentation and/or nix file for how to enable.

### Electron and Chromium

Ozone Wayland (which uses Wayland native instead of Xwayland) support in [Chromium](Chromium.md) and Electron based applications can be enabled by setting the environment variable "`NIXOS_OZONE_WL`" with `NIXOS_OZONE_WL=1` *(also see [commit](https://github.com/NixOS/nixpkgs/commit/b2eb5f62a7fd94ab58acafec9f64e54f97c508a6))*.

As of NixOS 25.05 ("Warbler"), if `XDG_SESSION_TYPE` is unset or set to "wayland", [chromium and electron apps will default to wayland native](https://issues.chromium.org/issues/40083534#comment599). This ignores the `DISPLAY` environment variable.

#### Declaratively (permanent)

##### NixOS

`/etc/nixos/configuration.nix`
```nix
environment.sessionVariables.NIXOS_OZONE_WL = "1";
```

#### Imperatively (each time an application is launched)

Example: to launch `code` *([📦︎ vscode](https://github.com/NixOS/nixpkgs/blob/master/pkgs/applications/editors/vscode/vscode.nix))*

```console
$ NIXOS_OZONE_WL=1 code
```

## Virtualization

To have wayland work inside of [QEMU](QEMU.md), you may need to pass `-vga qxl`.

## See also

- [Xorg](Xorg.md)
