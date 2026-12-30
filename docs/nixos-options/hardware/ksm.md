---
title: "hardware.ksm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.ksm"
license: "MIT"
options: 2
---

# hardware.ksm

## `hardware.ksm.enable`

Whether to enable Linux kernel Same-Page Merging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/ksm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/ksm.nix)

## `hardware.ksm.sleep`

How many milliseconds ksmd should sleep between scans. Setting it to `null` uses the kernel's default time.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/hardware/ksm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/ksm.nix)
