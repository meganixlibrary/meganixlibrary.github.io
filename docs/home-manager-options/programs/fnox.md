---
title: "programs.fnox"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/fnox.html"
license: "MIT"
options: 7
---

# programs.fnox

## `programs.fnox.enable`

Whether to enable fnox, a flexible secret management tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/fnox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fnox.nix)

## `programs.fnox.enableBashIntegration`

Whether to enable Bash integration.

The integration automatically resolves and exports secrets when changing directories and before displaying a prompt.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/fnox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fnox.nix)

## `programs.fnox.enableFishIntegration`

Whether to enable Fish integration.

The integration automatically resolves and exports secrets when changing directories and before displaying a prompt.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/fnox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fnox.nix)

## `programs.fnox.enableNushellIntegration`

Whether to enable Nushell integration.

The integration automatically resolves and exports secrets when changing directories and before displaying a prompt.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/fnox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fnox.nix)

## `programs.fnox.enableZshIntegration`

Whether to enable Zsh integration.

The integration automatically resolves and exports secrets when changing directories and before displaying a prompt.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/fnox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fnox.nix)

## `programs.fnox.package`

The fnox package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fnox
```

**Declared in:** [home-manager/modules/programs/fnox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fnox.nix)

## `programs.fnox.settings`

Configuration written to `$XDG_CONFIG_HOME/fnox/config.toml`.

All values configured here are copied to the Nix store. Do not include plaintext secrets, private keys, authentication tokens, or other credentials. Use encrypted values or references to external secret providers instead.

The generated file is immutable. Commands that modify fnox's global configuration cannot update it.

See <https://github.com/jdx/fnox/blob/main/docs/reference/configuration.md> for available settings.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  env = "exec";
  if_missing = "warn";
  prompt_auth = false;
  daemon.enabled = false;
}
```

**Declared in:** [home-manager/modules/programs/fnox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fnox.nix)
