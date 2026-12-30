---
title: "programs.anup"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/anup.html"
license: "MIT"
options: 3
---

# programs.anup

## `programs.anup.enable`

Whether to enable anup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/anup.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anup.nix)

## `programs.anup.package`

The anup package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.anup
```

**Declared in:** [home-manager/modules/programs/anup.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anup.nix)

## `programs.anup.config`

Config file for anup in RON (Rusty Object Notation) format. Available options can be found by looking at ~/.config/anup/config.ron.

**Type:** `string or absolute path`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/anup.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anup.nix)
