---
title: "programs.fuzzel"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/fuzzel.html"
license: "MIT"
options: 3
---

# programs.fuzzel

## `programs.fuzzel.enable`

Whether to enable fuzzel.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/fuzzel.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fuzzel.nix)

## `programs.fuzzel.package`

The fuzzel package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.fuzzel
```

**Declared in:** [home-manager/modules/programs/fuzzel.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fuzzel.nix)

## `programs.fuzzel.settings`

Configuration for fuzzel written to `$XDG_CONFIG_HOME/fuzzel/fuzzel.ini`. See `fuzzel.ini(5)` for a list of available options.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  main = {
    terminal = "${pkgs.foot}/bin/foot";
    layer = "overlay";
  };
  colors.background = "ffffffff";
}
```

**Declared in:** [home-manager/modules/programs/fuzzel.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fuzzel.nix)
