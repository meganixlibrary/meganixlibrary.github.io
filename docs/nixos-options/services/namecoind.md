---
title: "services.namecoind"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.namecoind"
license: "MIT"
options: 12
---

# services.namecoind

## `services.namecoind.enable`

Whether to enable namecoind, Namecoin client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/namecoind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/namecoind.nix)

## `services.namecoind.extraNodes`

List of additional peer IP addresses to connect to.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/namecoind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/namecoind.nix)

## `services.namecoind.generate`

Whether to generate (mine) Namecoins.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/namecoind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/namecoind.nix)

## `services.namecoind.rpc.address`

IP address the RPC server will bind to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/namecoind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/namecoind.nix)

## `services.namecoind.rpc.allowFrom`

List of IP address ranges allowed to use the RPC API. Wiledcards (\*) can be user to specify a range.

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/namecoind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/namecoind.nix)

## `services.namecoind.rpc.certificate`

Certificate file for securing RPC connections.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/namecoind/server.cert"
```

**Declared in:** [nixos/modules/services/networking/namecoind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/namecoind.nix)

## `services.namecoind.rpc.key`

Key file for securing RPC connections.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/namecoind/server.pem"
```

**Declared in:** [nixos/modules/services/networking/namecoind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/namecoind.nix)

## `services.namecoind.rpc.password`

Password for RPC connections.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/namecoind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/namecoind.nix)

## `services.namecoind.rpc.port`

Port the RPC server will bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8332
```

**Declared in:** [nixos/modules/services/networking/namecoind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/namecoind.nix)

## `services.namecoind.rpc.user`

User name for RPC connections.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/namecoind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/namecoind.nix)

## `services.namecoind.trustedNodes`

List of the only peer IP addresses to connect to. If specified no other connection will be made.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/namecoind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/namecoind.nix)

## `services.namecoind.wallet`

Wallet file. The ownership of the file has to be namecoin:namecoin, and the permissions must be 0640.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/namecoind/wallet.dat"
```

**Declared in:** [nixos/modules/services/networking/namecoind.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/namecoind.nix)
