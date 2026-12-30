---
title: "services.trezord"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.trezord"
license: "MIT"
options: 3
---

# services.trezord

## `services.trezord.enable`

Enable Trezor bridge daemon, for use with Trezor hardware bitcoin wallets.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/trezord.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/trezord.nix)

## `services.trezord.emulator.enable`

Enable Trezor emulator support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/trezord.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/trezord.nix)

## `services.trezord.emulator.port`

Listening port for the Trezor emulator.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
21324
```

**Declared in:** [nixos/modules/services/hardware/trezord.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/trezord.nix)
