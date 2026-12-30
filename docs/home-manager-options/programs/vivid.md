---
title: "programs.vivid"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/vivid.html"
license: "MIT"
options: 10
---

# programs.vivid

## `programs.vivid.enable`

Whether to enable vivid.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vivid.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vivid.nix)

## `programs.vivid.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/vivid.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vivid.nix)

## `programs.vivid.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/vivid.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vivid.nix)

## `programs.vivid.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/vivid.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vivid.nix)

## `programs.vivid.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/vivid.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vivid.nix)

## `programs.vivid.package`

The vivid package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.vivid
```

**Declared in:** [home-manager/modules/programs/vivid.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vivid.nix)

## `programs.vivid.activeTheme`

Active theme for vivid.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"molokai"
```

**Declared in:** [home-manager/modules/programs/vivid.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vivid.nix)

## `programs.vivid.colorMode`

Color mode for vivid.

**Type:** `null or string or one of "8-bit", "24-bit"`

**Default:**

```nix
null
```

**Example:**

```nix
"8-bit"
```

**Declared in:** [home-manager/modules/programs/vivid.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vivid.nix)

## `programs.vivid.filetypes`

Filetype database for vivid. You can find an example config at: <https://github.com/sharkdp/vivid/blob/master/config/filetypes.yml>.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  text = {
    licenses = [
      "LICENCE"
      "COPYRIGHT"
    ];
    special = [
      "CHANGELOG.md"
      "CODE_OF_CONDUCT.md"
      "CONTRIBUTING.md"
    ];
    todo = [
      "TODO.md"
      "TODO.txt"
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/vivid.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vivid.nix)

## `programs.vivid.themes`

An attribute set of vivid themes. Each value can either be a path to a theme file or an attribute set defining the theme directly (which will be converted from Nix to YAML).

**Type:** `attribute set of (absolute path or YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ayu = builtins.fetchurl {
    url = "https://raw.githubusercontent.com/NearlyTRex/Vivid/refs/heads/master/themes/ayu.yml";
    hash = "sha256-AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=";
  };

  mocha = builtins.fetchurl {
    url = "https://raw.githubusercontent.com/NearlyTRex/Vivid/refs/heads/master/themes/catppuccin-mocha.yml";
    hash = "sha256-AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=";
  };

  my-custom-theme = {
    colors = {
      blue = "0000ff";
    };
    core = {
      directory = {
        foreground = "blue";
        font-style = "bold";
      };
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/vivid.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vivid.nix)
