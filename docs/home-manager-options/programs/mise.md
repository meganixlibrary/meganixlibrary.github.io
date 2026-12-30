---
title: "programs.mise"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mise.html"
license: "MIT"
options: 8
---

# programs.mise

## `programs.mise.enable`

Whether to enable mise.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mise.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mise.nix)

## `programs.mise.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/mise.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mise.nix)

## `programs.mise.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/mise.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mise.nix)

## `programs.mise.enableNushellIntegration`

Whether to enable Nushell integration.

mise versions 2026.9.0 and 2026.9.1 have a broken Nushell PATH prelude; upgrade to 2026.9.2 or newer when using these versions.

With mise 2026.9.2 or newer, activation is generated at shell startup. Restart Nushell to reload configuration; sourcing config.nu alone is unsupported because the session's activation file is removed after loading.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/mise.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mise.nix)

## `programs.mise.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/mise.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mise.nix)

## `programs.mise.package`

The mise package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.mise
```

**Declared in:** [home-manager/modules/programs/mise.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mise.nix)

## `programs.mise.globalConfig`

Global configuration written to `$XDG_CONFIG_HOME/mise/config.toml`, or `$XDG_CONFIG_HOME/mise/conf.d/50-home-manager.toml` when [`programs.mise.mutableSettings`](#programsmisemutablesettings) is enabled.

See <https://mise.jdx.dev/configuration.html> and <https://mise.jdx.dev/configuration/settings.html> for details on supported values.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
settings = {
  disable_tools = [ "node" ];
  experimental = true;
  verbose = false;
};

tool_alias = {
  node.versions = {
    my_custom_node = "20";
  };
};

tools = {
  node = "lts";
  python = ["3.10" "3.11"];
};
```

**Declared in:** [home-manager/modules/programs/mise.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mise.nix)

## `programs.mise.mutableSettings`

Whether to leave `$XDG_CONFIG_HOME/mise/config.toml` mutable so it can be updated by commands such as `mise use --global`.

When enabled, [`programs.mise.globalConfig`](#programsmiseglobalconfig) is written to `$XDG_CONFIG_HOME/mise/conf.d/50-home-manager.toml` instead, leaving the main configuration file unmanaged. The numeric prefix gives user-managed fragments predictable ordering around the Home Manager fragment. An empty mutable configuration file is created because global Mise commands otherwise try to update an existing global fragment, including the read-only Home Manager fragment.

Keep settings in the mutable file and [`programs.mise.globalConfig`](#programsmiseglobalconfig) disjoint. Mise may resolve conflicts between the global file and `conf.d` differently depending on the current directory.

Before disabling this option while [`programs.mise.globalConfig`](#programsmiseglobalconfig) is non-empty, remove or back up the mutable configuration file. Home Manager otherwise treats it as a file collision.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mise.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mise.nix)
