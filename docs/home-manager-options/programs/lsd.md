---
title: "programs.lsd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/lsd.html"
license: "MIT"
options: 8
---

# programs.lsd

## `programs.lsd.enable`

Whether to enable lsd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/lsd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lsd.nix)

## `programs.lsd.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/lsd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lsd.nix)

## `programs.lsd.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/lsd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lsd.nix)

## `programs.lsd.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/lsd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lsd.nix)

## `programs.lsd.package`

The lsd package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.lsd
```

**Declared in:** [home-manager/modules/programs/lsd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lsd.nix)

## `programs.lsd.colors`

Configuration written to `$XDG_CONFIG_HOME/lsd/colors.yaml`. See <https://github.com/lsd-rs/lsd/tree/v1.0.0#color-theme-file-content> for supported colors.

If this option is non-empty then the `color.theme` option is automatically set to `"custom"`.

**Type:** `YAML 1.1 value or absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  size = {
    large = "dark_yellow";
    none = "grey";
    small = "yellow";
  };
}
```

**Declared in:** [home-manager/modules/programs/lsd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lsd.nix)

## `programs.lsd.icons`

Configuration written to `$XDG_CONFIG_HOME/lsd/icons.yaml`. See <https://github.com/lsd-rs/lsd?tab=readme-ov-file#icon-theme-file-content> for details.

**Type:** `YAML 1.1 value or absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  extension = {
    go = "";
    hs = "";
  };
  filetype = {
    dir = "📂";
    file = "📄";
  };
  name = {
    ".cargo" = "";
    ".trash" = "";
  };
}
```

**Declared in:** [home-manager/modules/programs/lsd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lsd.nix)

## `programs.lsd.settings`

Configuration written to `$XDG_CONFIG_HOME/lsd/config.yaml`. See <https://github.com/Peltoche/lsd#config-file-content> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  date = "relative";
  ignore-globs = [
    ".git"
    ".hg"
  ];
}
```

**Declared in:** [home-manager/modules/programs/lsd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lsd.nix)
