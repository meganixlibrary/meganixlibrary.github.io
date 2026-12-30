---
title: "programs.atuin"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.atuin"
license: "MIT"
options: 10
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

**Declared in:** [nixos/modules/programs/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atuin.nix)

## `programs.atuin.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

```nix
config.programs.bash.enable
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atuin.nix)

## `programs.atuin.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

```nix
config.programs.fish.enable
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atuin.nix)

## `programs.atuin.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

```nix
config.programs.zsh.enable
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atuin.nix)

## `programs.atuin.package`

The atuin package to use.

**Type:** `package`

**Default:**

```nix
pkgs.atuin
```

**Declared in:** [nixos/modules/programs/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atuin.nix)

## `programs.atuin.daemon.enable`

Whether to enable the Atuin daemon.

**Type:** `boolean`

**Default:**

```nix
pkgs.stdenv.hostPlatform.isLinux
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atuin.nix)

## `programs.atuin.daemon.logLevel`

Log level for the Atuin daemon.

**Type:** `one of "trace", "debug", "info", "warn", "error"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/programs/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atuin.nix)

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

**Declared in:** [nixos/modules/programs/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atuin.nix)

## `programs.atuin.settings`

Configuration written to `/etc/atuin/config.toml`.

See <https://docs.atuin.sh/latest/configuration/config/> for the full list of options.

**Type:** `TOML value`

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

**Declared in:** [nixos/modules/programs/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atuin.nix)

## `programs.atuin.themes`

Each theme is written to `/etc/atuin/themes/theme-name.toml` where the name of each attribute is the theme-name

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

**Declared in:** [nixos/modules/programs/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atuin.nix)
