---
title: "services.monetdb"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.monetdb"
license: "MIT"
options: 7
---

# services.monetdb

## `services.monetdb.enable`

Whether to enable the MonetDB database server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/monetdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/monetdb.nix)

## `services.monetdb.package`

The monetdb package to use.

**Type:** `package`

**Default:**

```nix
pkgs.monetdb
```

**Declared in:** [nixos/modules/services/databases/monetdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/monetdb.nix)

## `services.monetdb.dataDir`

Data directory for the dbfarm.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/monetdb"
```

**Declared in:** [nixos/modules/services/databases/monetdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/monetdb.nix)

## `services.monetdb.group`

Group under which MonetDB runs.

**Type:** `string`

**Default:**

```nix
"monetdb"
```

**Declared in:** [nixos/modules/services/databases/monetdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/monetdb.nix)

## `services.monetdb.listenAddress`

Address to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/databases/monetdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/monetdb.nix)

## `services.monetdb.port`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
50000
```

**Declared in:** [nixos/modules/services/databases/monetdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/monetdb.nix)

## `services.monetdb.user`

User account under which MonetDB runs.

**Type:** `string`

**Default:**

```nix
"monetdb"
```

**Declared in:** [nixos/modules/services/databases/monetdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/monetdb.nix)
