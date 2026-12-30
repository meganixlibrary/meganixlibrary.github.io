---
title: "services.romm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.romm"
license: "MIT"
options: 20
---

# services.romm

## `services.romm.enable`

Whether to enable RomM, a self-hosted ROM manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.package`

The romm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.romm
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.dataDir`

Base path for the ROM library and runtime data (`${dataDir}/{library,resources,assets,config,cache}`).

The ROM library location is fixed to `${dataDir}/library` by upstream. To use an existing ROM collection stored elsewhere, bind-mount it there and make sure it is readable and writable by [`services.romm.user`](#servicesrommuser).

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/romm"
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.database.createLocally`

Whether to create the PostgreSQL database and user locally (peer authentication over the unix socket).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.database.host`

PostgreSQL host. Ignored when [`services.romm.database.createLocally`](#servicesrommdatabasecreatelocally) is set; the password for a remote database is passed as `DB_PASSWD` via [`services.romm.environmentFile`](#servicesrommenvironmentfile).

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"romm"
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.database.port`

PostgreSQL port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5432
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.database.user`

Database user. With [`services.romm.database.createLocally`](#servicesrommdatabasecreatelocally) this must equal [`services.romm.user`](#servicesrommuser).

**Type:** `string`

**Default:**

```nix
"romm"
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.environmentFile`

Environment file with secrets such as metadata provider credentials (`IGDB_CLIENT_ID`, `IGDB_CLIENT_SECRET`, `SCREENSCRAPER_USER`, ...). `ROMM_AUTH_SECRET_KEY` may also be set here; when absent, one is generated and persisted under [`services.romm.dataDir`](#servicesrommdatadir).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.extraEnvironment`

Extra environment variables passed to all RomM services. See <https://docs.romm.app/latest/Getting-Started/Environment-Variables/>.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  WEB_CONCURRENCY = "4";
}
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.group`

Group under which RomM runs.

**Type:** `string`

**Default:**

```nix
"romm"
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.listenAddress`

Address the RomM API binds to. The frontend and downloads are served by the nginx virtual host, not by the API directly.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.nginx.enable`

Whether to serve RomM through a local nginx virtual host, as upstream's container image does. The backend only exposes the API; nginx serves the frontend, ROM downloads (`X-Accel-Redirect`, `mod_zip`) and the cross-origin isolation headers for the emulator. Point external reverse proxies at this virtual host.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.nginx.virtualHost`

Server name of the RomM virtual host.

**Type:** `string`

**Example:**

```nix
"romm.example.org"
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.port`

Port the RomM API listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.redis.createLocally`

Whether to create a dedicated local Redis instance (`services.redis.servers.romm`).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.redis.host`

Redis host. Ignored when [`services.romm.redis.createLocally`](#servicesrommrediscreatelocally) is set; credentials for a remote Redis are passed via [`services.romm.environmentFile`](#servicesrommenvironmentfile) (`REDIS_PASSWORD`, and `RQ_REDIS_URL` for the job queue).

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.redis.port`

Redis port. RomM does not support unix sockets for Redis.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6379
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.user`

User account under which RomM runs.

**Type:** `string`

**Default:**

```nix
"romm"
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)

## `services.romm.watcher.enable`

Whether to run the filesystem watcher that rescans the library on changes.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/romm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/romm.nix)
