---
title: "services.tetrd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tetrd"
license: "MIT"
options: 2
---

# services.tetrd

## `services.tetrd.enable`

Whether to enable tetrd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tetrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tetrd.nix)

## `services.tetrd.package`

The tetrd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tetrd
```

**Declared in:** [nixos/modules/services/networking/tetrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tetrd.nix)
