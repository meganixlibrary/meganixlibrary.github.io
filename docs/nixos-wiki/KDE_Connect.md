---
title: "KDE Connect"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/KDE_Connect"
license: "MIT"
updated: "2025-09-11"
revision: 26301
categories: ["Applications", "GNOME", "KDE"]
aliases: ["GSConnect"]
---

# KDE Connect

[KDE Connect](https://apps.kde.org/de/kdeconnect/) is an application for the [KDE Plasma](KDE.md) desktop environment with various functions for integrating a phone and the Linux computer. It allows you to send files to the other device, control its media playback, send remote control inputs, display its notifications and much more.

[KDE Connect](https://apps.kde.org/de/kdeconnect/) is also available for the [GNOME](GNOME.md) desktop environment using the [GSConnect](https://extensions.gnome.org/extension/1319/gsconnect/) extension.

## Installation

### [KDE Plasma](KDE.md)

#### [NixOS](NixOS.md)

```nix
programs.kdeconnect.enable = true;
```

#### [Home Manager](Home_Manager.md)

```nix
home-manager.users.username.services.kdeconnect.enable = true;

networking.firewall = rec {
  allowedTCPPortRanges = [ { from = 1714; to = 1764; } ];
  allowedUDPPortRanges = allowedTCPPortRanges;
};
```

### [GNOME](GNOME.md) (with [GSConnect](https://extensions.gnome.org/extension/1319/gsconnect/))

#### [NixOS](NixOS.md)

```nix
programs.kdeconnect = {
  enable = true;
  package = pkgs.gnomeExtensions.gsconnect;
};
```

Then it is necessary to enable "[GSConnect](https://extensions.gnome.org/extension/1319/gsconnect/)" extension in the Gnome Extensions application (or via dconf).

#### [Home Manager](Home_Manager.md)

```nix
home-manager.users.username.programs.gnome-shell = {
  enable = true;
  extensions = [{ package = pkgs.gnomeExtensions.gsconnect; }];
};

networking.firewall = rec {
  allowedTCPPortRanges = [ { from = 1714; to = 1764; } ];
  allowedUDPPortRanges = allowedTCPPortRanges;
};
```

This will auto-enable the extension via dconf.
