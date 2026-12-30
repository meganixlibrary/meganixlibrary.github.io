---
title: "Greetd"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Greetd"
license: "MIT"
updated: "2026-12-01"
revision: 35580
categories: ["Wayland"]
---

# Greetd

[greetd](https://git.sr.ht/~kennylevinsen/greetd) is a minimal and flexible login manager daemon.

## Greeters

### GTKGreet

Using this configuration, greetd will use the greeter [gtkgreet](https://git.sr.ht/~kennylevinsen/gtkgreet), asking for user, password and which session to start as defined in the `/etc/greetd/environments` file:

`/etc/nixos/configuration.nix`
```nix
{ config, lib, pkgs, ... }:
let
  swayConfig = pkgs.writeText "greetd-sway-config" ''
    # `-l` activates layer-shell mode. Notice that `swaymsg exit` will run after gtkgreet.
    exec "${pkgs.greetd.gtkgreet}/bin/gtkgreet -l; swaymsg exit"
    bindsym Mod4+shift+e exec swaynag \
      -t warning \
      -m 'What do you want to do?' \
      -b 'Poweroff' 'systemctl poweroff' \
      -b 'Reboot' 'systemctl reboot'
  '';
in
{
  services.greetd = {
    enable = true;
    settings = {
      default_session = {
        command = "${pkgs.sway}/bin/sway --config ${swayConfig}";
      };
    };
  };

  environment.etc."greetd/environments".text = ''
    sway
    fish
    bash
    startxfce4
  '';
}
```

> **Note:**  If you're hosting gtkgreet in a Wayland compositor, there is a known issue, between GTK portals and dbus, of a delay before the greeter appears,. There are a couple known workarounds depending on the compositor you're using:
>
> - Cage: <https://github.com/Hjdskes/cage/issues/169#issuecomment-691659377>
> - Sway: <https://github.com/swaywm/sway/wiki#gtk-applications-take-20-seconds-to-start>

### ReGreet

[ReGreet](https://github.com/rharish101/ReGreet) is a clean and customizable GTK-based greetd greeter written in Rust. It is meant to be run under a Wayland compositor, such as Sway. Configuration options may be found under [programs.regreet](https://search.nixos.org/options?&query=regreet).

Installation is as simple as enabling it within your configuration.

`/etc/nixos/configuration.nix`
```nix
programs.regreet.enable = true; # 26.05 and earlier
services.displayManager.regreet.enable = true; # 26.11 and later
```

You can also style and configure ReGreet through Nix easily.

`/etc/nixos/configuration.nix`
```nix
services.displayManager.regreet = {
  enable = true;
    # For this example you'd need to have a version of Adwaita and the font Cantarell installed
    theme.name = "Adwaita";
    font = {
      name = "Cantarell";
      size = 16;
    };
    cursorTheme.name = "Adwaita";
};
```

## Automatic startup

In this minimal example, the Wayland compositor [Sway](Sway.md) automatically gets executed by the user `myuser` after successful boot, no password required:

`/etc/nixos/configuration.nix`
```nix
services.greetd = {
  enable = true;
  settings = rec {
    initial_session = {
      command = "${pkgs.sway}/bin/sway";
      user = "myuser";
    };
    default_session = initial_session;
  };
};
```

`initial_session` is executed automatically. If you just define `default_session`, greetd will ask for a password and execute `command` with user `myuser`.
