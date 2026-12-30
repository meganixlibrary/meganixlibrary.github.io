---
title: "Cinnamon"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Cinnamon"
license: "MIT"
updated: "2026-12-28"
revision: 36133
categories: ["Desktop environment"]
---

# Cinnamon

[Cinnamon](https://github.com/linuxmint/cinnamon) is a Linux desktop that provides advanced innovative features and a traditional user experience.

## Installation

Add to your configuration:

`/etc/nixos/configuration.nix`
```nix
services.xserver.desktopManager.cinnamon.enable = true;
```

Although it is enabled through the [xserver](https://en.wikipedia.org/wiki/X.Org_Server) options, the experimental [Wayland](Wayland.md) session is available through enabling this option.

### Display Manager

Linux Mint Cinnamon edition comes with [LightDM](LightDM.md) as the display manager, you can enable LightDM in your configuration like so:

`/etc/nixos/configuration.nix`
```nix
services.xserver.displayManager.lightdm.enable = true;
```

### Installation on the Unstable branch

If you are on the [unstable channel](Channel_branches.md) as of December 28, 2026, the [xserver](https://en.wikipedia.org/wiki/X.Org_Server) option is no longer needed and is installed like so:

`/etc/nixos/configuration.nix`
```nix
services.desktopManager.cinnamon = true;
```

## Configuration

### Excluding preinstalled packages

`/etc/nixos/configuration.nix`
```nix
environment.cinnamon.excludePackages = [
  pkgs.blueman
];
```

### Online Account Management

Cinnamon uses [gnome-online-accounts-gtk](https://search.nixos.org/packages?channel=25.11&query=gnome-online-accounts-gtk&show=gnome-online-accounts-gtk) to manage online account connection with the rest of the desktop environment. However, merely activating the Cinnamon desktopManager service isn't enough to make this feature work. You must also activate the [gnome-online-accounts](https://search.nixos.org/options?channel=25.11&query=gnome+online+accounts&show=services.gnome.gnome-online-accounts.enable) service, like so.

```nix
services.gnome.gnome-online-accounts.enable = true;
```

## Troubleshooting

### Fix scrolling with a touchpad on Firefox-based browsers

This issue can be fixed by adding an environment variable to your session. Insert this in to your configuration.

`configuration.nix`
```nix
environment.sessionVariables = {
  MOZ_USE_XINPUT2=1; # Fix Firefox-based browsers scroll on X11.
};
```

After logging out and logging back in this issue shall be resolved.

## Known Issues

### Cinnamon doesn't automaticly update app menu list after adding/removing apps.

Apps may not appear in the menu after rebuilding nixos, more info [here](https://github.com/NixOS/nixpkgs/issues/12757). To fix this you can open the "Run a Command" menu via hitting `alt+f2` and typing `r` to restart cinnamon, or simply logging out and back in.
