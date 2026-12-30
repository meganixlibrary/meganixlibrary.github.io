---
title: "Super Smash Bros. Melee"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Super_Smash_Bros._Melee"
license: "MIT"
updated: "2026-10-31"
revision: 35276
categories: ["Gaming", "Applications"]
aliases: ["Melee"]
---

# Super Smash Bros. Melee

[Super Smash Bros. Melee](https://en.wikipedia.org/wiki/Super_Smash_Bros._Melee) is a 2001 platform fighter game developed by HAL Laboratory and published by Nintendo.

## Slippi

You can use the [slippi-nix](https://github.com/lytedev/slippi-nix) flake to declaratively install and configure Slippi with Nix, or get the AppImage directly from [Slippi's website](https://slippi.gg/).

If you are using the [Appimage](AppImage.md), to run Slippi Online or Slippi Playback you will need `libcurl.so.4` and `libgpg-error.so.0` to be in your [appimage-run](AppImage.md#run) packages. This can be easily added as demonstrated below.

```nix
  programs.appimage.package = pkgs.appimage-run.override { extraPkgs = pkgs: with pkgs; [
  	curlMinimal.out
    libgpg-error.out
  ];};
```

The configuration to setup Appimage support and specifically the Slippi Appimage would look like the following

```nix
{
  programs.appimage = {
    enable = true;
    binfmt = true;
  };
  programs.appimage.package = pkgs.appimage-run.override {
    extraPkgs = pkgs: with pkgs; [
      curlMinimal.out
      libgpg-error.out
    ];
  };
}
```

Which is just the snippet from [Appimage#Configuration](AppImage.md#configuration) with the needed libraries added to the `appimage-run` package.

Even when using the Appimage, you can still use [slippi-nix](https://github.com/lytedev/slippi-nix)'s optional `default` nixosModule to automatically setup the udev rules needed to optimize GameCube adapters, assuming you have a [flake-based configuration](NixOS_system_configuration.md#defining-nixos-as-a-flake).

```nix
{
  inputs.slippi= {
    url = "github:lytedev/slippi-nix";
    inputs.nixpkgs.follows = "nixpkgs";
  };

  outputs = {slippi, nixpkgs, ...}: {
    nixosConfigurations.alice = nixpkgs.lib.nixosSystem {
      modules = [
        slippi.nixosModules.default
      ];
    };
  };
}
```

## B0XX Emulation

[B0XX controller](https://b0xx.com/) emulation can be done via [keyb0xx](https://gitlab.com/liamjen/keyb0xx). A Nix package for keyb0xx can be found [here](https://codeberg.org/nyxmeowmeow/keyb0xx-nix).
