---
title: "services.bitbox-bridge"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bitbox-bridge"
license: "MIT"
options: 4
---

# services.bitbox-bridge

## `services.bitbox-bridge.enable`

Whether to enable Bitbox bridge daemon, for use with Bitbox hardware wallets..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/bitbox-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/bitbox-bridge.nix)

## `services.bitbox-bridge.package`

The bitbox-bridge package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bitbox-bridge
```

**Declared in:** [nixos/modules/services/hardware/bitbox-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/bitbox-bridge.nix)

## `services.bitbox-bridge.port`

Listening port for the bitbox-bridge.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8178
```

**Declared in:** [nixos/modules/services/hardware/bitbox-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/bitbox-bridge.nix)

## `services.bitbox-bridge.runOnMount`

Run bitbox-bridge.service only when hardware wallet is plugged, also registers the systemd device unit. This option is enabled by default to save power, when false, bitbox-bridge service runs all the time instead.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/bitbox-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/bitbox-bridge.nix)
