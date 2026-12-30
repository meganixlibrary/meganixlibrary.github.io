---
title: "programs.onlyoffice"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/onlyoffice.html"
license: "MIT"
options: 3
---

# programs.onlyoffice

## `programs.onlyoffice.enable`

Whether to enable onlyoffice.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/onlyoffice.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/onlyoffice.nix)

## `programs.onlyoffice.package`

The onlyoffice-desktopeditors package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.onlyoffice-desktopeditors
```

**Declared in:** [home-manager/modules/programs/onlyoffice.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/onlyoffice.nix)

## `programs.onlyoffice.settings`

Configuration settings for Onlyoffice.

All configurable options can be deduced by enabling them through the GUI and observing the changes in ~/.config/onlyoffice/DesktopEditors.conf.

**Type:** `attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  UITheme = "theme-contrast-dark";
  editorWindowMode = false;
  forcedRtl = false;
  maximized = true;
  titlebar = "custom";
}
```

**Declared in:** [home-manager/modules/programs/onlyoffice.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/onlyoffice.nix)
