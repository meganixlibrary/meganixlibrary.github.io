---
title: "services.ferretdb"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ferretdb"
license: "MIT"
options: 7
---

# services.ferretdb

## `services.ferretdb.enable`

Whether to enable FerretDB, an Open Source MongoDB alternative.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/ferretdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/ferretdb.nix)

## `services.ferretdb.package`

The ferretdb package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ferretdb
```

**Declared in:** [nixos/modules/services/databases/ferretdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/ferretdb.nix)

## `services.ferretdb.settings`

Additional configuration for FerretDB, see <https://docs.ferretdb.io/configuration/flags/> for supported values.

**Type:** `open submodule of attribute set of string`

**Example:**

```nix
{
  FERRETDB_LOG_LEVEL = "warn";
  FERRETDB_MODE = "normal";
}
```

**Declared in:** [nixos/modules/services/databases/ferretdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/ferretdb.nix)

## `services.ferretdb.settings.FERRETDB_HANDLER`

Backend handler

**Type:** `one of "sqlite", "pg"`

**Default:**

```nix
"sqlite"
```

**Declared in:** [nixos/modules/services/databases/ferretdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/ferretdb.nix)

## `services.ferretdb.settings.FERRETDB_POSTGRESQL_URL`

PostgreSQL URL for 'pg' handler

**Type:** `string`

**Default:**

```nix
"postgres://ferretdb@localhost/ferretdb?host=/run/postgresql"
```

**Declared in:** [nixos/modules/services/databases/ferretdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/ferretdb.nix)

## `services.ferretdb.settings.FERRETDB_SQLITE_URL`

SQLite URI (directory) for 'sqlite' handler

**Type:** `string`

**Default:**

```nix
"file:/var/lib/ferretdb/"
```

**Declared in:** [nixos/modules/services/databases/ferretdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/ferretdb.nix)

## `services.ferretdb.settings.FERRETDB_TELEMETRY`

Enable or disable basic telemetry.

See <https://docs.ferretdb.io/telemetry/> for more information.

**Type:** `one of "enable", "disable"`

**Default:**

```nix
"disable"
```

**Declared in:** [nixos/modules/services/databases/ferretdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/ferretdb.nix)
