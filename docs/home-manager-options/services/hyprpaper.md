---
title: "services.hyprpaper"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/hyprpaper.html"
license: "MIT"
options: 5
---

# services.hyprpaper

## `services.hyprpaper.enable`

Whether to enable Hyprpaper, Hyprland's wallpaper daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/hyprpaper.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprpaper.nix)

## `services.hyprpaper.package`

The hyprpaper package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.hyprpaper
```

**Declared in:** [home-manager/modules/services/hyprpaper.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprpaper.nix)

## `services.hyprpaper.importantPrefixes`

List of prefix of attributes to source at the top of the config.

**Type:** `list of string`

**Default:**

```nix
[
  "$"
  "monitor"
]
```

**Example:**

```nix
[
  "$"
]
```

**Declared in:** [home-manager/modules/services/hyprpaper.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprpaper.nix)

## `services.hyprpaper.settings`

hyprpaper configuration written in Nix. Entries with the same key should be written as lists. Variables' and colors' names should be quoted. See <https://wiki.hypr.land/Hypr-Ecosystem/hyprpaper/> for more examples.

**Type:** `Hyprpaper configuration value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  splash = false;
  wallpaper = [
    {
      fit_mode = "tile";
      monitor = "DP-3";
      path = "/share/wallpapers/buttons.png";
    }
    {
      monitor = "DP-1";
      path = "/share/wallpapers/cat_pacman.png";
    }
  ];
}
```

**Declared in:** [home-manager/modules/services/hyprpaper.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprpaper.nix)

## `services.hyprpaper.systemdTarget`

Systemd target to bind to.

**Type:** `string`

**Default:**

```nix
config.wayland.systemd.target
```

**Example:**

```nix
"hyprland-session.target"
```

**Declared in:** [home-manager/modules/services/hyprpaper.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprpaper.nix)
