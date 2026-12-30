---
title: "services.fnott"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/fnott.html"
license: "MIT"
options: 5
---

# services.fnott

## `services.fnott.enable`

Whether to enable fnott, a lightweight Wayland notification daemon for wlroots-based compositors .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/fnott.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/fnott.nix)

## `services.fnott.package`

The fnott package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fnott
```

**Declared in:** [home-manager/modules/services/fnott.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/fnott.nix)

## `services.fnott.configFile`

Path to the configuration file read by fnott.

Note that environment variables in the path won't be properly expanded.

The configuration specified under [`services.fnott.settings`](#servicesfnottsettings) will be generated and written to `$XDG_CONFIG_HOME/fnott/fnott.ini` regardless of this option. This allows using a mutable configuration file generated from the immutable one, useful in scenarios where live reloading is desired.

**Type:** `string or absolute path`

**Default:**

```nix
"$XDG_CONFIG_HOME/fnott/fnott.ini"
```

**Declared in:** [home-manager/modules/services/fnott.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/fnott.nix)

## `services.fnott.extraFlags`

Extra arguments to use for executing fnott.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-s"
]
```

**Declared in:** [home-manager/modules/services/fnott.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/fnott.nix)

## `services.fnott.settings`

Configuration written to `$XDG_CONFIG_HOME/fnott/fnott.ini`.

See `fnott.ini(5)` for a list of available options and <https://codeberg.org/dnkl/fnott/src/branch/master/fnott.ini> for an example configuration.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  low = {
    timeout = 5;
    title-color = "ffffff";
    title-font = "Dina:weight=bold:slant=italic";
  };
  main = {
    notification-margin = 5;
  };
}
```

**Declared in:** [home-manager/modules/services/fnott.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/fnott.nix)
