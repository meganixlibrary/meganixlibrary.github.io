---
title: "Mango"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Mango"
license: "MIT"
updated: "2026-11-05"
revision: 35334
categories: ["Window managers", "Applications"]
---

# Mango

[Mango](https://mangowm.github.io/) is a lightweight, modern [Wayland](Wayland.md) compositor based on [dwl](https://codeberg.org/dwl/dwl). Mango provides features like animations, IPC, different layouts and visual effects.

## Installation

If you don't want to configure mango using nix, you can just add mango to your systemPackages:

`/etc/nixos/configuration.nix`
```nix
environment.systemPackages = with pkgs; [
    mango
];
```

If you would like to configure mango declaratively using nix and home-manager, you should install the [official flake](https://mangowm.github.io/docs/installation#nixos). Add it to your inputs:

`flake.nix`
```nix
inputs = {
  nixpkgs.url = "https://channels.nixos.org/nixos-unstable/nixexprs.tar.zst";
  mango = {
    url = "github:mangowm/mango";
    inputs.nixpkgs.follows = "nixpkgs";
  };
};
```

## Configuration

After adding the new input, mango can be configured using [Home Manager](Home_Manager.md):

`home.nix`
```nix
{ config, pkgs, inputs, ... }:
{
  imports = [
    inputs.mango.hmModules.mango
  ];

  wayland.windowManager.mango= {
    enable = true;
    settings = {
      animations = 0;
      bordercolor="0x595959aa";
      bind = [
        "SUPER,r,reload_config"
        "SUPER,space,spawn,fuzzel"
        "SUPER,Return,spawn,foot"
      ];
    };
  };
}
```

Extra documentation can be found on the [official website](https://mangowm.github.io/docs/nix-options).
