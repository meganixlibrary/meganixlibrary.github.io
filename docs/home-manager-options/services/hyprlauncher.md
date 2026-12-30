---
title: "services.hyprlauncher"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/hyprlauncher.html"
license: "MIT"
options: 3
---

# services.hyprlauncher

## `services.hyprlauncher.enable`

Whether to enable hyprlauncher.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/hyprlauncher.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprlauncher.nix)

## `services.hyprlauncher.package`

The hyprlauncher package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.hyprlauncher
```

**Declared in:** [home-manager/modules/services/hyprlauncher.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprlauncher.nix)

## `services.hyprlauncher.settings`

Configuration settings for hyprlauncher. All the available options can be found here: <https://wiki.hypr.land/Hypr-Ecosystem/hyprlauncher/#config>

**Type:** `Hyprland configuration value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  cache = {
    enabled = true;
  };
  finders = {
    desktop_icons = true;
    math_prefix = "=";
  };
  general = {
    grab_focus = true;
  };
  ui = {
    window_size = "400 260";
  };
}
```

**Declared in:** [home-manager/modules/services/hyprlauncher.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprlauncher.nix)
