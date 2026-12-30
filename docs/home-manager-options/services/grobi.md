---
title: "services.grobi"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/grobi.html"
license: "MIT"
options: 3
---

# services.grobi

## `services.grobi.enable`

Whether to enable the grobi display setup daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/grobi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/grobi.nix)

## `services.grobi.package`

The grobi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.grobi
```

**Declared in:** [home-manager/modules/services/grobi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/grobi.nix)

## `services.grobi.settings`

Configuration written to `$XDG_CONFIG_HOME/grobi.conf`. The `rules` list is evaluated from top to bottom, and processing stops after the first matching rule.

See <https://github.com/fd0/grobi/blob/master/doc/grobi.conf> for available settings.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  execute_after = [ "setxkbmap dvorak" ];
  on_failure = [ "notify-send 'Grobi failed'" ];
  rules = [
    {
      name = "Home";
      outputs_connected = [ "DP-2" ];
      configure_single = "DP-2";
      primary = "DP-2";
      atomic = true;
      execute_after = [
        "${lib.getExe pkgs.xrandr} --dpi 96"
        "${pkgs.xmonad-with-packages}/bin/xmonad --restart"
      ];
    }
  ];
}
```

**Declared in:** [home-manager/modules/services/grobi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/grobi.nix)
