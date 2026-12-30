---
title: "programs.hwatch"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/hwatch.html"
license: "MIT"
options: 3
---

# programs.hwatch

## `programs.hwatch.enable`

Whether to enable hwatch, a modern alternative to the `watch` command .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/hwatch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hwatch.nix)

## `programs.hwatch.package`

The hwatch package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.hwatch
```

**Declared in:** [home-manager/modules/programs/hwatch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hwatch.nix)

## `programs.hwatch.extraArgs`

Extra command-line arguments to pass to `hwatch`. These will be used to populate the `HWATCH` environment variable.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--exec"
  "--precise"
]
```

**Declared in:** [home-manager/modules/programs/hwatch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hwatch.nix)
