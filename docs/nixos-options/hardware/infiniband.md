---
title: "hardware.infiniband"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.infiniband"
license: "MIT"
options: 2
---

# hardware.infiniband

## `hardware.infiniband.enable`

Whether to enable Infiniband support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/infiniband.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/infiniband.nix)

## `hardware.infiniband.guids`

A list of infiniband port guids on the system. This is discoverable using `ibstat -p`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "0xe8ebd30000eee2e1"
]
```

**Declared in:** [nixos/modules/hardware/infiniband.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/infiniband.nix)
