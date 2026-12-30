---
title: "services.erigon"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.erigon"
license: "MIT"
options: 5
---

# services.erigon

## `services.erigon.enable`

Whether to enable Ethereum implementation on the efficiency frontier.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/erigon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/erigon.nix)

## `services.erigon.package`

The erigon package to use.

**Type:** `package`

**Default:**

```nix
pkgs.erigon
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/erigon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/erigon.nix)

## `services.erigon.extraArgs`

Additional arguments passed to Erigon

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/erigon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/erigon.nix)

## `services.erigon.secretJwtPath`

Path to the secret jwt used for the http api authentication.

**Type:** `absolute path`

**Default:**

```nix
""
```

**Example:**

```nix
"config.age.secrets.ERIGON_JWT.path"
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/erigon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/erigon.nix)

## `services.erigon.settings`

Configuration for Erigon Refer to <https://github.com/ledgerwatch/erigon#usage> for details on supported values.

**Type:** `TOML value`

**Default:**

```nix
{
  datadir = "/var/lib/erigon";
  chain = "mainnet";
  http = true;
  "http.port" = 8545;
  "http.api" = ["eth" "debug" "net" "trace" "web3" "erigon"];
  ws = true;
  port = 30303;
  "authrpc.port" = 8551;
  "torrent.port" = 42069;
  "private.api.addr" = "localhost:9090";
  "log.console.verbosity" = 3; # info
}
```

**Example:**

```nix
{
  "authrpc.port" = 8551;
  chain = "mainnet";
  datadir = "/var/lib/erigon";
  http = true;
  "http.api" = [
    "eth"
    "debug"
    "net"
    "trace"
    "web3"
    "erigon"
  ];
  "http.port" = 8545;
  "log.console.verbosity" = 3;
  port = 30303;
  "private.api.addr" = "localhost:9090";
  "torrent.port" = 42069;
  ws = true;
}
```

**Declared in:** [nixos/modules/services/blockchain/ethereum/erigon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/blockchain/ethereum/erigon.nix)
