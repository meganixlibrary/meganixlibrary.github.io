---
title: "Heroic Games Launcher"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Heroic_Games_Launcher"
license: "MIT"
updated: "2026-08-08"
revision: 34285
categories: ["Applications", "Gaming"]
---

# Heroic Games Launcher

[Heroic Games Launcher](https://heroicgameslauncher.com/) is an open-source launcher for GOG, Epic Games Store, and Amazon Prime Games, for Linux, Windows, and macOS.  On NixOS, it fills a similar role to [Lutris](Lutris.md) for running native and Windows games, and is also wrapped in a FHS environment.

## Platform Support

Heroic in nixpkgs is only supported on `x86_64-linux`.  Upstream does not support 32-bit Linux.  If you are on macOS, you should use the official builds from upstream, unless you are willing to take on maintaining the Heroic package in nixpkgs for [nix-darwin](NixOS_virtual_machines_on_macOS.md).  If you are using just Nix on any non-NixOS Linux distribution, you should use the official builds from upstream.

## Optional Dependencies

Heroic has some optional dependencies, such as [Gamescope](https://github.com/ValveSoftware/gamescope) and [GameMode,](GameMode.md) that are not included in the FHS environment wrapper.  If you want to use any of these, you need to override the Heroic derivation to pass extra packages.

```nix
(heroic.override {
  extraPkgs = pkgs': with pkgs'; [
    gamescope
    gamemode
  ];
})
```

For Gamescope and GameMode, you also need to enable these in your NixOS configuration.

```nixos
programs.gamescope.enable = true;
programs.gamemode.enable = true;
```

See [GameMode](GameMode.md) for additional setup information.
