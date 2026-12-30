---
title: "services.hypridle"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/hypridle.html"
license: "MIT"
options: 5
---

# services.hypridle

## `services.hypridle.enable`

Whether to enable Hypridle, Hyprland's idle daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/hypridle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hypridle.nix)

## `services.hypridle.package`

The hypridle package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.hypridle
```

**Declared in:** [home-manager/modules/services/hypridle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hypridle.nix)

## `services.hypridle.importantPrefixes`

List of prefix of attributes to source at the top of the config.

**Type:** `list of string`

**Default:**

```nix
[
  "$"
]
```

**Example:**

```nix
[
  "$"
]
```

**Declared in:** [home-manager/modules/services/hypridle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hypridle.nix)

## `services.hypridle.settings`

Hypridle configuration written in Nix. Entries with the same key should be written as lists. Variables' and colors' names should be quoted. See <https://wiki.hypr.land/Hypr-Ecosystem/hypridle/> for more examples.

**Type:** `Hypridle configuration value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  general = {
    after_sleep_cmd = "hyprctl dispatch dpms on";
    ignore_dbus_inhibit = false;
    lock_cmd = "hyprlock";
  };
  listener = [
    {
      on-timeout = "hyprlock";
      timeout = 900;
    }
    {
      on-resume = "hyprctl dispatch dpms on";
      on-timeout = "hyprctl dispatch dpms off";
      timeout = 1200;
    }
  ];
}
```

**Declared in:** [home-manager/modules/services/hypridle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hypridle.nix)

## `services.hypridle.systemdTarget`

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

**Declared in:** [home-manager/modules/services/hypridle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hypridle.nix)
