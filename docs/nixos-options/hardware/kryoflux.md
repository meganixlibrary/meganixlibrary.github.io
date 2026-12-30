---
title: "hardware.kryoflux"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.kryoflux"
license: "MIT"
options: 2
---

# hardware.kryoflux

## `hardware.kryoflux.enable`

Enables kryoflux udev rules, ensures 'floppy' group exists. This is a prerequisite to using devices supported by kryoflux without being root, since kryoflux device descriptors will be owned by floppy through udev.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/kryoflux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/kryoflux.nix)

## `hardware.kryoflux.package`

The kryoflux package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kryoflux
```

**Declared in:** [nixos/modules/hardware/kryoflux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/kryoflux.nix)
