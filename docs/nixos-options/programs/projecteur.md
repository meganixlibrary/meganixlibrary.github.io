---
title: "programs.projecteur"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.projecteur"
license: "MIT"
options: 2
---

# programs.projecteur

## `programs.projecteur.enable`

Whether to enable projecteur, an application for the Logitech Spotlight device (and similar).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/projecteur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/projecteur.nix)

## `programs.projecteur.package`

The projecteur package to use.

**Type:** `package`

**Default:**

```nix
pkgs.projecteur
```

**Declared in:** [nixos/modules/programs/projecteur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/projecteur.nix)
