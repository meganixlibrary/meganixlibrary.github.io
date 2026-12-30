---
title: "programs.extra-container"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.extra-container"
license: "MIT"
options: 2
---

# programs.extra-container

## `programs.extra-container.enable`

Whether to enable extra-container, a tool for running declarative NixOS containers without host system rebuilds .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/extra-container.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/extra-container.nix)

## `programs.extra-container.package`

The extra-container package to use.

**Type:** `package`

**Default:**

```nix
pkgs.extra-container
```

**Declared in:** [nixos/modules/programs/extra-container.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/extra-container.nix)
