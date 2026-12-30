---
title: "programs.bottom"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/bottom.html"
license: "MIT"
options: 3
---

# programs.bottom

## `programs.bottom.enable`

Whether to enable bottom, a cross-platform graphical process/system monitor with a customizable interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/bottom.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bottom.nix)

## `programs.bottom.package`

The bottom package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.bottom
```

**Declared in:** [home-manager/modules/programs/bottom.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bottom.nix)

## `programs.bottom.settings`

Configuration written to `$XDG_CONFIG_HOME/bottom/bottom.toml`.

See <https://github.com/ClementTsang/bottom/blob/master/sample_configs/default_config.toml> for the default configuration.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  colors = {
    low_battery_color = "red";
  };
  flags = {
    avg_cpu = true;
    temperature_type = "c";
  };
}
```

**Declared in:** [home-manager/modules/programs/bottom.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bottom.nix)
