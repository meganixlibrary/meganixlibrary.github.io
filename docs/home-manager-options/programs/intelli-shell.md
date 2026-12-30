---
title: "programs.intelli-shell"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/intelli-shell.html"
license: "MIT"
options: 8
---

# programs.intelli-shell

## `programs.intelli-shell.enable`

Whether to enable intelli-shell.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/intelli-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/intelli-shell.nix)

## `programs.intelli-shell.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/intelli-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/intelli-shell.nix)

## `programs.intelli-shell.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/intelli-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/intelli-shell.nix)

## `programs.intelli-shell.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/intelli-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/intelli-shell.nix)

## `programs.intelli-shell.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/intelli-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/intelli-shell.nix)

## `programs.intelli-shell.package`

The intelli-shell package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.intelli-shell
```

**Declared in:** [home-manager/modules/programs/intelli-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/intelli-shell.nix)

## `programs.intelli-shell.settings`

Configuration settings for intelli-shell. You can see all the available options here: <https://github.com/lasantosr/intelli-shell/blob/main/default_config.toml>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  check_updates = false;
  data_dir = "/home/myuser/my/custom/datadir";
  logs = {
    enabled = false;
  };
  theme = {
    accent = "yellow";
    comment = "italic green";
    error = "dark red";
    highlight = "darkgrey";
    highlight_accent = "yellow";
    highlight_comment = "italic green";
    highlight_primary = "default";
    highlight_secondary = "default";
    highlight_symbol = "» ";
    primary = "default";
    secondary = "dim";
  };
}
```

**Declared in:** [home-manager/modules/programs/intelli-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/intelli-shell.nix)

## `programs.intelli-shell.shellHotkeys`

Settings for customizing the keybinding to integrate your shell with intelli-shell. You can see the details here: <https://lasantosr.github.io/intelli-shell/guide/installation.html#customizing-shell-integration>.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  bookmark_hotkey = "\\\\C-b";
  fix_hotkey = "\\\\C-p";
  search_hotkey = "\\\\C-t";
  skip_esc_bind = "\\\\C-q";
  variable_hotkey = "\\\\C-a";
}
```

**Declared in:** [home-manager/modules/programs/intelli-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/intelli-shell.nix)
