---
title: "Fuzzel"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Fuzzel"
license: "MIT"
updated: "2026-08-01"
revision: 34116
categories: ["Applications", "App launchers"]
---

# Fuzzel

[Fuzzel](https://codeberg.org/dnkl/fuzzel) is an app launcher and fuzzy finder for [Wayland](Wayland.md) inspired by [rofi](Rofi.md) and [dmenu](https://wiki.archlinux.org/title/Dmenu).

## Installation

Fuzzel can be installed systemwide by adding its package to environment.systemPackages:

`/etc/nixos/configuration.nix`
```nix
environment.systemPackages = [
  pkgs.fuzzel
];
```

## Configuration

Fuzzel can be configured declaratively using [Home Manager](Home_Manager.md). Here is an example configuration:

`home.nix`
```nix
programs.fuzzel = {
    enable = true;
    settings = {
      main = {
        font = "FiraCode Nerd Font:size=12";
        lines = 5;
        auto-select = true;
      };
      colors = {
	    background = "14161Be5";
		text = "F5F5F5FF";
		selection-match = "A2D6F9ff";
        match = "A2D6F9ff";
		selection = "4F5258ff";
		selection-text = "F5F5F5FF";
		border = "A1A1A1FF";
      };
      border = {
        radius = 0;
	    width = 1;
      };
    };
  };
```
