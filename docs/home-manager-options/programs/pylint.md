---
title: "programs.pylint"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pylint.html"
license: "MIT"
options: 3
---

# programs.pylint

## `programs.pylint.enable`

Whether to enable the pylint Python linter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/pylint.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pylint.nix)

## `programs.pylint.package`

The pylint package to use.

**Type:** `package`

**Default:**

```nix
pkgs.python3Packages.pylint
```

**Declared in:** [home-manager/modules/programs/pylint.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pylint.nix)

## `programs.pylint.settings`

The pylint configuration.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them)`

**Default:**

```nix
{}
```

**Declared in:** [home-manager/modules/programs/pylint.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pylint.nix)
