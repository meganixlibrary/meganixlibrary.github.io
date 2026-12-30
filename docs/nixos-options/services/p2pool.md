---
title: "services.p2pool"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.p2pool"
license: "MIT"
options: 14
---

# services.p2pool

## `services.p2pool.enable`

Whether to enable Monero P2Pool node daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/p2pool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/p2pool.nix)

## `services.p2pool.package`

The p2pool package to use.

**Type:** `package`

**Default:**

```nix
pkgs.p2pool
```

**Declared in:** [nixos/modules/services/networking/p2pool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/p2pool.nix)

## `services.p2pool.dataDir`

The directory where p2pool stores its data files.

**Type:** `string`

**Default:**

```nix
"/var/lib/p2pool"
```

**Declared in:** [nixos/modules/services/networking/p2pool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/p2pool.nix)

## `services.p2pool.environmentFile`

Path to an EnvironmentFile for the p2pool service as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

Secrets may be passed to the service by specifying placeholder variables in the Nix config and setting values in the environment file.

Example:

```
# In environment file:
WALLET_ADDRESS=888tNkZrPN6JsEgekjMnABU4TBzc2Dt29EPAvkRxbANsAnjyPbb3iQ1YBRk1UXcdRsiKc9dhwMVgN5S9cQUiyoogDavup3H
```

```
# Service config
services.p2pool.walletAddress = "$WALLET_ADDRESS";
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/p2pool/p2pool.env"
```

**Declared in:** [nixos/modules/services/networking/p2pool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/p2pool.nix)

## `services.p2pool.extraArgs`

List of extra command-line arguments to be passed to the P2Pool daemon.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--out-peers 12"
  "--in-peers 8"
]
```

**Declared in:** [nixos/modules/services/networking/p2pool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/p2pool.nix)

## `services.p2pool.host`

The IP address of your Monero node.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/p2pool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/p2pool.nix)

## `services.p2pool.logLevel`

Log level for the P2Pool node. (Between 0 - 6)

**Type:** `integer between 0 and 6 (both inclusive)`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/networking/p2pool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/p2pool.nix)

## `services.p2pool.rpcPort`

Monero daemon RPC API port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
18081
```

**Declared in:** [nixos/modules/services/networking/p2pool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/p2pool.nix)

## `services.p2pool.sidechain`

Which sidechain to mine on. (null for Main, "mini" or "nano" for the Mini and Nano chains.)

**Type:** `null or one of "mini", "nano"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/p2pool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/p2pool.nix)

## `services.p2pool.socks5.enable`

Whether to enable connecting to a SOCKS5 proxy for outgoing connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/p2pool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/p2pool.nix)

## `services.p2pool.socks5.ip`

IP address of the SOCKS5 proxy to connect to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/p2pool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/p2pool.nix)

## `services.p2pool.socks5.port`

The port number of the SOCKS5 proxy.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9050
```

**Declared in:** [nixos/modules/services/networking/p2pool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/p2pool.nix)

## `services.p2pool.walletAddress`

The Monero wallet address used for mining payouts. It's recommended to store your wallet address in an environment file to avoid it being saved in the nix store. See [`services.p2pool.environmentFile`](#servicesp2poolenvironmentfile) for more details.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/p2pool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/p2pool.nix)

## `services.p2pool.zmqPort`

Monero daemon ZMQ pub port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
18083
```

**Declared in:** [nixos/modules/services/networking/p2pool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/p2pool.nix)
