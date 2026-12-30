---
title: "programs.mc"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mc.html"
license: "MIT"
options: 7
---

# programs.mc

## `programs.mc.enable`

Whether to enable Midnight Commander.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mc.nix)

## `programs.mc.package`

The mc package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.mc
```

**Declared in:** [home-manager/modules/programs/mc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mc.nix)

## `programs.mc.extensionSettings`

Settings for `mc/mc.ext.ini` file. This setting completely replaces the default `/etc/mc/mc.ext.ini`.

Midnight Commander does not merge this file with the system default, so you should copy the original if you want to preserve default behavior and add your changes there.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  EPUB = {
    Open = "fbreader %f &";
    Shell = ".epub";
  };
}
```

**Declared in:** [home-manager/modules/programs/mc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mc.nix)

## `programs.mc.fileHighlightSettings`

Settings for `mc/filehighlight.ini` file. This setting completely replaces the default `/etc/mc/filehighlight.ini`.

Midnight Commander does not merge this file with the system default, so you should copy the original if you want to preserve default behavior and add your changes there.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  lua = {
    extensions = "lua;luac";
  };
}
```

**Declared in:** [home-manager/modules/programs/mc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mc.nix)

## `programs.mc.keymapSettings`

Settings for `mc/mc.keymap` file.

Any missing settings will fall back to the system default.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  panel = {
    Up = "up;ctrl-k";
  };
}
```

**Declared in:** [home-manager/modules/programs/mc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mc.nix)

## `programs.mc.panelsSettings`

Settings for `mc/panels` file.

Any missing settings will fall back to the system default.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Dirs = {
    current_is_left = false;
    other_dir = "/home";
  };
}
```

**Declared in:** [home-manager/modules/programs/mc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mc.nix)

## `programs.mc.settings`

Settings for `mc/ini` file.

Any missing settings will fall back to the system default.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Panels = {
    show_dot_files = false;
  };
}
```

**Declared in:** [home-manager/modules/programs/mc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mc.nix)
