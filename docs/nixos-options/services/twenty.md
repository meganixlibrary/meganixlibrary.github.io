---
title: "services.twenty"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.twenty"
license: "MIT"
options: 12
---

# services.twenty

## `services.twenty.enable`

Whether to enable Twenty.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/twenty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/twenty.nix)

## `services.twenty.package`

The twenty package to use.

**Type:** `package`

**Default:**

```nix
pkgs.twenty
```

**Declared in:** [nixos/modules/services/web-apps/twenty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/twenty.nix)

## `services.twenty.database.createLocally`

Whether to enable and set up PostgreSQL locally.

If instead you want to connect to a remote database, set `PG_DATABASE_URL` in [`services.twenty.secretsFile`](#servicestwentysecretsfile).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/twenty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/twenty.nix)

## `services.twenty.encryptionKeyFile`

Primary key used to encrypt secrets at rest.

Generate by running `openssl rand -base64 32`.

<https://docs.twenty.com/developers/self-host/capabilities/setup#encryption-keys>

**Type:** `absolute path not in the Nix store`

**Declared in:** [nixos/modules/services/web-apps/twenty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/twenty.nix)

## `services.twenty.environmentVariables`

Additional environment variables to provide to Twenty. See [Twenty setup](https://docs.twenty.com/developers/self-host/capabilities/setup).

If you are providing secrets please consider the options under [`services.twenty.secretsFile`](#servicestwentysecretsfile).

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/twenty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/twenty.nix)

## `services.twenty.openFirewall`

Whether to enable open the Twenty TCP port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/twenty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/twenty.nix)

## `services.twenty.port`

The port that Twenty will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/twenty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/twenty.nix)

## `services.twenty.redis.createLocally`

Whether to enable and set up a Redis database locally.

If instead you want to connect to a remote redis, set `REDIS_URL` in [`services.twenty.secretsFile`](#servicestwentysecretsfile).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/twenty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/twenty.nix)

## `services.twenty.redis.port`

Port for Redis to listen on.

Ideally we would disable TCP entirely and connect to Redis over a Unix socket, but Twenty doesn't support connecting to Redis over a socket: <https://github.com/twentyhq/twenty/issues/28660>

If Twenty gains support for connecting via a Unix socket, this option will be removed!

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
18243
```

**Declared in:** [nixos/modules/services/web-apps/twenty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/twenty.nix)

## `services.twenty.secretsFile`

Path of a file with extra environment variables to be loaded from disk. This file is not added to the nix store, so it can be used to pass secrets to Twenty. Refer to the [documentation](https://docs.twenty.com/developers/self-host/capabilities/setup) for options.

To set a database password set this to a file containing a [PostgreSQL connection uri](https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-CONNSTRING-URIS):

```
PG_DATABASE_URL=postgres://...
```

To configure redis, include a [Redis Connection URL](https://redis.io/docs/latest/develop/clients/connection-urls/). Note that it must be compatible with both `node-redis` and `ioredis`! See <https://github.com/twentyhq/twenty/issues/28660> for more detail.

```
REDIS_URL=redis://...
```

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/twenty"
```

**Declared in:** [nixos/modules/services/web-apps/twenty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/twenty.nix)

## `services.twenty.serverUrl`

Base URL for the server.

**Type:** `string`

**Example:**

```nix
"http://localhost:3000"
```

**Declared in:** [nixos/modules/services/web-apps/twenty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/twenty.nix)

## `services.twenty.storage.local.enable`

Whether to enable local storage.

If you disable this, you will need to manually configure some other type of storage, such as [S3 Storage](https://docs.twenty.com/developers/self-host/capabilities/setup#s3-storage).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/twenty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/twenty.nix)
