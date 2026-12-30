---
title: "programs.freetube"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/freetube.html"
license: "MIT"
options: 3
---

# programs.freetube

## `programs.freetube.enable`

Whether to enable FreeTube, a YT client for Windows, Mac, and Linux.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/freetube.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/freetube.nix)

## `programs.freetube.package`

The freetube package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.freetube
```

**Declared in:** [home-manager/modules/programs/freetube.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/freetube.nix)

## `programs.freetube.settings`

Configuration settings for FreeTube.

All configurable options can be deduced by enabling them through the GUI and observing the changes in `settings.db`.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  allowDashAv1Formats = true;
  baseTheme = "catppuccinMocha";
  checkForUpdates = false;
  defaultQuality = "1080";
}
```

**Declared in:** [home-manager/modules/programs/freetube.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/freetube.nix)
