---
title: "programs.hyprland-qt-support"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/hyprland-qt-support.html"
license: "MIT"
options: 3
---

# programs.hyprland-qt-support

## `programs.hyprland-qt-support.enable`

Whether to enable Hyprland Qt support, a Qt6 QML style provider for hypr\* apps.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/hyprland-qt-support.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprland-qt-support.nix)

## `programs.hyprland-qt-support.package`

The hyprland-qt-support package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.hyprland-qt-support
```

**Declared in:** [home-manager/modules/programs/hyprland-qt-support.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprland-qt-support.nix)

## `programs.hyprland-qt-support.settings`

Hyprland Qt Support configuration written in Nix. See <https://wiki.hypr.land/Hypr-Ecosystem/hyprland-qt-support/> for more examples.

**Type:** `Hyprland configuration value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  roundness = 1;
  border_width = 1;
  reduce_motion = false;
}
```

**Declared in:** [home-manager/modules/programs/hyprland-qt-support.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprland-qt-support.nix)
