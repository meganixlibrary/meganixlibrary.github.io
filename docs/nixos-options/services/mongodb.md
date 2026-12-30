---
title: "services.mongodb"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mongodb"
license: "MIT"
options: 13
---

# services.mongodb

## `services.mongodb.enable`

Whether to enable the MongoDB server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/mongodb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/mongodb.nix)

## `services.mongodb.enableAuth`

Enable client authentication. Creates a default superuser with username root!

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/mongodb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/mongodb.nix)

## `services.mongodb.package`

The mongodb package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mongodb
```

**Example:**

```nix
pkgs.mongodb-ce
```

**Declared in:** [nixos/modules/services/databases/mongodb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/mongodb.nix)

## `services.mongodb.bind_ip`

IP to bind to

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/databases/mongodb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/mongodb.nix)

## `services.mongodb.dbpath`

Location where MongoDB stores its files

**Type:** `string`

**Default:**

```nix
"/var/db/mongodb"
```

**Declared in:** [nixos/modules/services/databases/mongodb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/mongodb.nix)

## `services.mongodb.extraConfig`

MongoDB extra configuration in YAML format

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  storage.journal.enabled: false
''
```

**Declared in:** [nixos/modules/services/databases/mongodb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/mongodb.nix)

## `services.mongodb.initialRootPasswordFile`

Path to the file containing the password for the root user if auth is enabled.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/mongodb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/mongodb.nix)

## `services.mongodb.initialScript`

A file containing MongoDB statements to execute on first startup.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/mongodb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/mongodb.nix)

## `services.mongodb.mongoshPackage`

The mongosh package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mongosh
```

**Declared in:** [nixos/modules/services/databases/mongodb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/mongodb.nix)

## `services.mongodb.pidFile`

Location of MongoDB pid file

**Type:** `string`

**Default:**

```nix
"/run/mongodb.pid"
```

**Declared in:** [nixos/modules/services/databases/mongodb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/mongodb.nix)

## `services.mongodb.quiet`

quieter output

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/mongodb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/mongodb.nix)

## `services.mongodb.replSetName`

If this instance is part of a replica set, set its name here. Otherwise, leave empty to run as single node.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/databases/mongodb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/mongodb.nix)

## `services.mongodb.user`

User account under which MongoDB runs

**Type:** `string`

**Default:**

```nix
"mongodb"
```

**Declared in:** [nixos/modules/services/databases/mongodb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/mongodb.nix)
