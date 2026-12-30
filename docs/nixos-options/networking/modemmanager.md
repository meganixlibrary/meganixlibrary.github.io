---
title: "networking.modemmanager"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.modemmanager"
license: "MIT"
options: 5
---

# networking.modemmanager

## `networking.modemmanager.enable`

Whether to use ModemManager to manage modem devices. This is usually used by some higher layer manager such as NetworkManager but can be used standalone especially if using a modem for non-IP connectivity (e.g. GPS).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/modemmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/modemmanager.nix)

## `networking.modemmanager.package`

The modemmanager package to use.

**Type:** `package`

**Default:**

```nix
pkgs.modemmanager
```

**Declared in:** [nixos/modules/services/networking/modemmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/modemmanager.nix)

## `networking.modemmanager.fccUnlockScripts`

List of FCC unlock scripts to enable on the system, behaving as described in https://modemmanager.org/docs/modemmanager/fcc-unlock/#integration-with-third-party-fcc-unlock-tools.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[{ id = "03f0:4e1d"; path = "${pkgs.modemmanager}/share/ModemManager/fcc-unlock.available.d/03f0:4e1d"; }]
```

**Declared in:** [nixos/modules/services/networking/modemmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/modemmanager.nix)

## `networking.modemmanager.fccUnlockScripts.*.id`

vid:pid of either the PCI or USB vendor and product ID

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/modemmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/modemmanager.nix)

## `networking.modemmanager.fccUnlockScripts.*.path`

Path to the unlock script

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/networking/modemmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/modemmanager.nix)
