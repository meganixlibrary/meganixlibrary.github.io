---
title: "services.lasuite-drive"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lasuite-drive"
license: "MIT"
options: 21
---

# services.lasuite-drive

## `services.lasuite-drive.enable`

Whether to enable SuiteNumérique Drive.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.enableNginx`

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

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.package`

The lasuite-drive package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lasuite-drive
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.bind`

The path, host/port or file descriptior to bind the gunicorn socket to.

See <https://docs.gunicorn.org/en/stable/settings.html#bind> for possible options.

**Type:** `string`

**Default:**

```nix
"unix:/run/lasuite-drive/gunicorn.sock"
```

**Example:**

```nix
"127.0.0.1:8000"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.celery.extraArgs`

Extra arguments to pass to the celery process.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.domain`

Domain name of the drive instance.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.environmentFiles`

Path to environment files.

This can be useful to pass secrets to drive via tools like `agenix` or `sops`.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.gunicorn.extraArgs`

Extra arguments to pass to the gunicorn process.

**Type:** `list of string`

**Default:**

```nix
[
  "--name=drive"
  "--workers=3"
]
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.postgresql.createLocally`

Configure local PostgreSQL database server for drive.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.redis.createLocally`

Configure local Redis cache server for drive.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.s3Url`

URL of the S3 bucket.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.secretKeyPath`

Path to the Django secret key.

The key can be generated using:

```
python3 -c 'import secrets; print(secrets.token_hex())'
```

> **Note:** If not specified, a secret key is automatically generated and stored in the state directory.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.settings`

Configuration options of drive.

See <https://github.com/suitenumerique/drive/blob/v0.19.0/docs/env.md>

`REDIS_URL` and `CELERY_BROKER_URL` are set if `services.lasuite-drive.redis.createLocally` is true. `DB_HOST` is set if `services.lasuite-drive.postgresql.createLocally` is true.

**Type:** `open submodule of attribute set of (null or string or boolean or absolute path or signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    AWS_S3_ENDPOINT_URL = "https://s3.us-west.amazonaws.com";
  }
''
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.settings.CELERY_BROKER_URL`

URL of the redis backend for celery

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.settings.DATA_DIR`

Path to the data directory

**Type:** `absolute path` (read only)

**Default:**

```nix
"/var/lib/lasuite-drive"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.settings.DB_HOST`

Host of the database

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.settings.DB_NAME`

Name of the database

**Type:** `string`

**Default:**

```nix
"lasuite-drive"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.settings.DB_USER`

User of the database

**Type:** `string`

**Default:**

```nix
"lasuite-drive"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.settings.DJANGO_ALLOWED_HOSTS`

Comma-separated list of hosts that are able to connect to the server

**Type:** `list of string`

**Default:**

```nix
if cfg.enableNginx then [ "localhost" "127.0.0.1" cfg.domain ] else [ ]
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.settings.DJANGO_SECRET_KEY_FILE`

The path to the file containing Django's secret key

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/lasuite-drive/django_secret_key"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)

## `services.lasuite-drive.settings.REDIS_URL`

URL of the redis backend

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-drive.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-drive.nix)
