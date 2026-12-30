---
title: "programs.devenv"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.devenv"
license: "MIT"
options: 6
---

# programs.devenv

## `programs.devenv.enable`

Whether to enable devenv, fast, declarative, reproducible and composable developer environments.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/devenv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/devenv.nix)

## `programs.devenv.enableBashIntegration`

Whether to enable auto-activation of devenv environments in Bash.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/devenv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/devenv.nix)

## `programs.devenv.enableFishIntegration`

Whether to enable auto-activation of devenv environments in Fish.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/devenv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/devenv.nix)

## `programs.devenv.enableNushellIntegration`

Whether to enable auto-activation of devenv environments in Nushell.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/devenv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/devenv.nix)

## `programs.devenv.enableZshIntegration`

Whether to enable auto-activation of devenv environments in Zsh.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/devenv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/devenv.nix)

## `programs.devenv.package`

The devenv package to use.

**Type:** `package`

**Default:**

```nix
pkgs.devenv
```

**Declared in:** [nixos/modules/programs/devenv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/devenv.nix)
