---
title: "services.postgrest"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.postgrest"
license: "MIT"
options: 10
---

# services.postgrest

## `services.postgrest.enable`

Whether to enable PostgREST.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/postgrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgrest.nix)

## `services.postgrest.jwtSecretFile`

The secret or JSON Web Key (JWK) (or set) used to decode JWT tokens clients provide for authentication. For security the key must be at least 32 characters long. If this parameter is not specified then PostgREST refuses authentication requests.

<https://docs.postgrest.org/en/stable/references/configuration.html#jwt-secret>

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/jwt_secret"
```

**Declared in:** [nixos/modules/services/databases/postgrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgrest.nix)

## `services.postgrest.pgpassFile`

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

**Declared in:** [nixos/modules/services/databases/postgrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgrest.nix)

## `services.postgrest.settings`

PostgREST configuration as documented in: <https://docs.postgrest.org/en/stable/references/configuration.html#list-of-parameters>

`db-uri` is represented as an attribute set, see [`settings.db-uri`](#servicespostgrestsettingsdb-uri)

> **Note:** The `settings.jwt-secret` option is blocked. Use [`jwtSecretFile`](#servicespostgrestjwtsecretfile) instead.

**Type:** `open submodule of attribute set of (boolean or (unsigned integer, meaning >=0) or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  db-anon-role = "anon";
  db-uri.dbname = "postgres";
  "app.settings.custom" = "value";
}
```

**Declared in:** [nixos/modules/services/databases/postgrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgrest.nix)

## `services.postgrest.settings.admin-server-port`

Specifies the port for the admin server, which can be used for healthchecks.

<https://docs.postgrest.org/en/stable/references/admin_server.html#admin-server>

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/postgrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgrest.nix)

## `services.postgrest.settings.db-config`

Enables the in-database configuration.

<https://docs.postgrest.org/en/stable/references/configuration.html#in-database-configuration>

> **Note:** This is enabled by default upstream, but disabled by default in this module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/postgrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgrest.nix)

## `services.postgrest.settings.db-uri`

libpq connection parameters as documented in:

<https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-PARAMKEYWORDS>

> **Note:** The `settings.db-uri.password` and `settings.db-uri.passfile` options are blocked. Use [`pgpassFile`](#servicespostgrestpgpassfile) instead.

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

**Declared in:** [nixos/modules/services/databases/postgrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgrest.nix)

## `services.postgrest.settings.server-host`

Where to bind the PostgREST web server.

> **Note:** The admin server will also bind here, but potentially exposes sensitive information. Make sure you turn off the admin server, when opening this to the public.
>
> <https://github.com/PostgREST/postgrest/issues/3956>

**Type:** `null or string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/databases/postgrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgrest.nix)

## `services.postgrest.settings.server-port`

The TCP port to bind the web server.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
3000
```

**Declared in:** [nixos/modules/services/databases/postgrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgrest.nix)

## `services.postgrest.settings.server-unix-socket`

Unix domain socket where to bind the PostgREST web server.

**Type:** `null or absolute path`

**Default:**

```nix
"/run/postgrest/postgrest.sock"
```

**Declared in:** [nixos/modules/services/databases/postgrest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/postgrest.nix)
