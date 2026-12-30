---
title: "programs.aria2p"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/aria2p.html"
license: "MIT"
options: 3
---

# programs.aria2p

## `programs.aria2p.enable`

Whether to enable aria2p a terminal client for aria2c..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/aria2p.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aria2p.nix)

## `programs.aria2p.package`

The aria2p package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.python3Packages.aria2p
```

**Declared in:** [home-manager/modules/programs/aria2p.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aria2p.nix)

## `programs.aria2p.settings`

Keybinding and color settings for aria2p. Running aria2p generates a default configuration with all the options at `~/.config/aria2p/config.toml`

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  colors = {
    FOCUSED_HEADER = "BLACK NORMAL CYAN";
    METADATA = "WHITE UNDERLINE DEFAULT";
    UI = "WHITE BOLD DEFAULT";
  };
  key_bindings = {
    AUTOCLEAR = "c";
    FILTER = [
      "F4"
      "\\"
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/aria2p.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aria2p.nix)
