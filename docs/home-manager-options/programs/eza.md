---
title: "programs.eza"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/eza.html"
license: "MIT"
options: 12
---

# programs.eza

## `programs.eza.enable`

Whether to enable eza, a modern replacement for `ls`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/eza.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eza.nix)

## `programs.eza.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/eza.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eza.nix)

## `programs.eza.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/eza.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eza.nix)

## `programs.eza.enableIonIntegration`

Whether to enable Ion integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableIonIntegration`](../home.md#homeshellenableionintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/eza.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eza.nix)

## `programs.eza.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/eza.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eza.nix)

## `programs.eza.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/eza.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eza.nix)

## `programs.eza.package`

The eza package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.eza
```

**Declared in:** [home-manager/modules/programs/eza.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eza.nix)

## `programs.eza.colors`

Use terminal colors in output (`--color` argument).

**Type:** `one of <null>, "auto", "always", "never"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/eza.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eza.nix)

## `programs.eza.extraOptions`

Extra command line options passed to eza.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--group-directories-first"
  "--header"
]
```

**Declared in:** [home-manager/modules/programs/eza.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eza.nix)

## `programs.eza.git`

List each file's Git status if tracked or ignored (`--git` argument).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/eza.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eza.nix)

## `programs.eza.icons`

Display icons next to file names (`--icons` argument).

**Type:** `one of <null>, "auto", "always", "never"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/eza.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eza.nix)

## `programs.eza.theme`

Written to `$XDG_CONFIG_HOME/eza/theme.yml`

See <https://github.com/eza-community/eza#custom-themes>

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/eza.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eza.nix)
