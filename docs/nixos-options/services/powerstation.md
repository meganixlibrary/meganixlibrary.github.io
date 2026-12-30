---
title: "services.powerstation"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.powerstation"
license: "MIT"
options: 2
---

# services.powerstation

## `services.powerstation.enable`

Whether to enable PowerStation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/powerstation.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/powerstation.nix)

## `services.powerstation.package`

The powerstation package to use.

**Type:** `package`

**Default:**

```nix
pkgs.powerstation
```

**Declared in:** [nixos/modules/services/hardware/powerstation.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/powerstation.nix)
