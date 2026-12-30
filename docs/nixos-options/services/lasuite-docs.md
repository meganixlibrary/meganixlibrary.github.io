---
title: "services.lasuite-docs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lasuite-docs"
license: "MIT"
options: 41
---

# services.lasuite-docs

## `services.lasuite-docs.enable`

Whether to enable SuiteNumérique Docs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.enableNginx`

Whether to enable enable and configure Nginx for reverse proxying.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.backendPackage`

The lasuite-docs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lasuite-docs
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.bind`

The path, host/port or file descriptior to bind the gunicorn socket to.

See <https://docs.gunicorn.org/en/stable/settings.html#bind> for possible options.

**Type:** `string`

**Default:**

```nix
"unix:/run/lasuite-docs/gunicorn.sock"
```

**Example:**

```nix
"127.0.0.1:8000"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.celery.extraArgs`

Extra arguments to pass to the celery process.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.collaborationServer.enable`

Whether to enable legacy collaboration server.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.collaborationServer.package`

The lasuite-docs-collaboration-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lasuite-docs-collaboration-server
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.collaborationServer.port`

Port used by the collaboration server to listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4444
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.collaborationServer.settings`

Configuration options of collaboration server.

See <https://github.com/suitenumerique/docs/blob/v6.2.0/docs/env.md>

**Type:** `open submodule of attribute set of (string or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    COLLABORATION_LOGGING = true;
  }
''
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.collaborationServer.settings.COLLABORATION_BACKEND_BASE_URL`

URL to the backend server base

**Type:** `string`

**Default:**

```nix
https://${cfg.domain}
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.collaborationServer.settings.COLLABORATION_SERVER_ORIGIN`

Origins allowed to connect to the collaboration server

**Type:** `string`

**Default:**

```nix
https://${cfg.domain}
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.collaborationServer.settings.PORT`

Port used by collaboration server to listen to

**Type:** `string` (read only)

**Default:**

```nix
"4444"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.domain`

Domain name of the docs instance.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.environmentFile`

Path to environment file.

This can be useful to pass secrets to docs via tools like `agenix` or `sops`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.frontendPackage`

The lasuite-docs-frontend package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lasuite-docs-frontend
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.gunicorn.extraArgs`

Extra arguments to pass to the gunicorn process.

**Type:** `list of string`

**Default:**

```nix
[
  "--name=impress"
  "--workers=3"
]
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.postgresql.createLocally`

Configure local PostgreSQL database server for docs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.redis.createLocally`

Configure local Redis cache server for docs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.redis.port`

Port for the Redis instance of LaSuite docs.

Please note that yhub uses `@redis/client@v5` which doesn't suport UDS.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
26379
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.s3Url`

URL of the S3 bucket.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.secretKeyPath`

Path to the Django secret key.

The key can be generated using:

```
python3 -c 'import secrets; print(secrets.token_hex())'
```

If not set, the secret key will be automatically generated.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.settings`

Configuration options of docs.

See <https://github.com/suitenumerique/docs/blob/v6.2.0/docs/env.md>

`REDIS_URL` and `CELERY_BROKER_URL` are set if `services.lasuite-docs.redis.createLocally` is true. `DB_HOST` is set if `services.lasuite-docs.postgresql.createLocally` is true.

**Type:** `open submodule of attribute set of (null or string or boolean or absolute path or signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    DJANGO_ALLOWED_HOSTS = "*";
  }
''
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.settings.CELERY_BROKER_URL`

URL of the redis backend for celery

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.settings.DATA_DIR`

Path to the data directory

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/lasuite-docs"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.settings.DB_HOST`

Host of the database

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.settings.DB_NAME`

Name of the database

**Type:** `string`

**Default:**

```nix
"lasuite-docs"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.settings.DB_USER`

User of the database

**Type:** `string`

**Default:**

```nix
"lasuite-docs"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.settings.DJANGO_ALLOWED_HOSTS`

Comma-separated list of hosts that are able to connect to the server

**Type:** `string`

**Default:**

```nix
if cfg.enableNginx then "localhost,127.0.0.1,${cfg.domain}" else ""
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.settings.DJANGO_SECRET_KEY_FILE`

The path to the file containing Django's secret key

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/lasuite-docs/django_secret_key"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.settings.JWT_PRIVATE_KEY_FILE`

Path to the RSA private key (PEM) the backend signs its calls to the collaboration server with. Generated by `lasuite-docs-setup-keys.service`.

**Type:** `absolute path not in the Nix store`

**Default:**

```nix
"/var/lib/lasuite-docs/private.pem"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.settings.REDIS_URL`

URL of the redis backend

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.settings.YHUB_API_BASE_URL`

Internal base URL for the Y collaboration server.

**Type:** `string`

**Default:**

```nix
http://localhost:${cfg.yhub.settings.PORT}
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.yhub.package`

The lasuite-docs-yhub-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lasuite-docs-yhub-server
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.yhub.settings`

Settings passed as environment variables to the Y collaboration server. By default, the migration mode from the old collaboration-server is enabled. To turn it off, set `SOFT_MIGRATION = false;` and disable the migration service by also setting [`services.lasuite-docs.collaborationServer.enable`](#serviceslasuite-docscollaborationserverenable) to `true`.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.yhub.settings.COLLABORATION_BACKEND_BASE_URL`

URL to the backend server base

**Type:** `string`

**Default:**

```nix
https://${cfg.domain}
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.yhub.settings.COLLABORATION_SERVER_ORIGIN`

Origins allowed to connect to the collaboration server

**Type:** `string`

**Default:**

```nix
https://${cfg.domain}
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.yhub.settings.PORT`

Port of Yhub server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3002
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.yhub.settings.POSTGRES`

Connection URL to PostgreSQL. See the [upstream docs on the format](https://github.com/suitenumerique/docs/tree/v6.0.0/src/yhub-server#database-schema-yarn-init-db) for more information. It's possible to override parameters of this URL via [the supported environment variables](https://github.com/porsager/postgres/tree/v3.4.9#environmental-variables) of the client library. This is e.g. necessary since the URL format doesn't support declaring a UNIX socket.

Set to an empty string if `services.lasuite-docs.postgresql.createLocally == true`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.yhub.settings.REDIS`

URL of the redis backend

**Type:** `null or string`

**Default:**

```nix
if config.services.lasuite-docs.redis.createLocally then
  "redis://${config.services.redis.servers.lasuite-docs.bind}:${toString config.services.redis.servers.lasuite-docs.port}/2"
else null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.yhub.settings.SOFT_MIGRATION`

Whether we're in soft-migration mode where the old server is still used to import documents. See [Upgrade guide to v6 for more details](https://github.com/suitenumerique/docs/blob/v6.0.0/UPGRADE.md).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)

## `services.lasuite-docs.yhub.settings.YHUB_JWT_PRIVATE_KEY_FILE`

Path to the RSA private key (PEM) yhub signs its calls to the backend with. Generated by `lasuite-docs-yhub-server-setup-keys.service`.

**Type:** `absolute path not in the Nix store`

**Default:**

```nix
"/var/lib/lasuite-docs-yhub-server/private.pem"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-docs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-docs.nix)
