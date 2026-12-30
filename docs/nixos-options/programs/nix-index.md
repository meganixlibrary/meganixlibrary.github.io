---
title: "programs.nix-index"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.nix-index"
license: "MIT"
options: 5
---

# programs.nix-index

## `programs.nix-index.enable`

Whether to enable nix-index, a file database for nixpkgs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nix-index.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-index.nix)

## `programs.nix-index.enableBashIntegration`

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

**Declared in:** [nixos/modules/programs/nix-index.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-index.nix)

## `programs.nix-index.enableFishIntegration`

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

**Declared in:** [nixos/modules/programs/nix-index.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-index.nix)

## `programs.nix-index.enableZshIntegration`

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

**Declared in:** [nixos/modules/programs/nix-index.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-index.nix)

## `programs.nix-index.package`

The nix-index package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nix-index
```

**Declared in:** [nixos/modules/programs/nix-index.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-index.nix)
