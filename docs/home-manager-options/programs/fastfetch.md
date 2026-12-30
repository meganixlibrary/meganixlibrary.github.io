---
title: "programs.fastfetch"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/fastfetch.html"
license: "MIT"
options: 3
---

# programs.fastfetch

## `programs.fastfetch.enable`

Whether to enable Fastfetch.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/fastfetch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fastfetch.nix)

## `programs.fastfetch.package`

The fastfetch package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.fastfetch
```

**Declared in:** [home-manager/modules/programs/fastfetch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fastfetch.nix)

## `programs.fastfetch.settings`

Configuration written to `$XDG_CONFIG_HOME/fastfetch/config.jsonc`. See <https://github.com/fastfetch-cli/fastfetch/wiki/Json-Schema> for the documentation.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  logo = {
    source = "nixos_small";
    padding = {
      right = 1;
    };
  };
  display = {
    size = {
      binaryPrefix = "si";
    };
    color = "blue";
    separator = "  ";
  };
  modules = [
    {
      type = "datetime";
      key = "Date";
      format = "{1}-{3}-{11}";
    }
    {
      type = "datetime";
      key = "Time";
      format = "{14}:{17}:{20}";
    }
    "break"
    "player"
    "media"
  ];
};
```

**Declared in:** [home-manager/modules/programs/fastfetch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fastfetch.nix)
