---
title: "services.fusionInventory"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.fusionInventory"
license: "MIT"
options: 3
---

# services.fusionInventory

## `services.fusionInventory.enable`

Whether to enable Fusion Inventory Agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/fusion-inventory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/fusion-inventory.nix)

## `services.fusionInventory.extraConfig`

Configuration that is injected verbatim into the configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/fusion-inventory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/fusion-inventory.nix)

## `services.fusionInventory.servers`

The urls of the OCS/GLPI servers to connect to.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/fusion-inventory.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/fusion-inventory.nix)
