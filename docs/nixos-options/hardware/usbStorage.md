---
title: "hardware.usbStorage"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.usbStorage"
license: "MIT"
options: 1
---

# hardware.usbStorage

## `hardware.usbStorage.manageShutdown`

Enable this option to gracefully spin-down external storage during shutdown. If you suspect improper head parking after poweroff, install `smartmontools` and check for the `Power-Off_Retract_Count` field for an increment.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/usb-storage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/usb-storage.nix)
