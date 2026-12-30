---
title: "services.geth"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.geth"
license: "MIT"
options: 25
---

# services.geth

## `services.geth`

Specification of one or more geth instances.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.enable`

Whether to enable Go Ethereum Node.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.package`

The geth package to use.

**Type:** `package`

**Default:**

```nix
pkgs.go-ethereum.geth
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.authrpc.enable`

Whether to enable Go Ethereum Auth RPC API.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.authrpc.address`

Listen address of Go Ethereum Auth RPC API.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.authrpc.jwtsecret`

Path to a JWT secret for authenticated RPC endpoint.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"/var/run/geth/jwtsecret"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.authrpc.port`

Port number of Go Ethereum Auth RPC API.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8551
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.authrpc.vhosts`

List of virtual hostnames from which to accept requests.

**Type:** `null or (list of string)`

**Default:**

```nix
[
  "localhost"
]
```

**Example:**

```nix
[
  "localhost"
  "geth.example.org"
]
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.extraArgs`

Additional arguments passed to Go Ethereum.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.gcmode`

Blockchain garbage collection mode.

**Type:** `one of "full", "archive"`

**Default:**

```nix
"full"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.http.enable`

Whether to enable Go Ethereum HTTP API.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.http.address`

Listen address of Go Ethereum HTTP API.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.http.apis`

APIs to enable over WebSocket

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "net"
  "eth"
]
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.http.port`

Port number of Go Ethereum HTTP API.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8545
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.maxpeers`

Maximum peers to connect to.

**Type:** `signed integer`

**Default:**

```nix
50
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.metrics.enable`

Whether to enable Go Ethereum prometheus metrics.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.metrics.address`

Listen address of Go Ethereum metrics service.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.metrics.port`

Port number of Go Ethereum metrics service.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6060
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.network`

The network to connect to. Mainnet (null) is the default ethereum network.

**Type:** `null or one of "holesky", "sepolia"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.port`

Port number Go Ethereum will be listening on, both TCP and UDP.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
30303
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.syncmode`

Blockchain sync mode.

**Type:** `one of "snap", "fast", "full", "light"`

**Default:**

```nix
"snap"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.websocket.enable`

Whether to enable Go Ethereum WebSocket API.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.websocket.address`

Listen address of Go Ethereum WebSocket API.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.websocket.apis`

APIs to enable over WebSocket

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "net"
  "eth"
]
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)

## `services.geth.<name>.websocket.port`

Port number of Go Ethereum WebSocket API.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8546
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/geth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/geth.nix)
