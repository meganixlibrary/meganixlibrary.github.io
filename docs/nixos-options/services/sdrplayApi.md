---
title: "services.sdrplayApi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sdrplayApi"
license: "MIT"
options: 1
---

# services.sdrplayApi

## `services.sdrplayApi.enable`

Whether to enable the SDRplay API service and udev rules.

> **Note:** To enable integration with SoapySDR and GUI applications like gqrx create an overlay containing `soapysdr-with-plugins = super.soapysdr.override { extraPackages = [ super.soapysdrplay ]; };`

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/sdrplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/sdrplay.nix)
