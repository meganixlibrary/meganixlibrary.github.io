---
title: "services.dwm-status"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/dwm-status.html"
license: "MIT"
options: 4
---

# services.dwm-status

## `services.dwm-status.enable`

Whether to enable dwm-status user service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/dwm-status.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/dwm-status.nix)

## `services.dwm-status.package`

The dwm-status package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dwm-status
```

**Example:**

```nix
pkgs.dwm-status.override { enableAlsaUtils = false; }
```

**Declared in:** [home-manager/modules/services/dwm-status.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/dwm-status.nix)

## `services.dwm-status.extraConfig`

Extra config of dwm-status.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  separator = "#";

  battery = {
    notifier_levels = [ 2 5 10 15 20 ];
  };

  time = {
    format = "%H:%M";
  };
}
```

**Declared in:** [home-manager/modules/services/dwm-status.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/dwm-status.nix)

## `services.dwm-status.order`

List of enabled features in order.

**Type:** `list of (one of "audio", "backlight", "battery", "cpu_load", "network", "time")`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/services/dwm-status.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/dwm-status.nix)
