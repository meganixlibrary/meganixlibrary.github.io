---
title: "services.cpuminer-cryptonight"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cpuminer-cryptonight"
license: "MIT"
options: 5
---

# services.cpuminer-cryptonight

## `services.cpuminer-cryptonight.enable`

Whether to enable the cpuminer cryptonight miner.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/cpuminer-cryptonight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cpuminer-cryptonight.nix)

## `services.cpuminer-cryptonight.pass`

Password for mining server

**Type:** `string`

**Default:**

```nix
"x"
```

**Declared in:** [nixos/modules/services/misc/cpuminer-cryptonight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cpuminer-cryptonight.nix)

## `services.cpuminer-cryptonight.threads`

Number of miner threads, defaults to available processors

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/misc/cpuminer-cryptonight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cpuminer-cryptonight.nix)

## `services.cpuminer-cryptonight.url`

URL of mining server

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/cpuminer-cryptonight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cpuminer-cryptonight.nix)

## `services.cpuminer-cryptonight.user`

Username for mining server

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/cpuminer-cryptonight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cpuminer-cryptonight.nix)
