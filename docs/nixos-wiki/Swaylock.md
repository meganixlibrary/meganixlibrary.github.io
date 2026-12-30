---
title: "Swaylock"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Swaylock"
license: "MIT"
updated: "2026-09-03"
revision: 34599
categories: ["Applications"]
---

# Swaylock

[Swaylock](https://github.com/swaywm/swaylock) is a screen locking utility for Wayland compositors.

## Installation

### Standalone

`/etc/nixos/configuration.nix`
```nix
environment.systemPackages = with pkgs; [
  swaylock
];
```

### Home Manager - Standalone

`~/.config/home-manager/home.nix`
```nix
programs.swaylock.enable = true;
```

### Home Manager - Through Sway

`/etc/nixos/configuration.nix`
```nix
programs.sway.extraPackages = with pkgs; [swaylock];
```

> **Warning:** If you don't use the Sway module (`programs.sway.enable`) you need to set `security.pam.services.swaylock = {};` manually.

## Configuration

Swaylock may be configured using [Home Manager](Home_Manager.md), options may be found under the [Home Manager Appendix - programs.sway.enable](https://nix-community.github.io/home-manager/options.xhtml#opt-programs.swaylock.enable).

`/etc/nixos/home.nix`
```nix
programs.swaylock = {
  enable = true;
  settings = {
    color = "808080";
    font-size = 24;
    indicator-idle-visible = false;
    indicator-radius = 100;
    line-color = "ffffff";
    show-failed-attempts = true;
  };
};
```

If you would like to use a config file instead you may instead specify a config file.

`/etc/nixos/home.nix`
```nix
xdg.configFile."swaylock/config".source = ./swaylock-theme;
```

### Adding background

You can add background declaratively using [fetchurl](https://nixos.org/manual/nixpkgs/stable/#sec-pkgs-fetchers-fetchurl) similar to [Wallpapers for Wayland](Wallpapers_for_Wayland.md). In this example, a wallpaper in [nixos-artwork](https://github.com/NixOS/nixos-artwork/tree/master/wallpapers) is set to `image` attribute and the remaining configuration from `./swaylock` are merged.

`~/.config/home-manager/home.nix`
```nix
xdg.configFile."swaylock/config".text =
  let
    src = pkgs.fetchurl {
      url = "https://raw.githubusercontent.com/NixOS/nixos-artwork/8957e93c95867faafec7f9988cedddd6837859fa/wallpapers/nix-wallpaper-binary-black.png";
      sha256 = "0v3111a1ihsh4ajijbjh6y7a8p5cb5g3rdxqjbzx37pn1k9s254s";
    };
  in
  ''
    image=${src}
  ''
  + builtins.readFile ./swaylock;
```

### Locking on suspend/timeout (swayidle)

While swaylock works in isolation, it might be desirable to use it in conjunction with [Swayidle](Swayidle.md) to lock after a timeout or on suspend. When swayidle is configured to trigger `swaylock` on a `lock` event, it's also possible to use `loginctl lock-session` to lock the session.

## Forks

[`swaylock-effects`](https://search.nixos.org/packages?show=swaylock-effects) allows built-in screenshots and image manipulation effects like blurring.

`~/.config/home-manager/home.nix`
```nix
programs.swaylock.package = pkgs.swaylock-effects;
```
