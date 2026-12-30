---
title: "programs.rectangle"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/rectangle.html"
license: "MIT"
options: 6
---

# programs.rectangle

## `programs.rectangle.enable`

Whether to enable Rectangle window manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/rectangle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rectangle.nix)

## `programs.rectangle.package`

The rectangle package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.rectangle
```

**Declared in:** [home-manager/modules/programs/rectangle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rectangle.nix)

## `programs.rectangle.defaults`

Rectangle application defaults. Each attribute name is written as a native macOS preference key in Rectangle's plist file.

Written to `~/Library/Preferences/com.knollsoft.Rectangle.plist`.

See <https://github.com/rxhanson/Rectangle> for the available settings and their corresponding preference keys.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  almostMaximizeHeight = 0.9;
  almostMaximizeWidth = 0.9;
  gapSize = 8.0;
  launchOnLogin = true;
  windowSnapping = 1;
}
```

**Declared in:** [home-manager/modules/programs/rectangle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rectangle.nix)

## `programs.rectangle.shortcuts`

Rectangle keyboard shortcuts. Attribute names are Rectangle action identifiers (e.g. `leftHalf`, `rightHalf`, `maximize`). Each value specifies a `keyCode` (macOS virtual key code) and a `modifierFlags` string naming the modifier combination (e.g. `"ctrl+option+command"`).

You can determine keycodes using an app like: <https://manytricks.com/keycodes/>

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  bottomHalf = {
    keyCode = 125;
    modifierFlags = "ctrl+option+command";
  };
  center = {
    keyCode = 8;
    modifierFlags = "ctrl+option+command";
  };
  leftHalf = {
    keyCode = 123;
    modifierFlags = "ctrl+option+command";
  };
  maximize = {
    keyCode = 46;
    modifierFlags = "ctrl+option+command";
  };
  rightHalf = {
    keyCode = 124;
    modifierFlags = "ctrl+option+command";
  };
  topHalf = {
    keyCode = 126;
    modifierFlags = "ctrl+option+command";
  };
}
```

**Declared in:** [home-manager/modules/programs/rectangle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rectangle.nix)

## `programs.rectangle.shortcuts.<name>.keyCode`

macOS virtual key code for this shortcut.

**Type:** `signed integer`

**Declared in:** [home-manager/modules/programs/rectangle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rectangle.nix)

## `programs.rectangle.shortcuts.<name>.modifierFlags`

Modifier key combination for this shortcut. One of:

- `"shift"` (⇧)
- `"ctrl"` (⌃)
- `"option"` (⌥)
- `"ctrl+option"` (⌃⌥)
- `"ctrl+option+shift"` (⌃⌥⇧)
- `"command"` (⌘)
- `"shift+command"` (⇧⌘)
- `"ctrl+option+command"` (⌃⌥⌘)
- `"ctrl+option+shift+command"` (⌃⌥⇧⌘)

**Type:** `signed integer or (one of "command", "ctrl", "ctrl+option", "ctrl+option+command", "ctrl+option+shift", "ctrl+option+shift+command", "option", "shift", "shift+command") convertible to it`

**Declared in:** [home-manager/modules/programs/rectangle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rectangle.nix)
