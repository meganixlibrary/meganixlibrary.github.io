---
title: "programs.oh-my-posh"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/oh-my-posh.html"
license: "MIT"
options: 9
---

# programs.oh-my-posh

## `programs.oh-my-posh.enable`

Whether to enable oh-my-posh, a prompt theme engine for any shell.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/oh-my-posh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/oh-my-posh.nix)

## `programs.oh-my-posh.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/oh-my-posh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/oh-my-posh.nix)

## `programs.oh-my-posh.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/oh-my-posh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/oh-my-posh.nix)

## `programs.oh-my-posh.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/oh-my-posh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/oh-my-posh.nix)

## `programs.oh-my-posh.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/oh-my-posh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/oh-my-posh.nix)

## `programs.oh-my-posh.package`

The oh-my-posh package to use.

**Type:** `package`

**Default:**

```nix
pkgs.oh-my-posh
```

**Declared in:** [home-manager/modules/programs/oh-my-posh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/oh-my-posh.nix)

## `programs.oh-my-posh.configFile`

Path to a custom configuration path, can be json, yaml or toml.

**Type:** `null or string or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/oh-my-posh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/oh-my-posh.nix)

## `programs.oh-my-posh.settings`

Configuration written to `$XDG_CONFIG_HOME/oh-my-posh/config.json`. See <https://ohmyposh.dev/docs/configuration/introduction> for details. The `useTheme` option is ignored when this option is used.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
builtins.fromJSON (builtins.unsafeDiscardStringContext (builtins.readFile "${pkgs.oh-my-posh}/share/oh-my-posh/themes/space.omp.json"))
```

**Declared in:** [home-manager/modules/programs/oh-my-posh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/oh-my-posh.nix)

## `programs.oh-my-posh.useTheme`

Use one of the official themes. This should be a name from this list: <https://ohmyposh.dev/docs/themes>. Because a theme is essentially a configuration file, this option is not used when a `configFile` is set.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/oh-my-posh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/oh-my-posh.nix)
