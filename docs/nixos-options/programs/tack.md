---
title: "programs.tack"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.tack"
license: "MIT"
options: 3
---

# programs.tack

## `programs.tack.enable`

Whether to enable tack, flake-like toml nix pins.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/tack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tack.nix)

## `programs.tack.package`

The tack package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tack
```

**Declared in:** [nixos/modules/programs/tack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tack.nix)

## `programs.tack.nixConfTokens`

Whether to enable tack reading access tokens from nix.conf (significantly improves comparison speed).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/tack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tack.nix)
