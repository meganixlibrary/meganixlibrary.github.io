---
title: "services.way-displays"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/way-displays.html"
license: "MIT"
options: 4
---

# services.way-displays

## `services.way-displays.enable`

Whether to enable way-displays.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/way-displays.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/way-displays.nix)

## `services.way-displays.package`

The way-displays package to use.

**Type:** `package`

**Default:**

```nix
pkgs.way-displays
```

**Declared in:** [home-manager/modules/services/way-displays.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/way-displays.nix)

## `services.way-displays.settings`

The way-displays configuration written to `$XDG_CONFIG_HOME/way-displays/cfg.yml`. See <https://github.com/alex-courtis/way-displays/wiki/Configuration> for a description of available options.

When `null` a configuration file is not generated, which allows way-displays to write its own configuration.

**Type:** `null or YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ORDER = [
    "DP-2"
    "Monitor Maker ABC123"
    "!^my_regex_here[0-9]+"
    "'!.*$'"
  ];
  SCALING = false;
  MODE = [
    {
      NAME_DESC = "HDMI-A-1";
      WIDTH = 1920;
      HEIGHT = 1080;
      HZ = 60;
    }
  ];
  TRANSFORM = [
    {
      NAME_DESC = "eDP-1"
      TRANSFORM = "FLIPPED-90";
    }
  ];
};
```

**Declared in:** [home-manager/modules/services/way-displays.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/way-displays.nix)

## `services.way-displays.systemdTarget`

Systemd target to bind to.

**Type:** `string`

**Default:**

```nix
config.wayland.systemd.target
```

**Declared in:** [home-manager/modules/services/way-displays.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/way-displays.nix)
