---
title: "programs.nixbit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.nixbit"
license: "MIT"
options: 4
---

# programs.nixbit

## `programs.nixbit.enable`

Whether to enable Nixbit configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nixbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nixbit.nix)

## `programs.nixbit.package`

The nixbit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nixbit
```

**Declared in:** [nixos/modules/programs/nixbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nixbit.nix)

## `programs.nixbit.forceAutostart`

Force creation of autostart desktop entry when application starts

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nixbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nixbit.nix)

## `programs.nixbit.repository`

Git repository URL for Nixbit

**Type:** `string`

**Declared in:** [nixos/modules/programs/nixbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nixbit.nix)
