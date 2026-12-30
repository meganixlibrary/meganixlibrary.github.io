---
title: "GDM"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/GDM"
license: "MIT"
updated: "2026-07-19"
revision: 33791
categories: ["Display Manager", "GNOME"]
---

# GDM

[GNOME Display Manager (GDM)](https://gitlab.gnome.org/GNOME/gdm) is a default display manager of [GNOME](GNOME.md) [desktop environment](https://wiki.nixos.org/wiki/Category:Desktop_environment), but can be used independently as well.

## Installation

GDM can be enabled as the display manager with this line.

`/etc/nixos/configuration.nix`
```nix
services.displayManager.gdm.enable = true;
```

## Configuration

`/etc/nixos/configuration.nix`
```nix
services.displayManager.gdm = {
  enable = true;
};

# Enable autologin
services.displayManager.autoLogin = {
    enable = true;
    user = "username";
  };

# Graphical session to pre-select
services.displayManager.defaultSession = "gnome";
```

## See also

There is currently no comprehensive documentation for gdm, hence, here is a list of few decent places to get info or ask questions specific to GDM/Gnome.

- [GDM on ArchWiki](https://wiki.archlinux.org/title/GDM)
- [GDM docs by RedHat](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/7/html/desktop_migration_and_administration_guide/gdm)
- [GDM repository on GitLab](https://gitlab.gnome.org/GNOME/gdm)
- [help.gnome.org](https://help.gnome.org/system-admin-guide/login.html)
- [Gnome on Matrix](https://matrix.to/#/#pages:gnome.org)
- [Gnome Discourse](https://discourse.gnome.org)
