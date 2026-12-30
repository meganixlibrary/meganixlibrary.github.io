---
title: "programs.skim"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.skim"
license: "MIT"
options: 3
---

# programs.skim

## `programs.skim.enable`

Whether to enable skim fuzzy finder.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/skim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/skim.nix)

## `programs.skim.package`

The skim package to use.

**Type:** `package`

**Default:**

```nix
pkgs.skim
```

**Declared in:** [nixos/modules/programs/skim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/skim.nix)

## `programs.skim.keybindings`

Whether to enable skim keybindings.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/skim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/skim.nix)
