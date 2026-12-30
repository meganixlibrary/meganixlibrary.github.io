---
title: "services.elephant"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.elephant"
license: "MIT"
options: 2
---

# services.elephant

## `services.elephant.enable`

Whether to enable Elephant application launcher backend.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/elephant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/elephant.nix)

## `services.elephant.package`

The elephant package to use.

**Type:** `package`

**Default:**

```nix
pkgs.elephant
```

**Declared in:** [nixos/modules/services/misc/elephant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/elephant.nix)
