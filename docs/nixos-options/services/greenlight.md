---
title: "services.greenlight"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.greenlight"
license: "MIT"
options: 19
---

# services.greenlight

## `services.greenlight.enable`

Whether to enable Greenlight web interface for BigBlueButton.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.package`

The greenlight package to use.

**Type:** `package`

**Default:**

```nix
pkgs.greenlight
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.configureNginx`

Configure nginx as a reverse proxy for Greenlight. Alternatively you can configure a reverse-proxy of your choice to serve specific paths. Take a look at Greenlight's provided reverse proxy configurations at `https://github.com/bigbluebutton/greenlight/blob/master/greenlight-v3.nginx`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.database.createLocally`

Whether to configure a local PostgreSQL server and database for Greenlight. The connection is performed via Unix sockets.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.database.host`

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

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.database.name`

The name of the Greenlight database.

**Type:** `string`

**Default:**

```nix
"greenlight"
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.database.passwordFile`

A file containing the password corresponding to [`services.greenlight.database.user`](#servicesgreenlightdatabaseuser).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/greenlight-db-password"
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.database.port`

Port of the postgresql server.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5432
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.database.user`

The database user for Greenlight.

**Type:** `string`

**Default:**

```nix
"greenlight"
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.group`

Group under which Greenlight runs.

**Type:** `string`

**Default:**

```nix
"greenlight"
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.redis.createLocally`

Whether to configure a local Redis server for Greenlight. The connection is performed via Unix sockets by default, but that can be changed by configuring [`services.greenlight.redis.host`](#servicesgreenlightredishost) and [`services.greenlight.redis.port`](#servicesgreenlightredisport).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.redis.host`

The redis host Greenlight will connect to.

**Type:** `string`

**Default:**

```nix
config.services.redis.servers.greenlight.unixSocket
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.redis.port`

The port of the redis server Greenlight will connect to. Set to zero to disable TCP and use Unix sockets instead.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.secretKeyBaseFile`

Path to file containing the secret key base. The content of the file will be sourced into `SECRET_KEY_BASE` environment variable. The secret has a minimum length requirement of 64 bytes.

One way to generate such a secret is to use `openssl rand -hex 64`.

This file is loaded using systemd credentials, and therefore does not need to be owned by the greenlight user.

If this option is null, it will be created at /var/lib/greenlight/secrets/secret-key-base with a new secret key base.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.settings`

Extra configuration options to append or override. For available and default option values see [upstream configuration file](https://github.com/bigbluebutton/greenlight/blob/master/sample.env).

**Type:** `open submodule of attribute set of (null or string or boolean or signed integer or 16 bit unsigned integer; between 0 and 65535 (both inclusive) or absolute path)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.settings.BINDING`

Address for the puma daemon to bind to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.settings.PORT`

Port for the puma daemon to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6346
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.settings.URL_HOST`

Hostname to use

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)

## `services.greenlight.user`

User under which Greenlight runs. If it is set to "greenlight", that user will be created, otherwise it should be set to the name of a user created elsewhere.

**Type:** `string`

**Default:**

```nix
"greenlight"
```

**Declared in:** [nixos/modules/services/web-apps/greenlight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/greenlight.nix)
