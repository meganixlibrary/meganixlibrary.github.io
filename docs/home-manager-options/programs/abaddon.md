---
title: "programs.abaddon"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/abaddon.html"
license: "MIT"
options: 3
---

# programs.abaddon

## `programs.abaddon.enable`

Whether to enable abaddon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/abaddon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/abaddon.nix)

## `programs.abaddon.package`

The abaddon package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.abaddon
```

**Declared in:** [home-manager/modules/programs/abaddon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/abaddon.nix)

## `programs.abaddon.settings`

Configuration settings for abaddon. All the available options can be found here: <https://github.com/uowuo/abaddon?tab=readme-ov-file#settings>

These settings are written to the world-readable Nix store, so avoid putting a Discord login token in `discord.token`. Abaddon rewrites `abaddon.ini` when it exits, which replaces the file Home Manager manages, so if you log in from Abaddon's Discord menu, consider leaving this option empty and letting Abaddon manage `abaddon.ini`.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  discord = {
    autoconnect = true;
  };
  gui = {
    alt_menu = true;
    animations = false;
    hide_to_tray = true;
    stock_emojis = false;
  };
  notifications = {
    enabled = false;
  };
  windows = {
    hideconsole = true;
  };
}
```

**Declared in:** [home-manager/modules/programs/abaddon.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/abaddon.nix)
