---
title: "programs.atuin"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/atuin.html"
license: "MIT"
options: 12
---

# programs.atuin

## `programs.atuin.enable`

Whether to enable atuin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/atuin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atuin.nix)

## `programs.atuin.enableBashIntegration`

Whether to enable Bash integration.

If enabled, this will bind `ctrl-r` to open the Atuin history.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/atuin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atuin.nix)

## `programs.atuin.enableFishIntegration`

Whether to enable Fish integration.

If enabled, this will bind the up-arrow key to open the Atuin history.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/atuin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atuin.nix)

## `programs.atuin.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/atuin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atuin.nix)

## `programs.atuin.enableZshIntegration`

Whether to enable Zsh integration.

If enabled, this will bind `ctrl-r` and the up-arrow key to open the Atuin history.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/atuin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atuin.nix)

## `programs.atuin.package`

The atuin package to use.

**Type:** `package`

**Default:**

```nix
pkgs.atuin
```

**Declared in:** [home-manager/modules/programs/atuin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atuin.nix)

## `programs.atuin.daemon.enable`

Whether to enable Atuin daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/atuin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atuin.nix)

## `programs.atuin.daemon.logLevel`

Verbosity of Atuin daemon logging.

**Type:** `null or one of "trace", "debug", "info", "warn", "error"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/atuin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atuin.nix)

## `programs.atuin.flags`

Flags to append to the shell hook.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--disable-up-arrow"
  "--disable-ctrl-r"
]
```

**Declared in:** [home-manager/modules/programs/atuin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atuin.nix)

## `programs.atuin.forceOverwriteSettings`

When enabled, force overwriting of the Atuin configuration file (`$XDG_CONFIG_HOME/atuin/config.toml`). Any existing Atuin configuration will be lost.

Enabling this is useful when adding settings for the first time because Atuin writes its default config file after every single shell command, which can make it difficult to manually remove.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/atuin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atuin.nix)

## `programs.atuin.settings`

Configuration written to `$XDG_CONFIG_HOME/atuin/config.toml`.

See <https://docs.atuin.sh/latest/configuration/config/> for the full list of options.

**Type:** `Atuin configuration`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  auto_sync = true;
  sync_frequency = "5m";
  sync_address = "https://api.atuin.sh";
  search_mode = "prefix";
}
```

**Declared in:** [home-manager/modules/programs/atuin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atuin.nix)

## `programs.atuin.themes`

Each theme is written to `$XDG_CONFIG_HOME/atuin/themes/theme-name.toml` where the name of each attribute is the theme-name

See <https://docs.atuin.sh/latest/guide/theming/> for the full list of options.

**Type:** `attribute set of (TOML value or absolute path or strings concatenated with "\n")`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "my-theme" = {
    theme.name = "My Theme";
    colors = {
      Base = "#000000";
      Title = "#FFFFFF";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/atuin.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/atuin.nix)
