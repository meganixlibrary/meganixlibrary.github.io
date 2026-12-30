---
title: "services.lasuite-meet"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lasuite-meet"
license: "MIT"
options: 26
---

# services.lasuite-meet

## `services.lasuite-meet.enable`

Whether to enable SuiteNumérique Meet.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.enableNginx`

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

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.package`

The lasuite-meet package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lasuite-meet
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.addons`

Addons to use and configure

**Type:** `list of value "outlook" (singular enum)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
''
  [
    "outlook"
  ]
''
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.bind`

The path, host/port or file descriptior to bind the gunicorn socket to.

See <https://docs.gunicorn.org/en/stable/settings.html#bind> for possible options.

**Type:** `string`

**Default:**

```nix
"unix:/run/lasuite-meet/gunicorn.sock"
```

**Example:**

```nix
"127.0.0.1:8000"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.celery.extraArgs`

Extra arguments to pass to the celery process.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.domain`

Domain name of the meet instance.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.environmentFile`

Path to environment file.

This can be useful to pass secrets to meet via tools like `agenix` or `sops`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.gunicorn.extraArgs`

Extra arguments to pass to the gunicorn process.

**Type:** `list of string`

**Default:**

```nix
[
  "--name=meet"
  "--workers=3"
]
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.livekit.enable`

Whether to enable Configure local livekit server.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.livekit.keyFile`

LiveKit key file holding one or multiple application secrets. Use `livekit-server generate-keys` to generate a random key name and secret.

The file should have the YAML format `<keyname>: <secret>`. Example: `lasuite-meet: f6lQGaHtM5HfgZjIcec3cOCRfiDqIine4CpZZnqdT5cE`

Individual key/secret pairs need to be passed to clients to connect to this instance.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.livekit.openFirewall`

Whether to enable Open firewall ports for livekit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.livekit.settings`

Settings to pass to the livekit server.

See `services.livekit.settings` for more details.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.postgresql.createLocally`

Whether to enable Configure local PostgreSQL database server for meet.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.redis.createLocally`

Whether to enable Configure local Redis cache server for meet.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.secretKeyPath`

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

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.settings`

Configuration options of meet. See https://github.com/suitenumerique/meet/blob/v1.36.3/docs/env.md `REDIS_URL` and `CELERY_BROKER_URL` are set if `services.lasuite-meet.redis.createLocally` is true. `DB_NAME` `DB_USER` and `DB_HOST` are set if `services.lasuite-meet.postgresql.createLocally` is true.

**Type:** `open submodule of lazy attribute set of (null or string or boolean or absolute path or signed integer)`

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

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.settings.CELERY_BROKER_URL`

URL of the redis backend for celery

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.settings.DB_HOST`

Host of the database

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.settings.DB_NAME`

Name of the database

**Type:** `string`

**Default:**

```nix
"lasuite-meet"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.settings.DB_USER`

User of the database

**Type:** `string`

**Default:**

```nix
"lasuite-meet"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.settings.DJANGO_ALLOWED_HOSTS`

Comma-separated list of hosts that are able to connect to the server

**Type:** `string`

**Default:**

```nix
if cfg.enableNginx then "localhost,127.0.0.1,${cfg.domain}" else ""
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.settings.DJANGO_DATA_DIR`

Path to the data directory

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/lasuite-meet"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.settings.DJANGO_SECRET_KEY_FILE`

The path to the file containing Django's secret key

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/lasuite-meet/django_secret_key"
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.settings.LIVEKIT_API_URL`

URL to the livekit server

**Type:** `null or string`

**Default:**

```nix
if cfg.enableNginx && cfg.livekit.enable then
  "http://$${cfg.domain}/livekit"
else
  null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)

## `services.lasuite-meet.settings.REDIS_URL`

URL of the redis backend

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lasuite-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lasuite-meet.nix)
