---
title: "programs.grep"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/grep.html"
license: "MIT"
options: 3
---

# programs.grep

## `programs.grep.enable`

Whether to enable `grep`..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/grep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/grep.nix)

## `programs.grep.package`

The grep package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.gnugrep
```

**Declared in:** [home-manager/modules/programs/grep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/grep.nix)

## `programs.grep.colors`

Settings for `GREP_COLORS`

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  error = "01;31";
}
```

**Declared in:** [home-manager/modules/programs/grep.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/grep.nix)
