---
title: "programs.feh"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/feh.html"
license: "MIT"
options: 5
---

# programs.feh

## `programs.feh.enable`

Whether to enable feh - a fast and light image viewer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/feh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/feh.nix)

## `programs.feh.package`

The feh package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.feh
```

**Declared in:** [home-manager/modules/programs/feh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/feh.nix)

## `programs.feh.buttons`

Override feh's default mouse button mapping. If you want to disable an action, set its value to null. If you want to bind multiple buttons to an action, set its value to a list. See <https://man.finalrewind.org/1/feh/#BUTTONS_CONFIG_SYNTAX> for default bindings and available commands.

**Type:** `attribute set of (null or string or signed integer or list of (string or signed integer))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  prev_img = [
    3
    "C-3"
  ];
  zoom_in = 4;
  zoom_out = "C-4";
}
```

**Declared in:** [home-manager/modules/programs/feh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/feh.nix)

## `programs.feh.keybindings`

Override feh's default keybindings. If you want to disable a keybinding set its value to null. If you want to bind multiple keys to an action, set its value to a list. See <https://man.finalrewind.org/1/feh/#KEYS_CONFIG_SYNTAX> for default bindings and available commands.

**Type:** `attribute set of (null or string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  prev_img = [
    "h"
    "Left"
  ];
  zoom_in = "plus";
  zoom_out = "minus";
}
```

**Declared in:** [home-manager/modules/programs/feh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/feh.nix)

## `programs.feh.themes`

Define themes for feh. See <https://man.finalrewind.org/1/feh/#THEMES_CONFIG_SYNTAX> for important guidelines and limitations related to theme configuration.

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  booth = [
    "--full-screen"
    "--hide-pointer"
    "--slideshow-delay"
    "20"
  ];
  example = [
    "--info"
    "foo bar"
  ];
  feh = [
    "--image-bg"
    "black"
  ];
  imagemap = [
    "-rVq"
    "--thumb-width"
    "40"
    "--thumb-height"
    "30"
    "--index-info"
    "%n\\n%wx%h"
  ];
  present = [
    "--full-screen"
    "--sort"
    "name"
    "--hide-pointer"
  ];
  webcam = [
    "--multiwindow"
    "--reload"
    "20"
  ];
}
```

**Declared in:** [home-manager/modules/programs/feh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/feh.nix)
