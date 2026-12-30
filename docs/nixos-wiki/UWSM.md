---
title: "UWSM"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/UWSM"
license: "MIT"
updated: "2025-12-13"
revision: 29067
---

# UWSM

[UWSM (Universal Wayland Session Manager)](https://github.com/Vladimir-csp/uwsm), wraps standalone Wayland compositors with a set of Systemd units on the fly. This essentially binds the Wayland compositor into `graphical-session-pre.target`, `graphical-session.target`, `xdg-desktop-autostart.target`.

This is useful for Wayland compositors like Hyprland, Sway, Wayfire, etc. that do not start these targets and services on their own.

Additional information may be found on [the UWSM Github](https://github.com/Vladimir-csp/uwsm), or the [Arch Wiki page](https://wiki.archlinux.org/title/Universal_Wayland_Session_Manager).

## Installation

Options may be found under [programs.uwsm](https://search.nixos.org/options?query=programs.uwsm) in Nix options. An example using [Sway](Sway.md) with UWSM:

`/etc/nixos/configuration.nix`
```nix
programs.uwsm = {
  enable = true;
  # You must configure the waylandCompositors suboptions so that UWSM knows which compositors to manage.
  waylandCompositors = {
    sway = {
      prettyName = "Sway";
      comment = "Sway compositor managed by UWSM";
      binPath = "/run/current-system/sw/bin/sway";
    };
  };
};
```

> **Note:** This by default uses `dbus-broker` as the dbus implementation for better compatibility. If you dislike this behavior you may set `services.dbus.implementation = lib.mkForce "dbus"` in your configuration.

### Hyprland

##### Standalone Hyprland with UWSM

Hyprland has a built in option for UWSM that will automatically handle setup. Automatically starts appropriate targets such as `graphical-session.target`, and `wayland-session@Hyprland.target`. This option is recommended for if you are using Hyprland standalone, and do not need to configure alternative entries for UWSM. Usage of both options in conjunction may run into issues.

> **Note:** Some changes may need to be made to Hyprland configs depending on your setup, see the [UWSM wiki Page](https://wiki.hypr.land/Useful-Utilities/Systemd-start/#uwsm%7CHyprland's).

`/etc/nixos/configuration.nix`
```nix
programs.hyprland = {
  enable = true;
  withUWSM = true;
};
```

##### If using the Hyprland Home Manager Module

If you use the Home Manager module, make sure to disable the systemd integration as it conflicts with UWSM.[^1]

`/etc/nixos/home.nix`
```nix
wayland.windowManager.hyprland.systemd.enable = false;
```

[^1]: <https://wiki.hypr.land/Useful-Utilities/Systemd-start/#uwsm>
