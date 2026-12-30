---
title: "programs.calibre"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/calibre.html"
license: "MIT"
options: 3
---

# programs.calibre

## `programs.calibre.enable`

Whether to enable calibre.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/calibre.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/calibre.nix)

## `programs.calibre.package`

The calibre package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.calibre
```

**Declared in:** [home-manager/modules/programs/calibre.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/calibre.nix)

## `programs.calibre.plugins`

List of plugins to install for calibre

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/calibre.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/calibre.nix)
