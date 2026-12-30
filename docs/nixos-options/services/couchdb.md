---
title: "services.couchdb"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.couchdb"
license: "MIT"
options: 16
---

# services.couchdb

## `services.couchdb.enable`

Whether to enable CouchDB Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.package`

The couchdb3 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.couchdb3
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.adminPass`

Couchdb (i.e. fauxton) account with permission for all dbs and tasks.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.adminUser`

Couchdb (i.e. fauxton) account with permission for all dbs and tasks.

**Type:** `string`

**Default:**

```nix
"admin"
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.argsFile`

vm.args configuration. Overrides Couchdb's Erlang VM parameters file.

**Type:** `absolute path`

**Default:**

```nix
"config.services.couchdb.package/etc/vm.args"
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.bindAddress`

Defines the IP address by which CouchDB will be accessible.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.configFile`

Configuration file for persisting runtime changes. File needs to be readable and writable from couchdb user/group.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/couchdb/local.ini"
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.databaseDir`

Specifies location of CouchDB database files (\*.couch named). This location should be writable and readable for the user the CouchDB service runs as (couchdb by default).

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/couchdb"
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.extraConfig`

Extra configuration options for CouchDB

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.extraConfigFiles`

Extra configuration files. Overrides any other configuration. You can use this to setup the Admin user without putting the password in your nix store.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.group`

Group account under which couchdb runs.

**Type:** `string`

**Default:**

```nix
"couchdb"
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.logFile`

Specifies the location of file for logging output.

**Type:** `absolute path`

**Default:**

```nix
"/var/log/couchdb.log"
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.port`

Defined the port number to listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5984
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.uriFile`

This file contains the full URI that can be used to access this instance of CouchDB. It is used to help discover the port CouchDB is running on (if it was set to 0 (e.g. automatically assigned any free one). This file should be writable and readable for the user that runs the CouchDB service (couchdb by default).

**Type:** `absolute path`

**Default:**

```nix
"/run/couchdb/couchdb.uri"
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.user`

User account under which couchdb runs.

**Type:** `string`

**Default:**

```nix
"couchdb"
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)

## `services.couchdb.viewIndexDir`

Specifies location of CouchDB view index files. This location should be writable and readable for the user that runs the CouchDB service (couchdb by default).

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/couchdb"
```

**Declared in:** [nixos/modules/services/databases/couchdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/couchdb.nix)
