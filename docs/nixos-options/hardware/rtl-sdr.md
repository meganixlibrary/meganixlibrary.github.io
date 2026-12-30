---
title: "hardware.rtl-sdr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.rtl-sdr"
license: "MIT"
options: 2
---

# hardware.rtl-sdr

## `hardware.rtl-sdr.enable`

Enables rtl-sdr udev rules, ensures 'plugdev' group exists, and blacklists DVB kernel modules. This is a prerequisite to using devices supported by rtl-sdr without being root, since rtl-sdr USB descriptors will be owned by plugdev through udev.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/rtl-sdr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/rtl-sdr.nix)

## `hardware.rtl-sdr.package`

The rtl-sdr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rtl-sdr
```

**Declared in:** [nixos/modules/hardware/rtl-sdr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/rtl-sdr.nix)
