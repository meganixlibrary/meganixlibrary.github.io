---
title: "programs.direnv"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/direnv.html"
license: "MIT"
options: 14
---

# programs.direnv

## `programs.direnv.enable`

Whether to enable direnv, the environment switcher.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/direnv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/direnv.nix)

## `programs.direnv.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/direnv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/direnv.nix)

## `programs.direnv.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/direnv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/direnv.nix)

## `programs.direnv.enableGitIntegration`

Whether to configure Git to globally ignore `.direnv/`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/direnv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/direnv.nix)

## `programs.direnv.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/direnv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/direnv.nix)

## `programs.direnv.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/direnv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/direnv.nix)

## `programs.direnv.package`

The direnv package to use.

**Type:** `package`

**Default:**

```nix
pkgs.direnv
```

**Declared in:** [home-manager/modules/programs/direnv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/direnv.nix)

## `programs.direnv.config`

Configuration written to `$XDG_CONFIG_HOME/direnv/direnv.toml`.

See `direnv.toml(1)`. for the full list of options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/direnv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/direnv.nix)

## `programs.direnv.mise.enable`

Whether to enable [mise](https://mise.jdx.dev/direnv.html), integration of use_mise for direnv.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/direnv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/direnv.nix)

## `programs.direnv.mise.package`

The mise package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.mise
```

**Declared in:** [home-manager/modules/programs/direnv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/direnv.nix)

## `programs.direnv.nix-direnv.enable`

Whether to enable [nix-direnv](https://github.com/nix-community/nix-direnv), a fast, persistent use_nix implementation for direnv.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/direnv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/direnv.nix)

## `programs.direnv.nix-direnv.package`

The nix-direnv package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nix-direnv
```

**Declared in:** [home-manager/modules/programs/direnv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/direnv.nix)

## `programs.direnv.silent`

Whether to enable silent mode, that is, disabling direnv logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/direnv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/direnv.nix)

## `programs.direnv.stdlib`

Custom stdlib written to `$XDG_CONFIG_HOME/direnv/direnvrc`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/direnv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/direnv.nix)
