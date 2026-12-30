---
title: "programs.flake-edit"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/flake-edit.html"
license: "MIT"
options: 3
---

# programs.flake-edit

## `programs.flake-edit.enable`

Whether to enable flake-edit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/flake-edit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/flake-edit.nix)

## `programs.flake-edit.package`

The flake-edit package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.flake-edit
```

**Declared in:** [home-manager/modules/programs/flake-edit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/flake-edit.nix)

## `programs.flake-edit.settings`

Configuration written to `$XDG_CONFIG_HOME/flake-edit/config.toml` on Linux or `$HOME/Library/Application Support/flake-edit/config.toml` on Darwin. See <https://github.com/a-kenji/flake-edit#configuration> for documentation.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  follow = {
    aliases = {
      nixpkgs = [
        "nixpkgs-lib"
      ];
    };
    ignore = [
      "systems"
      "crane.flake-utils"
    ];
    max_depth = 1;
    transitive_min = 2;
  };
}
```

**Declared in:** [home-manager/modules/programs/flake-edit.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/flake-edit.nix)
