---
title: "services.mame"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mame"
license: "MIT"
options: 4
---

# services.mame

## `services.mame.enable`

Whether to setup TUN/TAP Ethernet interface for MAME emulator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/mame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mame.nix)

## `services.mame.emuAddr`

IP address of the guest system. The same you set inside guest OS under MAME. Should be on the same subnet as [`services.mame.hostAddr`](#servicesmamehostaddr).

**Type:** `string`

**Example:**

```nix
"192.168.31.155"
```

**Declared in:** [nixos/modules/services/misc/mame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mame.nix)

## `services.mame.hostAddr`

IP address of the host system. Usually an address of the main network adapter or the adapter through which you get an internet connection.

**Type:** `string`

**Example:**

```nix
"192.168.31.156"
```

**Declared in:** [nixos/modules/services/misc/mame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mame.nix)

## `services.mame.user`

User from which you run MAME binary.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/mame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mame.nix)
