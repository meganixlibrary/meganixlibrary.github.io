---
title: "services.rethinkdb"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rethinkdb"
license: "MIT"
options: 5
---

# services.rethinkdb

## `services.rethinkdb.enable`

Whether to enable RethinkDB server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/rethinkdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/rethinkdb.nix)

## `services.rethinkdb.dbpath`

Location where RethinkDB stores its data, 1 data directory per instance.

**Type:** `unspecified value`

**Default:**

```nix
"/var/db/rethinkdb"
```

**Declared in:** [nixos/modules/services/databases/rethinkdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/rethinkdb.nix)

## `services.rethinkdb.group`

Group which rethinkdb user belongs to.

**Type:** `unspecified value`

**Default:**

```nix
"rethinkdb"
```

**Declared in:** [nixos/modules/services/databases/rethinkdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/rethinkdb.nix)

## `services.rethinkdb.pidpath`

Location where each instance's pid file is located.

**Type:** `unspecified value`

**Default:**

```nix
"/run/rethinkdb"
```

**Declared in:** [nixos/modules/services/databases/rethinkdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/rethinkdb.nix)

## `services.rethinkdb.user`

User account under which RethinkDB runs.

**Type:** `unspecified value`

**Default:**

```nix
"rethinkdb"
```

**Declared in:** [nixos/modules/services/databases/rethinkdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/rethinkdb.nix)
