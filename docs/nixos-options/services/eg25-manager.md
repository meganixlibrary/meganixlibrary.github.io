---
title: "services.eg25-manager"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.eg25-manager"
license: "MIT"
options: 2
---

# services.eg25-manager

## `services.eg25-manager.enable`

Whether to enable Quectel EG25 modem manager service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/network/eg25-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/network/eg25-manager.nix)

## `services.eg25-manager.package`

The eg25-manager package to use.

**Type:** `package`

**Default:**

```nix
pkgs.eg25-manager
```

**Declared in:** [nixos/modules/hardware/network/eg25-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/network/eg25-manager.nix)
