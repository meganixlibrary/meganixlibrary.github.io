---
title: "programs.home-manager"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/home-manager.html"
license: "MIT"
options: 3
---

# programs.home-manager

## `programs.home-manager.enable`

Whether to enable Home Manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/home-manager.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/home-manager.nix)

## `programs.home-manager.package`

The `home-manager` package.

**Type:** `package` (read only)

**Default:**

```nix
pkgs.callPackage ../../home-manager { inherit (config.programs.home-manager) path; };
```

**Declared in:** [home-manager/modules/programs/home-manager.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/home-manager.nix)

## `programs.home-manager.path`

The default path to use for Home Manager. When `null`, the `home-manager` channel will be attempted.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"$HOME/devel/home-manager"
```

**Declared in:** [home-manager/modules/programs/home-manager.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/home-manager.nix)
