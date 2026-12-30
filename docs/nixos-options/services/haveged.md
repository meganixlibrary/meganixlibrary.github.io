---
title: "services.haveged"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.haveged"
license: "MIT"
options: 2
---

# services.haveged

## `services.haveged.enable`

Whether to enable haveged entropy daemon, which refills /dev/random when low. NOTE: does nothing on kernels newer than 5.6 .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/haveged.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/haveged.nix)

## `services.haveged.refill_threshold`

The number of bits of available entropy beneath which haveged should refill the entropy pool.

**Type:** `signed integer`

**Default:**

```nix
1024
```

**Declared in:** [nixos/modules/services/security/haveged.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/haveged.nix)
