---
title: "programs.gcc"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/gcc.html"
license: "MIT"
options: 3
---

# programs.gcc

## `programs.gcc.enable`

Whether to enable `gcc`..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gcc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gcc.nix)

## `programs.gcc.package`

The gcc package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.gcc
```

**Declared in:** [home-manager/modules/programs/gcc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gcc.nix)

## `programs.gcc.colors`

Settings for `GCC_COLORS`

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

**Declared in:** [home-manager/modules/programs/gcc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gcc.nix)
