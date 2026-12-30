---
title: "programs.ahoviewer"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ahoviewer.html"
license: "MIT"
options: 4
---

# programs.ahoviewer

## `programs.ahoviewer.enable`

Whether to enable ahoviewer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ahoviewer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ahoviewer.nix)

## `programs.ahoviewer.package`

The ahoviewer package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.ahoviewer
```

**Declared in:** [home-manager/modules/programs/ahoviewer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ahoviewer.nix)

## `programs.ahoviewer.config`

Configuration settings for ahoviewer. All the available options can be found editing the preferences in the GUI and looking at \$XDG_CONFIG_HOME/ahoviewer/ahoviewer.cfg

**Type:** `string or absolute path`

**Default:**

```nix
""
```

**Example:**

```nix
''
  ZoomMode = "M";
  Geometry :
  {
      x = 964;
      y = 574;
      w = 948;
      h = 498;
  };
  BooruWidth = 382;
  TagViewPosition = 318;
  SmartNavigation = true;
  StoreRecentFiles = false;
  RememberLastFile = false;
  SaveThumbnails = false;
  AutoOpenArchive = false;
  BooruBrowserVisible = true;
''
```

**Declared in:** [home-manager/modules/programs/ahoviewer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ahoviewer.nix)

## `programs.ahoviewer.plugins`

List of plugins for ahoviewer.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/ahoviewer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ahoviewer.nix)
