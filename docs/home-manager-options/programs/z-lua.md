---
title: "programs.z-lua"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/z-lua.html"
license: "MIT"
options: 7
---

# programs.z-lua

## `programs.z-lua.enable`

Whether to enable z.lua.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/z-lua.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/z-lua.nix)

## `programs.z-lua.enableAliases`

Whether to enable recommended z.lua aliases.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/z-lua.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/z-lua.nix)

## `programs.z-lua.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/z-lua.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/z-lua.nix)

## `programs.z-lua.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/z-lua.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/z-lua.nix)

## `programs.z-lua.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/z-lua.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/z-lua.nix)

## `programs.z-lua.package`

The z-lua package to use.

**Type:** `package`

**Default:**

```nix
pkgs.z-lua
```

**Declared in:** [home-manager/modules/programs/z-lua.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/z-lua.nix)

## `programs.z-lua.options`

List of options to pass to z.lua.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "enhanced"
  "once"
  "fzf"
]
```

**Declared in:** [home-manager/modules/programs/z-lua.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/z-lua.nix)
