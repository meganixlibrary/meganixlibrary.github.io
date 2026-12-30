---
title: "programs.zoxide"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.zoxide"
license: "MIT"
options: 7
---

# programs.zoxide

## `programs.zoxide.enable`

Whether to enable zoxide, a smarter cd command that learns your habits.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/zoxide.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/zoxide.nix)

## `programs.zoxide.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/zoxide.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/zoxide.nix)

## `programs.zoxide.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/zoxide.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/zoxide.nix)

## `programs.zoxide.enableXonshIntegration`

Whether to enable Xonsh integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/zoxide.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/zoxide.nix)

## `programs.zoxide.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/zoxide.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/zoxide.nix)

## `programs.zoxide.package`

The zoxide package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zoxide
```

**Declared in:** [nixos/modules/programs/zoxide.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/zoxide.nix)

## `programs.zoxide.flags`

List of flags for zoxide init

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--no-cmd"
  "--cmd j"
]
```

**Declared in:** [nixos/modules/programs/zoxide.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/zoxide.nix)
