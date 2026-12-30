---
title: "Budgie Desktop"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Budgie_Desktop"
license: "MIT"
updated: "2024-12-11"
revision: 19197
categories: ["Desktop environment", "Applications"]
---

# Budgie Desktop

The [Budgie Desktop](https://github.com/BuddiesOfBudgie/budgie-desktop) is a feature-rich, modern desktop designed to keep out the way of the user.

## Installing Budgie Desktop

To use the Budgie Desktop, add this to your configuration.nix:

```nix
services.xserver.enable = true;
services.xserver.desktopManager.budgie.enable = true;
services.xserver.displayManager.lightdm.enable = true;

# Optional:
services.displayManager.defaultSession = "budgie-desktop";
```

## Excluding some Budgie Desktop applications from the default install

Not all applications that come pre-installed with the Budgie Desktop are desirable for everyone to have on their machines. There's a way to edit configuration.nix to exclude these kinds of packages, for example as follows:

```nix
environment.budgie.excludePackages = with pkgs; [
  mate.mate-terminal
  vlc
];
```
