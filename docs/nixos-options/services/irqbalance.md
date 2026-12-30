---
title: "services.irqbalance"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.irqbalance"
license: "MIT"
options: 2
---

# services.irqbalance

## `services.irqbalance.enable`

Whether to enable irqbalance daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/irqbalance.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/irqbalance.nix)

## `services.irqbalance.package`

The irqbalance package to use.

**Type:** `package`

**Default:**

```nix
pkgs.irqbalance
```

**Declared in:** [nixos/modules/services/hardware/irqbalance.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/irqbalance.nix)
