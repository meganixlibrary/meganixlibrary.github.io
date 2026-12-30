---
title: "Hyprland"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Hyprland"
license: "MIT"
updated: "2026-11-14"
revision: 35443
categories: ["Window managers", "Applications", "Hyprland"]
---

# Hyprland

[Hyprland](https://hypr.land/) is an independent, extensible, bleeding-edge [Wayland](Wayland.md) compositor written in modern C++ with an emphasis on looks. In addition, Hyprland also offers a number of first-party tools as well as a custom plugin system. The most up-to-date and complete documentation may be found on the project's own [wiki](https://wiki.hypr.land/).

Some of the most notable features of Hyprland are:

- **Independent Wayland implementation**: Does not rely on wlroots or other external libraries, and provides an in-house alternatives to common components (screen locking, idle daemon, etc).
- **Easy to configure**: Uses a live reloading config file in plain-text with useful defaults.
- **Dynamic tiling support**: Supports both automatic tiling and floating mode with multiple layouts.
- **Socket-based IPC**: Allows controlling the compositor at runtime via UNIX socket.
- **Global shortcuts**: Permits setting global keybinds for any application (for apps such as [OBS Studio](OBS_Studio.md)).
- **Window/Workspace Rules**: Set special behaviors for certain windows and workspaces.

## Installation

NixOS 24.11 added support for launching Hyprland with [Universal Wayland Session Manager](https://github.com/Vladimir-csp/uwsm) (UWSM) and is the recommended way to launch Hyprland as it neatly integrates with [Systemd](Systemd.md). [Options for configuring UWSM may be found here](UWSM.md). Also see the Hyprland wiki [page for UWSM here](https://wiki.hypr.land/Useful-Utilities/Systemd-start/#uwsm).

`/etc/nixos/configuration.nix`
```nix
{
  programs.hyprland = {
    enable = true;
    withUWSM = true; # recommended for most users
    xwayland.enable = true; # Xwayland can be disabled.
  };
}
```

> **Warning:** If you use the Home Manager module, make sure to disable systemd integration, as it conflicts with UWSM.
>
> `/etc/nixos/home.nix`
> ```nix
> wayland.windowManager.hyprland.systemd.enable = false;
> ```

### Nix on Non-NixOS Systems

If you use the Nix package manager on-top of a non-NixOS distribution then Hyprland can still be installed (albeit with less support than the NixOS module).

Firstly, enable [flakes](Flakes.md) in your Nix installation. Then install Hyprland through `nix profile`:

```console
$ nix profile install nixpkgs#hyprland
```

In order for Hyprland to find graphics drivers on a non-NixOS system, you will need to install [nixGL](Nixpkgs_with_OpenGL_on_non-NixOS.md):

```console
$ nix profile install github:nix-community/nixGL --impure
```

Now you can run Hyprland by invoking it with NixGL:

```console
$ nixGL Hyprland
```

#### Hypr Ecosystem

You may also be interested in the Hypr project's collection of tools:

- **hyprlock**: Hyprland's GPU-accelerated screen locking utility.
- **hypridle**: Hyprland's idle daemon.
- [hyprpaper](Hyprpaper.md): Hyprland's wallpaper utility.
- **hyprsunset**: Application to enable a blue-light filter on Hyprland.
- **hyprpicker**: Wayland color picker that does not suck.
- **hyprpolkitagent**: Polkit authentication agent written in QT/QML.

All official Hypr\* programs are listed in the project's [wiki page](https://wiki.hypr.land/Hypr-Ecosystem/) along with documentation.

### Hyprland Flake

> **Warning:** Installing Hyprland through a Nix flake will require the system to recompile Hyprland and all of its dependencies each time it updates. To avoid this, setup [Hyprland's Cachix settings](Hyprland.md#cachix) before adding Hyprland as a flake input.

If you wish to run a development version of Hyprland, you can easily do so by adding its flake to your flake inputs as demonstrated below:

`flake.nix`
```nix
{
  inputs.hyprland.url = "github:hyprwm/Hyprland";
  # ...

  outputs = {nixpkgs, ...} @ inputs: {
    nixosConfigurations.YOUR_HOSTNAME = nixpkgs.lib.nixosSystem {
      specialArgs = { inherit inputs; }; # this is the important part
      modules = [
        ./configuration.nix
        # ...
      ];
    };
  };
}
```

`configuration.nix`
```nix
{inputs, pkgs, ...}: {
  programs.hyprland = {
    enable = true;
    # set the flake package
    package = inputs.hyprland.packages.${pkgs.stdenv.hostPlatform.system}.hyprland;
    # make sure to also set the portal package, so that they are in sync
    portalPackage = inputs.hyprland.packages.${pkgs.stdenv.hostPlatform.system}.xdg-desktop-portal-hyprland;
  };
}
```

If you experience performance drops in video games or graphics tools like Blender on stable NixOS, then it's likely a [Mesa](Mesa.md) version mismatch with Hyprland and the rest of your system. This can be fixed by substituting the system's mesa package with Hyprland's own.

`configuration.nix`
```nix
{pkgs, inputs, ...}: let
  pkgs-unstable = inputs.hyprland.inputs.nixpkgs.legacyPackages.${pkgs.stdenv.hostPlatform.system};
in {
  hardware.graphics = {
    package = pkgs-unstable.mesa;

    # if you also want 32-bit support (e.g for Steam)
    enable32Bit = true;
    package32 = pkgs-unstable.pkgsi686Linux.mesa;
  };
}
```

#### Cachix

If you use the Hyprland flake, you'll have to rebuild Hyprland as well as any of its dependencies (mesa, ffmpeg, etc). To avoid this, use the [Cachix cache](https://app.cachix.org/cache/hyprland) provided by Hyprland to supplement any dependency not supplied by Hydra. Note that the setting has to be enabled **before** using the Hyprland flake package (meaning you should rebuild at least once before adding the flake input).

`configuration.nix`
```nix
{
  nix.settings = {
    substituters = ["https://hyprland.cachix.org"];
    trusted-public-keys = ["hyprland.cachix.org-1:a7pgxzMz7+chwVL3/pzj6jIBMioiJM7ypFP8PwtkuGc="];
  };
}
```

### Screensharing

`configuration.nix`
```nix
{
  xdg.portal = {
    enable = true;
    extraPortals = with pkgs; [ xdg-desktop-portal-hyprland ];
  };
}
```

### Display Manager Support

By default, Hyprland does not come with a [display manager](Wayland.md#display-managers) and does not advertise support for one. Though one can start hyprland directly from tty with `start-hyprland` or with `uwsm start select`, some display managers packaged in NixOS are compatible including but may not be limited to:

- [SDDM](SDDM.md)
- [GDM](GDM.md)
- [Greetd](Greetd.md) (especially with ReGreet)
- [Ly](https://codeberg.org/fairyglade/ly) (not recommended, but works)

## Configuration

On first run, Hyprland will create an example configuration file with auto-generated defaults in `$XDG_CONFIG_HOME/hypr/hyprland.lua`, if a configuration file does not already exist. The example configuration that is installed can be found in the [project's git repository](https://github.com/hyprwm/Hyprland/blob/main/example/hyprland.lua).

Note that the default example configuration includes bindings that require programs that are not installed by default, for example: `hyprshutdown` for graceful shutdown, [`brightnessctl`](Backlight.md) for the keyboard's screen brightness control keys, and [`kitty`](Kitty.md) for the terminal key binding. It is the responsibility of the end-user to install the packages that are required by their configuration file to their system, whether it is the Hyprland example configuration or their own.

### Using [Home Manager](Home_Manager.md)

Home Manager allows for declarative configuration of Hyprland using Nix syntax. Entries with the same key should be written as lists. Variables’ and colors’ names should be quoted.

Find additional options under [Home Manager - wayland.windowManager.hyprland](https://nix-community.github.io/home-manager/options.xhtml#opt-wayland.windowManager.hyprland.enable). Also, see the [Hyprland Page for Home Manager](https://wiki.hypr.land/Nix/Hyprland-on-Home-Manager/) for more examples.

Since version 0.55 Hyprlang has been deprecated for and since version 0.56 replaced by Lua as a configuration language, which allows for more flexibility. The following shows a configuration in nix for the new Lua configuration. An old (written in nix) Hyprlang style configuration can be found below the Lua one.

`/etc/nixos/home.nix`
```nix
wayland.windowManager.hyprland = {
    systemd.enable = false;
    settings = {
      config = {
        decoration = {
          shadow = {
            offset = "0 5";
            color = "rgba(00000099)";
          };
        };
      };

      mod = {
        _var = "SUPER";
      };

      bind = [
        # Execute Rofi with only the SUPER key
        {
        _args = [
            (lib.generators.mkLuaInline "mod .. \" + Super_L\"")
            (lib.generators.mkLuaInline "hl.dsp.exec_cmd(\"pkill rofi || rofi -show drun\")")
          ];
        }
        {
        _args = [
            (lib.generators.mkLuaInline "mod .. \" + F\"")
            (lib.generators.mkLuaInline "hl.dsp.exec_cmd(\"librewolf\")")
          ];
        }
        {
        _args = [
            "CONTROL + ALT + T"
            (lib.generators.mkLuaInline "hl.dsp.exec_cmd(\"wezterm\")")
          ];
        }
        # mouse movements
        {
        _args = [
            (lib.generators.mkLuaInline "mod .. \" + mouse:272\"")
            (lib.generators.mkLuaInline "hl.dsp.window.drag()")
            { mouse = true; }
          ];
        }
        {
        _args = [
            (lib.generators.mkLuaInline "mod .. \" + mouse:273\"")
            (lib.generators.mkLuaInline "hl.dsp.window.resize()")
            { mouse = true; }
          ];
        }
        {
        _args = [
            (lib.generators.mkLuaInline "mod .. \" + ALT + mouse:272\"")
            (lib.generators.mkLuaInline "hl.dsp.window.resize()")
            { mouse = true; }
          ];
        }
      ];

      # Startup Apps
      on = {
        _args = [
          "hyprland.start"
          (lib.generators.mkLuaInline "function()\n  hl.exec_cmd(\"hyprpanel\")\nend")
        ];
      };
    };
  };
```

`/etc/nixos/home.nix`
```nix
wayland.windowManager.hyprland = {
  systemd.enable = false;
  configType = "hyprlang"; # Since config.home.stateVersion = 26.05, Lua is the default output of the Home-Manager Module, so this variable should be set
  settings = {
    decoration = {
      shadow_offset = "0 5";
      "col.shadow" = "rgba(00000099)";
    };

    "$mod" = "SUPER";

    bind = [
      # Execute Rofi with only the SUPER key
      "$mod, Super_L, exec, pkill rofi || rofi -show drun"

      "$mod, F, exec, librewolf"

      "CONTROL ALT, T, exec, wezterm"
    ];

    # Startup Apps
    exec-once = [
      "hyprpanel"
    ];

    bindm = [
      # mouse movements
      "$mod, mouse:272, movewindow"
      "$mod, mouse:273, resizewindow"
      "$mod ALT, mouse:272, resizewindow"
    ];
  };
};
```

### Using symlinks and Home Manager

`home.nix`
```nix
xdg.configFile."hypr" = {
    source = config.lib.file.mkOutOfStoreSymlink "${dotfiles}/hypr";
    force = true;
    recursive = true;
};
```

This will create a symlink between ~/.config/hypr and your nixos config location.

## Plugin Support

Hyprland boasts a growing plugin ecosystem that extends the functionality of the compositor such as adding support for window decorations or a GNOME-like workspaces design. However, hyprpm is unsupported on NixOS due to the way Hyprland is built.

The [Home Manager](Home_Manager.md) module for Hyprland should be used instead:

`/etc/nixos/home.nix`
```nix
{
  wayland.windowManager.hyprland.plugins = [
    pkgs.hyprlandPlugins.PLUGIN_NAME
  ];
}
```

[hyprland-plugins](https://github.com/hyprwm/hyprland-plugins) is a repository of first-party plugins. If you wish to use these plugins it is recommended to use the Hyprland flake instead of the Nixpkgs version, and to use the [Home Manager](Home_Manager.md) module for configuration.

Add the flake into your flake inputs:

`flake.nix`
```nix
{
  inputs = {
    hyprland.url = "github:hyprwm/Hyprland";

    hyprland-plugins = {
      url = "github:hyprwm/hyprland-plugins";
      inputs.hyprland.follows = "hyprland"; # Prevents version mismatch.
    };

    # ...
  }
}
```

Then, add the plugin using the hyprland-plugins input:

`/etc/nixos/home.nix or ~/.config/home-manager/home.nix`
```nix
{inputs, pkgs, ...}: {
  wayland.windowManager.hyprland = {
    enable = true;

    plugins = [
      inputs.hyprland-plugins.packages.${pkgs.stdenv.hostPlatform.system}.PLUGIN_NAME
    ];
  };
}
```

[List of plugins](https://github.com/hyprland-community/awesome-hyprland#plugins)

## Troubleshooting

### Swaylock/Waylock

If swaylock/waylock cannot be unlocked with the correct password:

`security.pam.services.swaylock = {};`(or `waylock` repsectively)

### Electron applications defaulting to X11 rather than Wayland

Set the environment variable `NIXOS_OZONE_WL` to "1" in your NixOS configuration:

`configuration.nix`
```nix
{
  environment.sessionVariables.NIXOS_OZONE_WL = "1";
}
```

### Theme Support

To make themes consistent in Hyprland, you can either use Home Manager like this:

`/etc/nixos/home.nix or ~/.config/home-manager/home.nix`
```nix
{
  home.pointerCursor = {
    gtk.enable = true;
    # x11.enable = true;
    package = pkgs.bibata-cursors;
    name = "Bibata-Modern-Classic";
    size = 16;
  };

  gtk = {
    enable = true;

    theme = {
      package = pkgs.flat-remix-gtk;
      name = "Flat-Remix-GTK-Grey-Darkest";
    };

    iconTheme = {
      package = pkgs.adwaita-icon-theme;
      name = "Adwaita";
    };

    font = {
      name = "Sans";
      size = 11;
    };
  };
}
```

or set themes using dconf in your Hyprland configuration file:

`hyprland.conf`
```ini
exec-once = dconf write /org/gnome/desktop/interface/gtk-theme "'Adwaita'"
exec-once = dconf write /org/gnome/desktop/interface/icon-theme "'Flat-Remix-Red-Dark'"
exec-once = dconf write /org/gnome/desktop/interface/document-font-name "'Noto Sans Medium 11'"
exec-once = dconf write /org/gnome/desktop/interface/font-name "'Noto Sans Medium 11'"
exec-once = dconf write /org/gnome/desktop/interface/monospace-font-name "'Noto Sans Mono Medium 11'"
```

You may also install graphical tools such as gnome tweaks or nwg-look to set the themes manually.

## See also

- [Hyprland Website](https://hypr.land/)
- [The official documentation](https://wiki.hypr.land/)
- [Hyprland Github Page](https://github.com/hyprwm/Hyprland/)
- [Community-maintained list of tools, plugins and extensions](https://github.com/hyprland-community/awesome-hyprland)
