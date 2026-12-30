---
title: "Sway"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Sway"
license: "MIT"
updated: "2026-12-14"
revision: 35894
categories: ["Window managers", "Applications"]
---

# Sway

[Sway](https://swaywm.org/) is a tiling [Wayland](Wayland.md) compositor and a drop-in replacement for the [i3](I3.md) window manager for X11. It can work with an existing i3 configuration and supports most of i3's features, plus a few extras. For users migrating from i3, see the [i3 migration guide](https://github.com/swaywm/sway/wiki/i3-Migration-Guide).

## Setup

You can install Sway by enabling it in NixOS directly, or by using [Home Manager](Home_Manager.md), or both.

### Using NixOS

Here is a minimal configuration:

`/etc/nixos/configuration.nix`
```nix
{ config, pkgs, lib, ... }:
{
  environment.systemPackages = with pkgs; [
    wl-clipboard # Copy/Paste functionality.
    mako # Notification utility.
  ];

  # Enables Gnome Keyring to store secrets for applications.
  services.gnome.gnome-keyring.enable = true;

  # Enable Sway.
  programs.sway = {
    enable = true;
    wrapperFeatures.gtk = true;
  };
}
```

By default, the Sway module in NixOS comes with a set of extra packages, including [Foot](https://codeberg.org/dnkl/foot/) terminal, [Swayidle](Swayidle.md), [Swaylock](Swaylock.md), and [wmenu](https://codeberg.org/adnano/wmenu/), which may be configured under the [`programs.sway.extraPackages`](https://search.nixos.org/options?show=programs.sway.extraPackages) option. You may also want to include `wl-clipboard` for clipboard functionality, as well as a screenshot utility such as [Slurp](https://github.com/emersion/slurp) or [Flameshot](Flameshot.md) for screenshot region selection.

Additionally, for a more customizable bar implementation than `sway-bar`, [Waybar](Waybar.md) may be enabled with `programs.waybar.enable`.

The default Sway configuration is symlinked to `/etc/sway/config` and `/etc/sway/config.d/nixos.conf`. The latter file contains dbus and systemd configuration that is critical to using apps that depend on XDG desktop portals with Sway, and should be included in any custom configuration files.

A few general comments:

- There is some friction between GTK theming and Sway. Currently the Sway developers suggest using gsettings to set gtk theme attributes as described here <https://github.com/swaywm/sway/wiki/GTK-3-settings-on-Wayland>. There is currently a plan to allow GTK theme attributes to be set directly in the Sway config.
- Running Sway as a systemd user service is not recommended <https://github.com/swaywm/sway/wiki/Systemd-integration#running-sway-itself-as-a---user-service> <https://github.com/swaywm/sway/issues/5160>

### Using Home Manager

To set up Sway using [Home Manager](Home_Manager.md), you must first enable [Polkit](Polkit.md) in your NixOS configuration.

`/etc/nixos/configuration.nix`
```nix
security.polkit.enable = true;
```

Then you may enable Sway in your Home Manager configuration. Here is a minimal example:

`/etc/nixos/home.nix`
```nix
wayland.windowManager.sway = {
  enable = true;
  wrapperFeatures.gtk = true; # Fixes common issues with GTK 3 apps
  config = rec {
    modifier = "Mod4";
    # Use kitty as default terminal
    terminal = "kitty";
    startup = [
      # Launch Firefox on start
      { command = "firefox"; }
    ];
  };
};
```

See [Home Manager's Options for Sway](https://nix-community.github.io/home-manager/options.xhtml#opt-wayland.windowManager.sway.enable) for a complete list of configuration options.

You may need to activate dbus manually from .zshrc to use i.e: dunst, see [Dunst crashes if run as service](https://discourse.nixos.org/t/dunst-crashes-if-run-as-service/27671/2)

### Systemd services

Kanshi is an output configuration daemon. As explained above, we don't run Sway itself as a systemd service. There are auxiliary daemons that we do want to run as systemd services, for example Kanshi <https://gitlab.freedesktop.org/emersion/kanshi>, which implements monitor hot swapping. It would be enabled as follows:

`/etc/nixos/configuration.nix`
```nix
# kanshi systemd service
systemd.user.services.kanshi = {
  description = "kanshi daemon";
  environment = {
    WAYLAND_DISPLAY="wayland-1";
    DISPLAY = ":0";
  };
  serviceConfig = {
    Type = "simple";
    ExecStart = ''${pkgs.kanshi}/bin/kanshi -c kanshi_config_file'';
  };
};
```

`sway config`
```bash
# give Sway a little time to startup before starting kanshi.
exec sleep 5; systemctl --user start kanshi.service
```

When you launch Sway, the systemd service is started.

### Using a greeter

Installing a greeter based on [greetd](Greetd.md) is the most straightforward way to launch Sway.

#### TUIGreet

Tuigreet is a simple and lightweight option that does not require a separate compositor to launch.

`/etc/nixos/configuration.nix`
```nix
services.greetd = {
  enable = true;
  settings = {
    default_session = {
      command = "${pkgs.tuigreet}/bin/tuigreet --time --cmd sway";
      user = "greeter";
    };
  };
};
```

#### Regreet

[Regreet](https://github.com/rharish101/ReGreet) is a clean and customizable GTK-based greeter written in Rust. It will automatically find Sway and remembers the last picked option. Additional configuration options may be found under [programs.regreet](https://search.nixos.org/options?&query=regreet).

`/etc/nixos/configuration.nix`
```nix
programs.regreet.enable = true;
```

### Automatic startup on boot

The snippet below will start Sway immediately on startup, without a greeter and **without a login prompt**. Only consider using this in conjunction with [Full Disk Encryption](Full_Disk_Encryption.md).

```nix
services.getty = {
  autologinUser = "your_username";
  autologinOnce = true;
};
environment.loginShellInit = ''
    [[ "$(tty)" == /dev/tty1 ]] && sway
'';
```

When launched directly from the TTY, Sway will not inherit the user environment. This may cause issues with systemd user services such as application launchers or [Swayidle](Swayidle.md). To fix this, add the following to your Home Manager configuration:

`home.nix`
```nix
wayland.windowManager.sway.systemd.variables = ["--all"];
```

### Secret Service

It is recommended to enable a secret service provider such as [Gnome Keyring](https://wiki.gnome.org/Projects/GnomeKeyring). For more information on secret services check the [Secret Service](Secret_Service.md) page.

Install and enable:

`/etc/nixos/configuration.nix`
```nix
services.gnome.gnome-keyring.enable = true;
```

In order to unlock the keyring through logins from greeters and screen locking utilities you will need to enable them through PAM.

`/etc/nixos/configuration.nix`
```nix
security.pam.services = {
  greetd.enableGnomeKeyring = true;
  swaylock.enableGnomeKeyring = true;

  # If using a display manager such as GDM
  #gdm.enableGnomeKeyring = true;
};
```

## Configuration

Sway may be configured for specific users using Home Manager or manually through configuration files. The default location is `/etc/sway/config`, and custom user configuration in `~/.config/sway/config`.

### Keyboard layout

Changing layout for all keyboards to German (de):

```
input * xkb_layout "de"
```

The same thing accomplished in Home Manager:

```nix
wayland.windowManager.sway.input."*".xkb_layout = "de";
```

### High-DPI scaling

Changing scale for all screens to factor 1.5:

```
output * scale 1.5
```

### Brightness and volume

You may set the brightness and volume function keys by binding the key codes to their corresponding commands within your sway config. The following configurations accomplish this using `light` and `pulseaudio`:

`/etc/nixos/configuration.nix`
```nix
users.users.yourusername.extraGroups = [ "video" ];
programs.light.enable = true;
environment.systemPackages = [ pkgs.pulseaudio ];
```

`Sway Config`
```bash
# Brightness
bindsym XF86MonBrightnessDown exec light -U 10
bindsym XF86MonBrightnessUp exec light -A 10

# Volume
bindsym XF86AudioRaiseVolume exec 'pactl set-sink-volume @DEFAULT_SINK@ +1%'
bindsym XF86AudioLowerVolume exec 'pactl set-sink-volume @DEFAULT_SINK@ -1%'
bindsym XF86AudioMute exec 'pactl set-sink-mute @DEFAULT_SINK@ toggle'
```

Or alternatively in Home Manager:

`/etc/nixos/home.nix`
```nix
wayland.windowManager.sway = {
  enable = true;
  config = {
    keybindings = {
      # Brightness Controls
      "XF86MonBrightnessDown" = "exec light -U 10";
      "XF86MonBrightnessUp" = "exec light -A 10";

      # Volume Controls
      "XF86AudioRaiseVolume" = "exec pactl set-sink-volume @DEFAULT_SINK@ +1%";
      "XF86AudioLowerVolume" = "exec pactl set-sink-volume @DEFAULT_SINK@ -1%";
      "XF86AudioMute" = "exec pactl set-sink-mute @DEFAULT_SINK@ toggle";
    };
  };
};
```

For an on screen display for audio and brightness, check [swayosd](Swayosd.md).

### Input

#### Touchpad

See the [sway-input man page](https://www.mankier.com/5/sway-input) for options.

`/etc/nixos/home.nix`
```nix
wayland.windowManager.sway = {
  enable = true;
  config.input = {
    "type:touchpad" = {
      # Enables or disables tap for specified input device.
      tap = "enabled";
      # Enables or disables natural (inverted) scrolling for the specified input device.
      natural_scroll = "enabled";
      # Enables or disables disable-while-typing for the specified input device.
      dwt = "enabled";
    };
  };
};
```

## Troubleshooting

### Cursor is missing icons or too tiny on HiDPI displays

#### With programs.sway

```nix
{
  programs.sway.extraPackages = with pkgs; [
    adwaita-icon-theme # mouse cursor and icons
    gnome-themes-extra # dark adwaita theme
    ...
  ];
}
```

In ~/.config/sway/config

```
seat "*" xcursor_theme Adwaita 32
```

#### With Home Manager

Using [Home Manager](Home_Manager.md) you may configure the mouse cursor size and theme. The reason that your cursor might be missing in some applications, is because `XCURSOR_THEME` is missing, which will cause applications relying on `XWAYLAND` to misbehave. Setting `sway.enable = true`, combined with the `name`, `package` and size will set the correct environment variables, which sway will then use.

`/etc/nixos/home.nix`
```nix
home.pointerCursor = {
  name = "Adwaita";
  package = pkgs.adwaita-icon-theme;
  size = 24;
  x11 = {
    enable = true;
    defaultCursor = "Adwaita";
  };

sway.enable = true;
};
```

### Missing fonts in Xorg applications

If fonts for certain languages are missing in Xorg applications (e.g. Japanese fonts don't appear in Discord)  even though they're in the system, you can set them as default fonts in your configuration file.

```nix
fonts = {
  packages = with pkgs; [
    noto-fonts
    noto-fonts-cjk
    noto-fonts-emoji
    font-awesome
    source-han-sans
    source-han-sans-japanese
    source-han-serif-japanese
  ];
  fontconfig.defaultFonts = {
    serif = [ "Noto Serif" "Source Han Serif" ];
    sansSerif = [ "Noto Sans" "Source Han Sans" ];
  };
};
```

### Swaylock cannot be unlocked with the correct password

Add the following to your NixOS configuration.

```nix
security.pam.services.swaylock = {};
```

The `programs.sway.enable` option does this automatically.

### Inferior performance compared to other distributions

Enabling realtime may improve latency and reduce stuttering, specially in high load scenarios.

```nix
security.pam.loginLimits = [
  { domain = "@users"; item = "rtprio"; type = "-"; value = 1; }
];
```

Enabling this option allows any program run by the "users" group to request real-time priority.

### WLR Error when trying to launch Sway

When this happens on a new NixOS system, enabling OpenGL in configuration.nix may fix this issue.

> **Note:** `hardware.opengl` was renamed to `hardware.graphics` in NixOS 24.11.

```nix
hardware.graphics.enable = true;
```

### Systemd user services missing environment variables (PATH, etc)

When sway is launched with out display manager systemd won't inherit the users environment variables. To fix this add the following to your home-manager configuration:

`home.nix`
```nix
wayland.windowManager.sway.systemd.variables = ["--all"];
```

### Touchscreen input bound to the wrong monitor in multi-monitor setups

See this [GitHub issue for Sway](https://github.com/swaywm/sway/issues/6590#issue-1021207180) and the solution give in [this response](https://github.com/swaywm/sway/issues/6590#issuecomment-938724355).

Using [Home Manager](Home_Manager.md) add the following to your Sway configuration:

```nix
wayland.windowManager.sway = {
  [...]
  config = {
    [...]
    input = {
      [...]
      "type:touch" = {
        # Replace touchscreen_output_identifier with the identifier of your touchscreen.
        map_to_output = touchscreen_output_identifier;
      };
    };
  };
};
```

### GTK apps take an exceptionally long time to start

This occurs because GTK apps make blocking calls to freedesktop portals to be displayed. If Sway is not integrated with dbus and systemd, it will not be able to communicate via the `org.freedesktop.portal.Desktop` portal. To fix this, see the [description](Sway.md#using-nixos) of default Sway configurations earlier. Adding the following to your sway configuration, if it is not already present, may resolve the issue:

```
include /etc/sway/config.d/*
```

### dbus-issues: no icons in tray, can't open files from Nautilus with the right program

If you're using Gnome-Apps like Nautilus on NixOS with Sway, you might run into issue with settings standard applications to open files from Nautilus (e.g. there being no way of linking PDF to your preferred PDF-reader). You might  also experience tray icons not showing up in your bar.

This is fixed by running `dbus-update-activation-environment --all` after starting your session. Make it permanent by adding `exec dbus-update-activation-environment --all` to your sway config file.

## Tips and tricks

### Toggle monitor modes script

Following script toggles screen / monitor modes if executed. It can also be mapped to a specific key in Sway.

First add the Flake input required for the script

```nix
{
  inputs = {
    [...]
    wl-togglescreens.url = "git+https://git.project-insanity.org/onny/wl-togglescreens.git?ref=main";
  };

  outputs = {self, nixpkgs, ...}@inputs: {
    nixosConfigurations.myhost = inputs.nixpkgs.lib.nixosSystem {
      system = "x86_64-linux";
      specialArgs.inputs = inputs;
      [...]
```

Map the script binary to a specific key

```nix
{ config, pkgs, lib, inputs, ... }:{
  home-manager.users.onny = {
    programs = {
      [...]
      wayland.windowManager.sway = {
        enable = true;
        config = {
          [...]
          keybindings = lib.mkOptionDefault{
            [...]
            "XF86Display" = "exec ${inputs.wl-togglescreens.packages.x86_64-linux.wl-togglescreens}/bin/wl-togglescreens";
          };
        };
      };
    };
```

### Screenshots

Screenshots using grim, slurp, and [grimshot](https://github.com/XodTech/grimshot) for selection screenshots/full screen screenshots.

Install tools

`/etc/nixos/configuration.nix`
```nix
environment.systemPackages = with pkgs; [
  grim
  slurp
  sway-contrib.grimshot
];
```

Example Home Manager configuration.

`/etc/nixos/home.nix`
```nix
wayland.windowManager.sway = {
  enable = true;
  config = let
    modifier = config.wayland.windowManager.sway.config.modifier;
    in {
    modifier = "Mod4";
    keybindings = lib.mkOptionDefault {

      # Super + Shift + S
      # Screenshot a selection that saves to ~/Screenshots and copies to clipboard.
      "${modifier}+Shift+s" = "exec selection=$(slurp) && grim -g \"$selection\" - | tee ~/Screenshots/$(date +%Y-%m-%d_%H-%M-%S).png | wl-copy";

      # Print Screen Button
      # Screenshot the currently focused screen, save to ~/Screenshots and copy to clipboard.
      "Print" = "exec grimshot save output - | tee ~/Screenshots/$(date +%Y-%m-%d_%H-%M-%S).png | wl-copy";

    };
  };
};
```

### Screen sharing

`/etc/nixos/configuration.nix`
```nix
{ pkgs, ... }:
{
  # xdg portal + pipewire = screensharing
  xdg.portal = {
    enable = true;
    wlr.enable = true;
  };
  services.pipewire = {
    enable = true;
    alsa.enable = true;
    pulse.enable = true;
  };
  systemd.user.services.xdg-desktop-portal-wlr.path = [
    pkgs.bemenu # or wofi, fuzzel, etc.
  ];
}
```

> **Tip:** Make sure that you do not have conflicting definitions for xdg.portal in Home Manager.

### Auto mounting

#### USB storage devices (e.g. Flash Drives)

You can use [udiskie](https://github.com/coldfix/udiskie) to automatically mount external storage medias.

You will need to install and enable [udisks2](https://www.freedesktop.org/wiki/Software/udisks/).

`/etc/nixos/configuration.nix`
```nix
services.udisks2.enable = true;
```

Then, in Home Manager you can enable udiskie.

`/etc/nixos/home.nix`
```nix
services.udiskie.enable = true;
```

Udiskie will automatically mount attached USB storage media.

See related info on [USB storage devices](USB_storage_devices.md).

#### MTP (Android Phone Storage)

File managers that support [GVfs](https://wiki.gnome.org/Projects/gvfs), such as [Thunar](Thunar.md), can mount MTP devices using GVfs. See the page on [MTP](MTP.md) for related information.

`/etc/nixos/configuration.nix`
```nix
services.gvfs.enable = true;
```

### SwayFX

[SwayFX](https://github.com/WillPower3309/swayfx) is a fork of Sway that adds eye-candy effects, installing it is as simple as replacing your Sway package with SwayFX. Check the SwayFX page on the wiki for additional details.

`/etc/nixos/home.nix`
```nix
wayland.windowManager.sway = {
  enable = true;
  package = pkgs.swayfx;

  # Needed to build without errors.
  checkConfig = false;

  # SwayFX options must be configured through extraConfig.
  extraConfig = ''
    shadows enable
    corner_radius 11
    blur_radius 7
    blur_passes 2
  '';
};
```

### Screen dimming with wl-gammarelay-rs

Add `wl-gammarelay-rs` to `programs.sway.extraPackages`, then add the following to sway config:

```text
# start daemon
exec wl-gammarelay-rs

# bind shortcut to reset brightness
bindsym $mod+Control+0 exec busctl --user set-property rs.wl-gammarelay / rs.wl.gammarelay Brightness d 1

# bind shortcut to dim screen for a particular output
bindsym $mod+Control+Underscore exec busctl --user set-property rs.wl-gammarelay /outputs/DP_1 rs.wl.gammarelay Brightness d 0.5
```

### Inhibit swayidle/suspend when fullscreen

Add to sway config:

```text
# When you use `for_window` the command you give is not executed
# immediately. It is stored in a list and the command is executed
# every time a window opens or changes (eg. title) in a way that
# matches the criteria.

# inhibit idle for fullscreen apps
for_window [app_id="^.*"] inhibit_idle fullscreen
```
