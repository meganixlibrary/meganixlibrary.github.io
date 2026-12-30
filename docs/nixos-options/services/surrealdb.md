---
title: "services.surrealdb"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.surrealdb"
license: "MIT"
options: 6
---

# services.surrealdb

## `services.surrealdb.enable`

Whether to enable SurrealDB, a scalable, distributed, collaborative, document-graph database, for the realtime web.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/surrealdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/surrealdb.nix)

## `services.surrealdb.package`

The surrealdb package to use.

**Type:** `package`

**Default:**

```nix
pkgs.surrealdb
```

**Declared in:** [nixos/modules/services/databases/surrealdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/surrealdb.nix)

## `services.surrealdb.dbPath`

The path that surrealdb will write data to. Use null for in-memory. Can be one of "memory", "rocksdb://:path", "surrealkv://:path", "tikv://:addr", "fdb://:addr".

**Type:** `string`

**Default:**

```nix
"rocksdb:///var/lib/surrealdb/"
```

**Example:**

```nix
"memory"
```

**Declared in:** [nixos/modules/services/databases/surrealdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/surrealdb.nix)

## `services.surrealdb.extraFlags`

Specify a list of additional command line flags.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--allow-all"
  "--user"
  "root"
  "--pass"
  "root"
]
```

**Declared in:** [nixos/modules/services/databases/surrealdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/surrealdb.nix)

## `services.surrealdb.host`

The host that surrealdb will connect to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/databases/surrealdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/surrealdb.nix)

## `services.surrealdb.port`

The port that surrealdb will connect to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8000
```

**Example:**

```nix
8000
```

**Declared in:** [nixos/modules/services/databases/surrealdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/surrealdb.nix)
