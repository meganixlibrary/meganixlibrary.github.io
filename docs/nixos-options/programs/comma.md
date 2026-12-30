---
title: "programs.comma"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.comma"
license: "MIT"
options: 5
---

# programs.comma

## `programs.comma.enable`

Whether to enable comma.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/comma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/comma.nix)

## `programs.comma.enableBashIntegration`

Whether to enable comma command-not-found handler for bash.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/comma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/comma.nix)

## `programs.comma.enableFishIntegration`

Whether to enable comma command-not-found handler for fish.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/comma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/comma.nix)

## `programs.comma.enableZshIntegration`

Whether to enable comma command-not-found handler for zsh.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/comma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/comma.nix)

## `programs.comma.package`

The comma package to use.

**Type:** `package`

**Default:**

```nix
pkgs.comma
```

**Declared in:** [nixos/modules/programs/comma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/comma.nix)
