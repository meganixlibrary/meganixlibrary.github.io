---
title: "programs.qdmr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.qdmr"
license: "MIT"
options: 2
---

# programs.qdmr

## `programs.qdmr.enable`

Whether to enable QDMR - a GUI application and command line tool for programming DMR radios.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/qdmr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/qdmr.nix)

## `programs.qdmr.package`

The qdmr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.qdmr
```

**Declared in:** [nixos/modules/programs/qdmr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/qdmr.nix)
