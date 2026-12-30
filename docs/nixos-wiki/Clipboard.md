---
title: "Clipboard"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Clipboard"
license: "MIT"
updated: "2026-08-06"
revision: 34260
categories: ["Configuration"]
---

# Clipboard

> *The clipboard is a facility used for short-term data storage and/or data transfer between documents or applications, via copy and paste operations.*   - Wikipedia page on [Clipboard (Computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29)

## Clipboard Managers

Clipboard managers provide additional features such as clipboard history or synchronization. Options supported by NixOS include (but are not limited to):

- [cliphist](https://github.com/sentriz/cliphist)
- [clipman](https://github.com/NikitaBeloglazov/clipman)
- [wl-clip-persist](https://github.com/Linus789/wl-clip-persist)
- [clipse](https://github.com/savedra1/clipse)

## Installation

Example of installation for cliphist, find additional packages here: <https://search.nixos.org/packages>.

`/etc/nixos/configuration.nix`
```nix
environment.systemPackages =  [
  pkgs.cliphist
];
```

## Home Manager

### Cliphist

Options may be found at [Home Manager - services.cliphist](https://nix-community.github.io/home-manager/options.xhtml#opt-services.cliphist.enable). Example usage shown below:

`/etc/nixos/home.nix`
```nix
services.cliphist = {

      enable = true;

      # A Wayland session
      systemdTargets = ["config.wayland.systemd.target"];

      # Sway Target
      # if using make sure that:
      # "wayland.windowManager.sway.systemd.enable = true;" is set
      #systemdTargets = ["sway-session.target"];

      extraOptions = [
        "-max-dedupe-search"
        "10"
        "-max-items"
        "500"
      ];
      allowImages = true;

    };
```
