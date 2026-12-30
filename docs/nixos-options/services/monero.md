---
title: "services.monero"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.monero"
license: "MIT"
options: 21
---

# services.monero

## `services.monero.enable`

Whether to enable Monero node daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.banlist`

Path to a text file containing IPs to block. Useful to prevent DDoS/deanonymization attacks.

<https://github.com/monero-project/meta/issues/1124>

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
builtins.fetchurl {
  url = "https://raw.githubusercontent.com/rblaine95/monero-banlist/c6eb9413ddc777e7072d822f49923df0b2a94d88/block.txt";
  hash = "";
};
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.dataDir`

The directory where Monero stores its data files.

**Type:** `string`

**Default:**

```nix
"/var/lib/monero"
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.environmentFile`

Path to an EnvironmentFile for the monero service as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

Secrets may be passed to the service by specifying placeholder variables in the Nix config and setting values in the environment file.

Example:

```
# In environment file:
MINING_ADDRESS=888tNkZrPN6JsEgekjMnABU4TBzc2Dt29EPAvkRxbANsAnjyPbb3iQ1YBRk1UXcdRsiKc9dhwMVgN5S9cQUiyoogDavup3H
MONERO_RPC_PASSWORD=correct-horse-battery-staple
```

```
# Service config
services.monero.mining.address = "$MINING_ADDRESS";
services.monero.rpc.password = "$MONERO_RPC_PASSWORD";
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/monero/monerod.env"
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.exclusiveNodes`

List of peer IP addresses to connect to *only*. If given the other peer options will be ignored.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.extraConfig`

Extra lines to be added verbatim to monerod configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.extraNodes`

List of additional peer IP addresses to add to the local list.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.limits.download`

Limit of the download rate in kB/s. Set to `-1` to leave unlimited.

**Type:** `signed integer`

**Default:**

```nix
-1
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.limits.syncSize`

Maximum number of blocks to sync at once. Set to `0` for adaptive.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.limits.threads`

Maximum number of threads used for a parallel job. Set to `0` to leave unlimited.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.limits.upload`

Limit of the upload rate in kB/s. Set to `-1` to leave unlimited.

**Type:** `signed integer`

**Default:**

```nix
-1
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.mining.enable`

Whether to mine monero.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.mining.address`

Monero address where to send mining rewards.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.mining.threads`

Number of threads used for mining. Set to `0` to use all available.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.priorityNodes`

List of peer IP addresses to connect to and attempt to keep the connection open.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.prune`

Whether to prune the blockchain. <https://www.getmonero.org/resources/moneropedia/pruning.html>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.rpc.address`

IP address the RPC server will bind to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.rpc.password`

Password for RPC connections.

> **Warning:** A literal value is written to `monero.conf` in the Nix store, which is world-readable. To keep the password out of the store, set this to a placeholder such as `"$MONERO_RPC_PASSWORD"` and provide the value through [`services.monero.environmentFile`](#servicesmoneroenvironmentfile).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.rpc.port`

Port the RPC server will bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
18081
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.rpc.restricted`

Whether to restrict RPC to view only commands.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)

## `services.monero.rpc.user`

User name for RPC connections.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/monero.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/monero.nix)
