---
title: "programs.hyprlock"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/hyprlock.html"
license: "MIT"
options: 6
---

# programs.hyprlock

## `programs.hyprlock.enable`

Whether to enable Hyprlock, Hyprland's GPU-accelerated lock screen utility.

Note that PAM must be configured to enable hyprlock to perform authentication. The package installed through home-manager will *not* be able to unlock the session without this configuration.

On NixOS, it can be enabled using:

```nix
security.pam.services.hyprlock = {};
```

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/hyprlock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprlock.nix)

## `programs.hyprlock.package`

The hyprlock package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.hyprlock
```

**Declared in:** [home-manager/modules/programs/hyprlock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprlock.nix)

## `programs.hyprlock.extraConfig`

Extra configuration lines to add to `~/.config/hypr/hyprlock.conf`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/hyprlock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprlock.nix)

## `programs.hyprlock.importantPrefixes`

List of prefix of attributes to source at the top of the config.

**Type:** `list of string`

**Default:**

```nix
[
  "$"
  "bezier"
  "monitor"
  "size"
]
```

**Declared in:** [home-manager/modules/programs/hyprlock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprlock.nix)

## `programs.hyprlock.settings`

Hyprlock configuration written in Nix. Entries with the same key should be written as lists. Variables' and colors' names should be quoted. See <https://wiki.hypr.land/Hypr-Ecosystem/hyprlock/> for more examples.

**Type:** `Hyprlock configuration value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  general = {
    hide_cursor = true;
    ignore_empty_input = true;
  };

  animations = {
    enabled = true;
    fade_in = {
      duration = 300;
      bezier = "easeOutQuint";
    };
    fade_out = {
      duration = 300;
      bezier = "easeOutQuint";
    };
  };

  background = [
    {
      path = "screenshot";
      blur_passes = 3;
      blur_size = 8;
    }
  ];

  input-field = [
    {
      size = "200, 50";
      position = "0, -80";
      monitor = "";
      dots_center = true;
      fade_on_empty = false;
      font_color = "rgb(202, 211, 245)";
      inner_color = "rgb(91, 96, 120)";
      outer_color = "rgb(24, 25, 38)";
      outline_thickness = 5;
      placeholder_text = '\'<span foreground="##cad3f5">Password...</span>'\';
      shadow_passes = 2;
    }
  ];
}
```

**Declared in:** [home-manager/modules/programs/hyprlock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprlock.nix)

## `programs.hyprlock.sourceFirst`

Whether to enable putting source entries at the top of the configuration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/hyprlock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprlock.nix)
