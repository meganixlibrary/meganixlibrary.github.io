---
title: "programs.qalculate"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/qalculate.html"
license: "MIT"
options: 3
---

# programs.qalculate

## `programs.qalculate.enable`

Whether to enable Qalculate!, a multi-purpose desktop calculator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/qalculate.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/qalculate.nix)

## `programs.qalculate.package`

The libqalculate package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.libqalculate
```

**Example:**

```nix
pkgs.qalculate-gtk
```

**Declared in:** [home-manager/modules/programs/qalculate.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/qalculate.nix)

## `programs.qalculate.settings`

Configuration written to `$XDG_CONFIG_HOME/qalculate/qalc.cfg`.

Settings are organized into two INI sections:

- `General` — persistence and display preferences (e.g. `save_mode_on_exit`, `colorize`, `precision`).
- `Mode` — active calculator settings that mirror the options accepted by the `set` command in an interactive `qalc` session (e.g. `angle_unit`, `number_base`, `min_deci`).

See `qalc(1)` for the full list of available settings and their accepted values.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  General = {
    colorize = 1;
    precision = 10;
    save_definitions_on_exit = 0;
    save_mode_on_exit = 1;
  };
  Mode = {
    angle_unit = 1;
    calculate_as_you_type = 1;
    max_deci = -1;
    min_deci = 0;
    number_base = 10;
  };
}
```

**Declared in:** [home-manager/modules/programs/qalculate.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/qalculate.nix)
