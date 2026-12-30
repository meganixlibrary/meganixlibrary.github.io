---
title: "programs.yazi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.yazi"
license: "MIT"
options: 10
---

# programs.yazi

## `programs.yazi.enable`

Whether to enable yazi terminal file manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/yazi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/yazi.nix)

## `programs.yazi.package`

The yazi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.yazi
```

**Declared in:** [nixos/modules/programs/yazi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/yazi.nix)

## `programs.yazi.flavors`

Pre-made themes.

See <https://yazi-rs.github.io/docs/flavors/overview/> for documentation.

**Type:** `attribute set of (absolute path or package)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  foo = ./foo;
  inherit (pkgs.yaziPlugins) bar;
}
```

**Declared in:** [nixos/modules/programs/yazi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/yazi.nix)

## `programs.yazi.initLua`

The init.lua for Yazi itself.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
./init.lua
```

**Declared in:** [nixos/modules/programs/yazi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/yazi.nix)

## `programs.yazi.plugins`

Lua plugins.

See <https://yazi-rs.github.io/docs/plugins/overview/> for documentation.

**Type:** `attribute set of (absolute path or package)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  foo = ./foo;
  inherit (pkgs.yaziPlugins) bar;
}
```

**Declared in:** [nixos/modules/programs/yazi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/yazi.nix)

## `programs.yazi.settings`

Configuration included in `$YAZI_CONFIG_HOME`.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/yazi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/yazi.nix)

## `programs.yazi.settings.keymap`

Configuration included in `keymap.toml`.

See <https://yazi-rs.github.io/docs/configuration/keymap/> for documentation.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/yazi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/yazi.nix)

## `programs.yazi.settings.theme`

Configuration included in `theme.toml`.

See <https://yazi-rs.github.io/docs/configuration/theme/> for documentation.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/yazi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/yazi.nix)

## `programs.yazi.settings.vfs`

Configuration included in `vfs.toml`.

See <https://yazi-rs.github.io/docs/configuration/vfs/> for documentation.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/yazi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/yazi.nix)

## `programs.yazi.settings.yazi`

Configuration included in `yazi.toml`.

See <https://yazi-rs.github.io/docs/configuration/yazi/> for documentation.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/yazi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/yazi.nix)
