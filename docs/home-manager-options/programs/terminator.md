---
title: "programs.terminator"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/terminator.html"
license: "MIT"
options: 3
---

# programs.terminator

## `programs.terminator.enable`

Whether to enable terminator, a tiling terminal emulator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/terminator.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/terminator.nix)

## `programs.terminator.package`

The terminator package to use.

**Type:** `package`

**Default:**

```nix
pkgs.terminator
```

**Declared in:** [home-manager/modules/programs/terminator.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/terminator.nix)

## `programs.terminator.config`

configuration for terminator.

For a list of all possible options refer to the `terminator_config(5)` man page.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  global_config.borderless = true;
  profiles.default.background_color = "#002b36";
}
```

**Declared in:** [home-manager/modules/programs/terminator.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/terminator.nix)
