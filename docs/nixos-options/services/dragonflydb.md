---
title: "services.dragonflydb"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dragonflydb"
license: "MIT"
options: 10
---

# services.dragonflydb

## `services.dragonflydb.enable`

Whether to enable DragonflyDB.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/dragonflydb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dragonflydb.nix)

## `services.dragonflydb.bind`

The IP interface to bind to. `null` means "all interfaces".

**Type:** `null or string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/databases/dragonflydb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dragonflydb.nix)

## `services.dragonflydb.cacheMode`

Once this mode is on, Dragonfly will evict items least likely to be stumbled upon in the future but only when it is near maxmemory limit.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/dragonflydb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dragonflydb.nix)

## `services.dragonflydb.dbNum`

Maximum number of supported databases for `select`

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/dragonflydb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dragonflydb.nix)

## `services.dragonflydb.keysOutputLimit`

Maximum number of returned keys in keys command. `keys` is a dangerous command. We truncate its result to avoid blowup in memory when fetching too many keys.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
8192
```

**Declared in:** [nixos/modules/services/databases/dragonflydb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dragonflydb.nix)

## `services.dragonflydb.maxMemory`

The maximum amount of memory to use for storage (in bytes). `null` means this will be automatically set.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/dragonflydb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dragonflydb.nix)

## `services.dragonflydb.memcachePort`

To enable memcached compatible API on this port. `null` means disabled.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/dragonflydb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dragonflydb.nix)

## `services.dragonflydb.port`

The TCP port to accept connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6379
```

**Declared in:** [nixos/modules/services/databases/dragonflydb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dragonflydb.nix)

## `services.dragonflydb.requirePass`

Password for database

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"letmein!"
```

**Declared in:** [nixos/modules/services/databases/dragonflydb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dragonflydb.nix)

## `services.dragonflydb.user`

The user to run DragonflyDB as

**Type:** `string`

**Default:**

```nix
"dragonfly"
```

**Declared in:** [nixos/modules/services/databases/dragonflydb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dragonflydb.nix)
