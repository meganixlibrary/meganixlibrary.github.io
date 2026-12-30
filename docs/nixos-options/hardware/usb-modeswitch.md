---
title: "hardware.usb-modeswitch"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.usb-modeswitch"
license: "MIT"
options: 1
---

# hardware.usb-modeswitch

## `hardware.usb-modeswitch.enable`

Enable this option to support certain USB WLAN and WWAN adapters.

These network adapters initial present themselves as Flash Drives containing their drivers. This option enables automatic switching to the networking mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/usb-modeswitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/usb-modeswitch.nix)
