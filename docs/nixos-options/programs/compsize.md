---
title: "programs.compsize"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.compsize"
license: "MIT"
options: 2
---

# programs.compsize

## `programs.compsize.enable`

Whether to enable compsize + setcap wrapper.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/compsize.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/compsize.nix)

## `programs.compsize.package`

The compsize package to use.

**Type:** `package`

**Default:**

```nix
pkgs.compsize
```

**Declared in:** [nixos/modules/programs/compsize.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/compsize.nix)
