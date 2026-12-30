---
title: "services.vsmartcard-vpcd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.vsmartcard-vpcd"
license: "MIT"
options: 3
---

# services.vsmartcard-vpcd

## `services.vsmartcard-vpcd.enable`

Whether to enable Virtual smart card driver..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/vsmartcard-vpcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/vsmartcard-vpcd.nix)

## `services.vsmartcard-vpcd.hostname`

Hostname of a waiting vpicc server vpcd will be connecting to. Use /dev/null for listening mode.

**Type:** `string`

**Default:**

```nix
"/dev/null"
```

**Declared in:** [nixos/modules/services/development/vsmartcard-vpcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/vsmartcard-vpcd.nix)

## `services.vsmartcard-vpcd.port`

Port number vpcd will be listening on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
35963
```

**Declared in:** [nixos/modules/services/development/vsmartcard-vpcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/vsmartcard-vpcd.nix)
