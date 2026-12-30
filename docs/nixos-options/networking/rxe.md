---
title: "networking.rxe"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.rxe"
license: "MIT"
options: 2
---

# networking.rxe

## `networking.rxe.enable`

Whether to enable RDMA over converged ethernet.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/rxe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rxe.nix)

## `networking.rxe.interfaces`

Enable RDMA on the listed interfaces. The corresponding virtual RDMA interfaces will be named rxe\_\<interface>. UDP port 4791 must be open on the respective ethernet interfaces.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "eth0"
]
```

**Declared in:** [nixos/modules/services/networking/rxe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rxe.nix)
