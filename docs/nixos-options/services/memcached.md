---
title: "services.memcached"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.memcached"
license: "MIT"
options: 8
---

# services.memcached

## `services.memcached.enable`

Whether to enable Memcached.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/memcached.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memcached.nix)

## `services.memcached.enableUnixSocket`

Whether to enable Unix Domain Socket at /run/memcached/memcached.sock instead of listening on an IP address and port. The `listen` and `port` options are ignored.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/memcached.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memcached.nix)

## `services.memcached.extraOptions`

A list of extra options that will be added as a suffix when running memcached.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/databases/memcached.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memcached.nix)

## `services.memcached.listen`

The IP address to bind to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/databases/memcached.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memcached.nix)

## `services.memcached.maxConnections`

The maximum number of simultaneous connections.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
1024
```

**Declared in:** [nixos/modules/services/databases/memcached.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memcached.nix)

## `services.memcached.maxMemory`

The maximum amount of memory to use for storage, in MiB (1024×1024 bytes).

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
64
```

**Declared in:** [nixos/modules/services/databases/memcached.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memcached.nix)

## `services.memcached.port`

The port to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
11211
```

**Declared in:** [nixos/modules/services/databases/memcached.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memcached.nix)

## `services.memcached.user`

The user to run Memcached as

**Type:** `string`

**Default:**

```nix
"memcached"
```

**Declared in:** [nixos/modules/services/databases/memcached.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memcached.nix)
