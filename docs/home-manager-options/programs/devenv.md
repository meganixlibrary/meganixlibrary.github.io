---
title: "programs.devenv"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/devenv.html"
license: "MIT"
options: 7
---

# programs.devenv

## `programs.devenv.enable`

Whether to enable devenv, Fast, Declarative, Reproducible and Composable Developer Environments using Nix.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/devenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/devenv.nix)

## `programs.devenv.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/devenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/devenv.nix)

## `programs.devenv.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/devenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/devenv.nix)

## `programs.devenv.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/devenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/devenv.nix)

## `programs.devenv.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/devenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/devenv.nix)

## `programs.devenv.package`

The devenv package to use.

**Type:** `package`

**Default:**

```nix
pkgs.devenv
```

**Declared in:** [home-manager/modules/programs/devenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/devenv.nix)

## `programs.devenv.settings`

Configuration written to `$XDG_CONFIG_HOME/devenv/config.yaml`.

See <https://devenv.sh/tui-customization/> for available options and documentation.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  shell = {
    prompt_prefix = false;
  };
  tui = {
    statusline = {
      enabled = false;
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/devenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/devenv.nix)
