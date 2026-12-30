---
title: "programs.amoco"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/amoco.html"
license: "MIT"
options: 3
---

# programs.amoco

## `programs.amoco.enable`

Whether to enable amoco.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/amoco.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/amoco.nix)

## `programs.amoco.package`

The amoco package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.amoco
```

**Declared in:** [home-manager/modules/programs/amoco.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/amoco.nix)

## `programs.amoco.config`

Config file for amoco as a Python configuration module.

**Type:** `string or absolute path`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/amoco.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/amoco.nix)
