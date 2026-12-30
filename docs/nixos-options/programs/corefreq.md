---
title: "programs.corefreq"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.corefreq"
license: "MIT"
options: 2
---

# programs.corefreq

## `programs.corefreq.enable`

Whether to enable the corefreq daemon and kernel module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/corefreq.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/corefreq.nix)

## `programs.corefreq.package`

The corefreq package to use.

**Type:** `package`

**Default:**

```nix
config.boot.kernelPackages.corefreq
```

**Declared in:** [nixos/modules/programs/corefreq.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/corefreq.nix)
