---
title: "Wpgtk"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Wpgtk"
license: "MIT"
updated: "2024-04-19"
revision: 12256
categories: ["Applications"]
---

# Wpgtk

> **Note:** This package does NOT work if something like [Home Manager](Home_Manager.md) is used to manage dotfiles!

[Wpgtk](https://github.com/deviantfero/wpgtk) is a colorscheme, wallpaper and template manager for general \*nix systems.

It can easily be installed like any other package on NixOS by adding it to the `environment.systemPackages` in the `/etc/nixos/configuration.nix`, but it will also need the following option in the NixOS configuration to work:

```
programs.dconf.enable = true;
```
