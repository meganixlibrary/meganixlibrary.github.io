---
title: "services.postgres-websockets"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.postgres-websockets"
license: "MIT"
options: 6
---

# services.postgres-websockets

## `services.postgres-websockets.enable`

Whether to enable postgres-websockets.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/postgres-websockets.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgres-websockets.nix)

## `services.postgres-websockets.environment`

postgres-websockets configuration as defined in: <https://github.com/diogob/postgres-websockets/blob/master/src/PostgresWebsockets/Config.hs#L71-L87>

`PGWS_DB_URI` is represented as an attribute set, see [`environment.PGWS_DB_URI`](#servicespostgres-websocketsenvironmentpgws_db_uri)

> **Note:** The `environment.PGWS_JWT_SECRET` option is blocked. Use [`jwtSecretFile`](#servicespostgres-websocketsjwtsecretfile) instead.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PGWS_LISTEN_CHANNEL = "my_channel";
  PGWS_DB_URI.dbname = "postgres";
}
```

**Declared in:** [nixos/modules/services/databases/postgres-websockets.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgres-websockets.nix)

## `services.postgres-websockets.environment.PGWS_DB_URI`

libpq connection parameters as documented in:

<https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-PARAMKEYWORDS>

> **Note:** The `environment.PGWS_DB_URI.password` and `environment.PGWS_DB_URI.passfile` options are blocked. Use [`pgpassFile`](#servicespostgres-websocketspgpassfile) instead.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  host = "localhost";
  dbname = "postgres";
}
```

**Declared in:** [nixos/modules/services/databases/postgres-websockets.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgres-websockets.nix)

## `services.postgres-websockets.environment.PGWS_HOST`

Address the server will listen for websocket connections.

**Type:** `null or string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/databases/postgres-websockets.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgres-websockets.nix)

## `services.postgres-websockets.jwtSecretFile`

Secret used to sign JWT tokens used to open communications channels.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/jwt_secret"
```

**Declared in:** [nixos/modules/services/databases/postgres-websockets.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgres-websockets.nix)

## `services.postgres-websockets.pgpassFile`

The password to authenticate to PostgreSQL with. Not needed for peer or trust based authentication.

The file must be a valid `.pgpass` file as described in: <https://www.postgresql.org/docs/current/libpq-pgpass.html>

In most cases, the following will be enough:

```
*:*:*:*:<password>
```

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/db_password"
```

**Declared in:** [nixos/modules/services/databases/postgres-websockets.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgres-websockets.nix)
