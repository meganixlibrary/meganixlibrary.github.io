---
title: "programs.tray-tui"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/tray-tui.html"
license: "MIT"
options: 3
---

# programs.tray-tui

## `programs.tray-tui.enable`

Whether to enable tray-tui.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tray-tui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tray-tui.nix)

## `programs.tray-tui.package`

The tray-tui package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.tray-tui
```

**Declared in:** [home-manager/modules/programs/tray-tui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tray-tui.nix)

## `programs.tray-tui.settings`

Configuration settings for tray-tui. All the available options can be found here: <https://github.com/Levizor/tray-tui/blob/main/config_example.toml>

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  columns = 3;
  key_map = {
    down = "focus_down";
    h = "focus_left";
    j = "focus_up";
    k = "focus_down";
    l = "focus_right";
    left = "focus_left";
    right = "focus_right";
    up = "focus_up";
  };
  sorting = false;
}
```

**Declared in:** [home-manager/modules/programs/tray-tui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tray-tui.nix)
