---
title: "programs.patdiff"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/patdiff.html"
license: "MIT"
options: 3
---

# programs.patdiff

## `programs.patdiff.enable`

Whether to enable the `patdiff` differ. See <https://opensource.janestreet.com/patdiff/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/patdiff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/patdiff.nix)

## `programs.patdiff.enableGitIntegration`

Whether to enable git integration for patdiff.

When enabled, patdiff will be configured as git's external diff tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/patdiff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/patdiff.nix)

## `programs.patdiff.package`

The patdiff package to use.

**Type:** `package`

**Default:**

```nix
pkgs.patdiff
```

**Declared in:** [home-manager/modules/programs/patdiff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/patdiff.nix)
