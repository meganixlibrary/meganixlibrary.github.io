---
title: "programs.i3status"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/i3status.html"
license: "MIT"
options: 8
---

# programs.i3status

## `programs.i3status.enable`

Whether to enable i3status.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/i3status.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/i3status.nix)

## `programs.i3status.enableDefault`

Whether or not to enable the default configuration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/i3status.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/i3status.nix)

## `programs.i3status.package`

The i3status package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.i3status
```

**Declared in:** [home-manager/modules/programs/i3status.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/i3status.nix)

## `programs.i3status.general`

Configuration to add to i3status `config` `general` section. See `i3status(1)` for options.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  colors = true;
  color_good = "#e0e0e0";
  color_degraded = "#d7ae00";
  color_bad = "#f69d6a";
  interval = 1;
}
```

**Declared in:** [home-manager/modules/programs/i3status.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/i3status.nix)

## `programs.i3status.modules`

Modules to add to i3status `config` file. See `i3status(1)` for options.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "disk /" = {
    position = 2;
    settings = {
      format = "/ %avail";
    };
  };
  "volume master" = {
    position = 1;
    settings = {
      device = "pulse:1";
      format = "♪ %volume";
      format_muted = "♪ muted (%volume)";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/i3status.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/i3status.nix)

## `programs.i3status.modules.<name>.enable`

Whether or not to enable this module.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/i3status.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/i3status.nix)

## `programs.i3status.modules.<name>.position`

Position of this module in i3status `order`.

**Type:** `signed integer or floating point number`

**Declared in:** [home-manager/modules/programs/i3status.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/i3status.nix)

## `programs.i3status.modules.<name>.settings`

Configuration to add to this i3status module. See `i3status(1)` for options.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  device = "pulse:1";
  format = "♪ %volume";
  format_muted = "♪ muted (%volume)";
}
```

**Declared in:** [home-manager/modules/programs/i3status.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/i3status.nix)
