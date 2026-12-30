---
title: "services.bitmagnet"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bitmagnet"
license: "MIT"
options: 18
---

# services.bitmagnet

## `services.bitmagnet.enable`

Whether to enable Bitmagnet service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.package`

The bitmagnet package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bitmagnet
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.group`

Group of user running bitmagnet

**Type:** `string`

**Default:**

```nix
"bitmagnet"
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.openFirewall`

Open DHT ports in firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.settings`

Bitmagnet configuration (https://bitmagnet.io/setup/configuration.html).

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.settings.dht_server`

DHT server settings

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.settings.dht_server.port`

DHT listen port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3334
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.settings.http_server`

HTTP server settings

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.settings.http_server.local_address`

HTTP server listen address

**Type:** `string`

**Default:**

```nix
":3333"
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.settings.postgres`

PostgreSQL database configuration

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.settings.postgres.host`

Address, hostname or Unix socket path of the database server

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.settings.postgres.name`

Database name to connect to

**Type:** `string`

**Default:**

```nix
"bitmagnet"
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.settings.postgres.password`

Password for database user

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.settings.postgres.user`

User to connect as

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.settings.tmdb`

TMDB api settings

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.settings.tmdb.api_key`

TMDB api key, to avoid api limits. Leave null to use the default shared key.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.useLocalPostgresDB`

Use a local postgresql database, create user and database

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)

## `services.bitmagnet.user`

User running bitmagnet

**Type:** `string`

**Default:**

```nix
"bitmagnet"
```

**Declared in:** [nixos/modules/services/torrent/bitmagnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/bitmagnet.nix)
