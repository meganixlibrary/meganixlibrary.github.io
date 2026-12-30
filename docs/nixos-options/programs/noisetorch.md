---
title: "programs.noisetorch"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.noisetorch"
license: "MIT"
options: 2
---

# programs.noisetorch

## `programs.noisetorch.enable`

Whether to enable noisetorch (+ setcap wrapper), a virtual microphone device with noise suppression.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/noisetorch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/noisetorch.nix)

## `programs.noisetorch.package`

The noisetorch package to use.

**Type:** `package`

**Default:**

```nix
pkgs.noisetorch
```

**Declared in:** [nixos/modules/programs/noisetorch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/noisetorch.nix)
