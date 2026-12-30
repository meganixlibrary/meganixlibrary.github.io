---
title: "services.immich"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.immich"
license: "MIT"
options: 27
---

# services.immich

## `services.immich.enable`

Whether to enable Immich.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.package`

The immich package to use.

**Type:** `package`

**Default:**

```nix
pkgs.immich
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.accelerationDevices`

A list of device paths to hardware acceleration devices that immich should have access to. This is useful when transcoding media files. The special value `[ ]` will disallow all devices using `PrivateDevices`. `null` will give access to all devices.

**Type:** `null or (list of string)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/dev/dri/renderD128"
]
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.database.enable`

Whether to enable the postgresql database for use with immich. See `services.postgresql`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.database.package`

The postgresql package providing the client programs that immich uses, most notably the `pg_dumpall` of its database backup job.

These programs refuse to talk to a server that is newer than themselves, so this must not be older than the server reachable at [`services.immich.database.host`](#servicesimmichdatabasehost). It is derived from [`services.postgresql.package`](postgresql.md#servicespostgresqlpackage) whenever the postgresql module is enabled on this host; set it explicitly when the database lives on another machine.

**Type:** `package`

**Default:**

```nix
if config.services.postgresql.enable then
  config.services.postgresql.package
else
  pkgs.postgresql
```

**Example:**

```nix
pkgs.postgresql_18
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.database.createDB`

Whether to enable the automatic creation of the database for immich.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.database.host`

Hostname or address of the postgresql server. If an absolute path is given here, it will be interpreted as a unix socket path.

**Type:** `string`

**Default:**

```nix
"/run/postgresql"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.database.name`

The name of the immich database.

**Type:** `string`

**Default:**

```nix
"immich"
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.database.port`

Port of the postgresql server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5432
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.database.setupSQL`

Path to the SQL script that installs and updates the PostgreSQL extensions required by immich and reindexes VectorChord after upgrades.

**Type:** `absolute path` (read only)

**Default:**

the generated immich PostgreSQL setup SQL

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.database.user`

The database user for immich.

**Type:** `string`

**Default:**

```nix
"immich"
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.environment`

Extra configuration environment variables. Refer to the [documentation](https://immich.app/docs/install/environment-variables) for options tagged with 'server', 'api' or 'microservices'.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  IMMICH_LOG_LEVEL = "verbose";
}
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.group`

The group immich should run as.

**Type:** `string`

**Default:**

```nix
"immich"
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.host`

The host that immich will listen on. Set to an empty string (`""`) to listen on all interfaces.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.machine-learning.enable`

Whether to enable immich's machine-learning functionality to detect faces and search for objects.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.machine-learning.environment`

Extra configuration environment variables. Refer to the [documentation](https://immich.app/docs/install/environment-variables) for options tagged with 'machine-learning'.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MACHINE_LEARNING_MODEL_TTL = "600";
}
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.mediaLocation`

Directory used to store media files. If it is not the default, the directory has to be created manually such that the immich user is able to read and write to it.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/immich"
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.openFirewall`

Whether to open the immich port in the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.port`

The port that immich will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2283
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.redis.enable`

Whether to enable a redis cache for use with immich.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.redis.host`

The host that redis will listen on.

**Type:** `string`

**Default:**

```nix
config.services.redis.servers.immich.unixSocket
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.redis.port`

The port that redis will listen on. Set to zero to disable TCP.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.secretsFile`

Path of a file with extra environment variables to be loaded from disk. This file is not added to the nix store, so it can be used to pass secrets to immich. Refer to the [documentation](https://immich.app/docs/install/environment-variables) for options.

To set a database password set this to a file containing:

```
DB_PASSWORD=<pass>
```

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/immich"
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.settings`

Configuration for Immich. See <https://immich.app/docs/install/config-file/> or navigate to <https://my.immich.app/admin/system-settings> for options and defaults. Setting it to `null` allows configuring Immich in the web interface. You can load secret values from a file in this configuration by setting `somevalue._secret = "/path/to/file"` instead of setting `somevalue` directly.

**Type:** `null or (open submodule of (JSON value))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.settings.newVersionCheck.enabled`

Check for new versions. This feature relies on periodic communication with github.com.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.settings.server.externalDomain`

Domain for publicly shared links, including `http(s)://`.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)

## `services.immich.user`

The user immich should run as.

**Type:** `string`

**Default:**

```nix
"immich"
```

**Declared in:** [nixos/modules/services/web-apps/immich.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/immich.nix)
