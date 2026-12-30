---
title: "Slack"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Slack"
license: "MIT"
updated: "2025-06-15"
revision: 23170
categories: ["Unfree applications", "Applications"]
---

# Slack

> **Tip:** This package is [unfree](Unfree_software.md), and will require extra steps to install. You can read more about allowing unfree software in the [Nixpkgs Manual](https://nixos.org/manual/nixpkgs/stable/#sec-allow-unfree).

[Slack](https://slack.com/) is a communication platform with a desktop application based on Electron.

## Installation

### NixOS

```nix
environment.systemPackages = with pkgs; [ slack ];
```

## Tips

### Wayland

You can enable native Wayland support by launching Slack as:

```console
$ NIXOS_OZONE_WL=1 slack
```

... or by simply specifying this option globally:

```nix
environment.sessionVariables.NIXOS_OZONE_WL = "1";
```

If you want to use screen-sharing, you'll have to enable `xdg-desktop-portal`, too:

```nix
xdg = {
  portal = {
    enable = true;
    extraPortals = with pkgs; [
      xdg-desktop-portal-wlr
      xdg-desktop-portal-gtk
    ];
  };
};
```

#### Window decorations

If the above configuration leaves you without window decorations you may want to enable this feature as well:

```console
WaylandWindowDecorations
```
