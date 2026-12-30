---
title: "programs.mcfly"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mcfly.html"
license: "MIT"
options: 12
---

# programs.mcfly

## `programs.mcfly.enable`

Whether to enable mcfly.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mcfly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcfly.nix)

## `programs.mcfly.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/mcfly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcfly.nix)

## `programs.mcfly.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/mcfly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcfly.nix)

## `programs.mcfly.enableLightTheme`

Whether to enable light mode theme.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/mcfly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcfly.nix)

## `programs.mcfly.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/mcfly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcfly.nix)

## `programs.mcfly.package`

The mcfly package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mcfly
```

**Declared in:** [home-manager/modules/programs/mcfly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcfly.nix)

## `programs.mcfly.fuzzySearchFactor`

Whether to enable fuzzy searching. 0 is off; higher numbers weight toward shorter matches. Values in the 2-5 range get good results so far.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [home-manager/modules/programs/mcfly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcfly.nix)

## `programs.mcfly.fzf.enable`

Whether to enable McFly fzf integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mcfly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcfly.nix)

## `programs.mcfly.interfaceView`

Interface view to use.

**Type:** `one of "TOP", "BOTTOM"`

**Default:**

```nix
"TOP"
```

**Declared in:** [home-manager/modules/programs/mcfly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcfly.nix)

## `programs.mcfly.keyScheme`

Key scheme to use.

**Type:** `one of "emacs", "vim"`

**Default:**

```nix
"emacs"
```

**Declared in:** [home-manager/modules/programs/mcfly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcfly.nix)

## `programs.mcfly.mcflyFzfPackage`

The mcfly-fzf package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mcfly-fzf
```

**Declared in:** [home-manager/modules/programs/mcfly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcfly.nix)

## `programs.mcfly.settings`

Settings written to `~/.config/mcfly/config.toml`.

Note, if your McFly database is currently in `~/.mcfly`, then this option has no effect. Move the database to `$XDG_DATA_DIR/mcfly/history.db` and remove `~/.mcfly` to make the settings take effect. See <https://github.com/cantino/mcfly#database-location>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  colors = {
    darkmode = {
      prompt = "cyan";
      results_selection_bg = "black";
      results_selection_fg = "cyan";
      results_selection_hl = "red";
      timing = "yellow";
    };
    menubar = {
      bg = "black";
      fg = "red";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/mcfly.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mcfly.nix)
