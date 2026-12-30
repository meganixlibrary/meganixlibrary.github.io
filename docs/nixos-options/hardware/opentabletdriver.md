---
title: "hardware.opentabletdriver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.opentabletdriver"
license: "MIT"
options: 4
---

# hardware.opentabletdriver

## `hardware.opentabletdriver.enable`

Enable OpenTabletDriver udev rules, user service and blacklist kernel modules known to conflict with OpenTabletDriver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/opentabletdriver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/opentabletdriver.nix)

## `hardware.opentabletdriver.package`

The opentabletdriver package to use.

**Type:** `package`

**Default:**

```nix
pkgs.opentabletdriver
```

**Declared in:** [nixos/modules/hardware/opentabletdriver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/opentabletdriver.nix)

## `hardware.opentabletdriver.blacklistedKernelModules`

Blacklist of kernel modules known to conflict with OpenTabletDriver.

**Type:** `list of string`

**Default:**

```nix
[
  "hid-uclogic"
  "wacom"
]
```

**Declared in:** [nixos/modules/hardware/opentabletdriver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/opentabletdriver.nix)

## `hardware.opentabletdriver.daemon.enable`

Whether to start OpenTabletDriver daemon as a systemd user service.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/opentabletdriver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/opentabletdriver.nix)
