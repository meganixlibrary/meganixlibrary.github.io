---
title: "hardware.ipu7"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.ipu7"
license: "MIT"
options: 2
---

# hardware.ipu7

## `hardware.ipu7.enable`

Whether to enable support for Intel IPU7/MIPI cameras.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/webcam/ipu7.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/webcam/ipu7.nix)

## `hardware.ipu7.platform`

Choose the version for your hardware platform. The IPU reports which one it is through its PCI ID, visible as the Multimedia controller in lspci.

- ipu7x (Lunar Lake, PCI 8086:645d) Sensor list: https://github.com/intel/ipu7-camera-hal/tree/main/config/linux/ipu7x/sensors
- ipu75xa (Panther Lake, PCI 8086:b05d) Sensor list: https://github.com/intel/ipu7-camera-hal/tree/main/config/linux/ipu75xa/sensors

**Type:** `one of "ipu7x", "ipu75xa"`

**Declared in:** [nixos/modules/hardware/video/webcam/ipu7.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/webcam/ipu7.nix)
