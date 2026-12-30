---
title: "programs.hyfetch"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/hyfetch.html"
license: "MIT"
options: 3
---

# programs.hyfetch

## `programs.hyfetch.enable`

Whether to enable hyfetch.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/hyfetch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyfetch.nix)

## `programs.hyfetch.package`

The hyfetch package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hyfetch
```

**Declared in:** [home-manager/modules/programs/hyfetch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyfetch.nix)

## `programs.hyfetch.settings`

JSON configuration for HyFetch.

Configuration written to `$XDG_CONFIG_HOME/hyfetch.json` on Linux or `~/Library/Application Support/hyfetch.json` on Darwin.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  color_align = {
    mode = "horizontal";
  };
  mode = "rgb";
  preset = "rainbow";
}
```

**Declared in:** [home-manager/modules/programs/hyfetch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyfetch.nix)
