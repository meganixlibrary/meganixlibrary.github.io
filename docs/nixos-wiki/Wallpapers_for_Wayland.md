---
title: "Wallpapers for Wayland"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Wallpapers_for_Wayland"
license: "MIT"
updated: "2026-07-31"
revision: 34103
---

# Wallpapers for Wayland

> **This article is a candidate for merging with [Wayland](Wayland.md).**

[Home Manager](Home_Manager.md) offers several different ways to set wallpaper in Wayland.

## Declarative Wallpapers

[fetchurl](https://nixos.org/manual/nixpkgs/stable/#sec-pkgs-fetchers-fetchurl) can be used to declaratively set wallpapers. In this example, a wallpaper in [nixos-artwork](https://github.com/NixOS/nixos-artwork/tree/master/wallpapers) is used.

`~/.config/home-manager/home.nix`
```nix
let
  src = pkgs.fetchurl {
    url = "https://raw.githubusercontent.com/NixOS/nixos-artwork/8957e93c95867faafec7f9988cedddd6837859fa/wallpapers/nix-wallpaper-binary-black.png";
    hash = "sha256-mhSh0wz2ntH/kri3PF5ZrFykjjdQLhmlIlDDGFQIYWw=";
  };
in
```

Use [📖︎ nix-prefetch-url](https://nix.dev/manual/nix/stable/command-ref/nix-prefetch-url.html#) to get the hash:

```console
$ nix hash convert --hash-algo sha256 $(nix-prefetch-url https://raw.githubusercontent.com/NixOS/nixos-artwork/8957e93c95867faafec7f9988cedddd6837859fa/wallpapers/nix-wallpaper-binary-black.png)
sha256-mhSh0wz2ntH/kri3PF5ZrFykjjdQLhmlIlDDGFQIYWw=
```

## Configuration

### wpaperd

[wpaperd](https://github.com/danyspin97/wpaperd) is a modern wallpaper daemon for Wayland. It has [Home Manager](Home_Manager.md) integration and can be configured as follows:

`~/.config/home-manager/home.nix`
```nix
services.wpaperd =  {
  enable = true;
  settings = {
    eDP-1 = {
      path = src;
    };
  };
};
```

See <https://github.com/danyspin97/wpaperd#wallpaper-configuration> for the full list of options.
