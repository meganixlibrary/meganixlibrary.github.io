---
title: "hardware.hackrf"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.hackrf"
license: "MIT"
options: 1
---

# hardware.hackrf

## `hardware.hackrf.enable`

Enables hackrf udev rules and ensures 'plugdev' group exists. This is a prerequisite to using HackRF devices without being root, since HackRF USB descriptors will be owned by plugdev through udev. Ensure your user is a member of the 'plugdev' group after enabling.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/hackrf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/hackrf.nix)
