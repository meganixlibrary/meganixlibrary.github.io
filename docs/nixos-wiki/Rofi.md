---
title: "Rofi"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Rofi"
license: "MIT"
updated: "2026-08-01"
revision: 34111
categories: ["Applications", "App launchers"]
---

# Rofi

[Rofi](https://github.com/davatorium/rofi) is a window switcher, run dialog, ssh-launcher and dmenu replacement.

## Installation

You can install Rofi simply with:

`/etc/nixos/configuration.nix`
```nix
environment.systemPackages = [
  pkgs.rofi
];
```

## Home Manager

For a more declarative setup you can use Home Manager. You can find more options at [programs.rofi](https://search.nixos.org/options?query=programs.rofi&source=home_manager) in Home Manager options.

A simple example:

`/etc/nixos/home.nix`
```nix
programs.rofi = {
    enable = true;
    theme = "sidebar";
    font = "sans-serif";
    package = pkgs.rofi;
    modes = [
      "drun"
      "run"
      "window"
      "ssh"
    ];
    extraConfig = {
      show-icons = true;
    };
  };
```
