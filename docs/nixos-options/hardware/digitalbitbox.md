---
title: "hardware.digitalbitbox"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.digitalbitbox"
license: "MIT"
options: 2
---

# hardware.digitalbitbox

## `hardware.digitalbitbox.enable`

Enables udev rules for Digital Bitbox devices.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/digitalbitbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/digitalbitbox.nix)

## `hardware.digitalbitbox.package`

The digitalbitbox package to use. This can be used to install a package with udev rules that differ from the defaults.

**Type:** `package`

**Default:**

```nix
pkgs.digitalbitbox
```

**Declared in:** [nixos/modules/hardware/digitalbitbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/digitalbitbox.nix)
