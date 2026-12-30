---
title: "services.wob"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/wob.html"
license: "MIT"
options: 4
---

# services.wob

## `services.wob.enable`

Whether to enable wob.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/wob.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wob.nix)

## `services.wob.package`

The wob package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.wob
```

**Declared in:** [home-manager/modules/services/wob.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wob.nix)

## `services.wob.settings`

Configuration written to `$XDG_CONFIG_HOME/wob/wob.ini`. See `wob.ini(5)` for documentation.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "" = {
    border_size = 10;
    height = 50;
  };
  "output.foo" = {
    name = "DP-1";
  };
  "style.muted" = {
    background_color = "032cfc";
  };
}
```

**Declared in:** [home-manager/modules/services/wob.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wob.nix)

## `services.wob.systemd`

Whether to enable systemd service and socket for wob.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/wob.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wob.nix)
