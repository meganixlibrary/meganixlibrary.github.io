---
title: "services.ipp-usb"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ipp-usb"
license: "MIT"
options: 1
---

# services.ipp-usb

## `services.ipp-usb.enable`

Whether to enable ipp-usb, a daemon to turn an USB printer/scanner supporting IPP everywhere (aka AirPrint, WSD, AirScan) into a locally accessible network printer/scanner.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/printing/ipp-usb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/printing/ipp-usb.nix)
