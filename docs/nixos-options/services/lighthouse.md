---
title: "services.lighthouse"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lighthouse"
license: "MIT"
options: 28
---

# services.lighthouse

## `services.lighthouse.package`

The lighthouse package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lighthouse
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon`

Beacon node

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.enable`

Whether to enable Lightouse Beacon node.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.address`

Listen address of Beacon node.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.dataDir`

Directory where data will be stored. Each chain will be stored under it's own specific subdirectory.

**Type:** `string`

**Default:**

```nix
"/var/lib/lighthouse-beacon"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.disableDepositContractSync`

Explicitly disables syncing of deposit logs from the execution node. This overrides any previous option that depends on it. Useful if you intend to run a non-validating beacon node.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.execution.address`

Listen address for the execution layer.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.execution.jwtPath`

Path for the jwt secret required to connect to the execution layer.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.execution.port`

Port number the Beacon node will be listening on for the execution layer.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8551
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.extraArgs`

Additional arguments passed to the lighthouse beacon command.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
""
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.http.enable`

Whether to enable Beacon node http api.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.http.address`

Listen address of Beacon node RPC service.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.http.port`

Port number of Beacon node RPC service.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5052
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.metrics.enable`

Whether to enable Beacon node prometheus metrics.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.metrics.address`

Listen address of Beacon node metrics service.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.metrics.port`

Port number of Beacon node metrics service.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5054
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.openFirewall`

Open the port in the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.beacon.port`

Port number the Beacon node will be listening on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9000
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.extraArgs`

Additional arguments passed to every lighthouse command.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
""
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.network`

The network to connect to. Mainnet is the default ethereum network.

**Type:** `one of "mainnet", "gnosis", "chiado", "sepolia", "holesky"`

**Default:**

```nix
"mainnet"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.validator`

Validator node

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.validator.enable`

Enable Lightouse Validator node.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.validator.beaconNodes`

Beacon nodes to connect to.

**Type:** `list of string`

**Default:**

```nix
[
  "http://localhost:5052"
]
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.validator.dataDir`

Directory where data will be stored. Each chain will be stored under it's own specific subdirectory.

**Type:** `string`

**Default:**

```nix
"/var/lib/lighthouse-validator"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.validator.extraArgs`

Additional arguments passed to the lighthouse validator command.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
""
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.validator.metrics.enable`

Whether to enable Validator node prometheus metrics.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.validator.metrics.address`

Listen address of Validator node metrics service.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)

## `services.lighthouse.validator.metrics.port`

Port number of Validator node metrics service.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5056
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/lighthouse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/lighthouse.nix)
