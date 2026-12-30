---
title: "hardware.bladeRF"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.bladeRF"
license: "MIT"
options: 1
---

# hardware.bladeRF

## `hardware.bladeRF.enable`

Enables udev rules for BladeRF devices. By default grants access to users in the "bladerf" group. You may want to install the libbladeRF package.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/bladeRF.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/bladeRF.nix)
