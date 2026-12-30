---
title: "hardware.ckb-next"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.ckb-next"
license: "MIT"
options: 3
---

# hardware.ckb-next

## `hardware.ckb-next.enable`

Whether to enable the Corsair keyboard/mouse driver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/ckb-next.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/ckb-next.nix)

## `hardware.ckb-next.package`

The ckb-next package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ckb-next
```

**Declared in:** [nixos/modules/hardware/ckb-next.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/ckb-next.nix)

## `hardware.ckb-next.gid`

Limit access to the ckb daemon to a particular group.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
100
```

**Declared in:** [nixos/modules/hardware/ckb-next.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/ckb-next.nix)
