---
title: "services.liberaforms"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.liberaforms"
license: "MIT"
options: 39
---

# services.liberaforms

## `services.liberaforms.enable`

Whether to enable LiberaForms.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/liberaforms](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms)

## `services.liberaforms.package`

The liberaforms package to use.

**Type:** `package`

**Default:**

```nix
pkgs.liberaforms
```

**Declared in:** [nixos/modules/services/networking/liberaforms](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms)

## `services.liberaforms.database.createLocally`

Whether to create the PostgreSQL database and user locally. Disable this when using an external PostgreSQL server.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/liberaforms](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms)

## `services.liberaforms.database.host`

Database host address or Unix socket directory.

**Type:** `string`

**Default:**

```nix
"/run/postgresql"
```

**Example:**

```nix
"db.example.com"
```

**Declared in:** [nixos/modules/services/networking/liberaforms](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms)

## `services.liberaforms.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"liberaforms"
```

**Declared in:** [nixos/modules/services/networking/liberaforms](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms)

## `services.liberaforms.database.passwordFile`

File containing the password for `database.user`. Not required when `database.createLocally` is enabled, because local connections use peer authentication over the Unix socket.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/liberaforms-db-password"
```

**Declared in:** [nixos/modules/services/networking/liberaforms](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms)

## `services.liberaforms.database.port`

Database port.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
5432
```

**Declared in:** [nixos/modules/services/networking/liberaforms](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms)

## `services.liberaforms.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"liberaforms"
```

**Declared in:** [nixos/modules/services/networking/liberaforms](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms)

## `services.liberaforms.openFirewall`

Open the ports in the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/liberaforms](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms)

## `services.liberaforms.port`

Liberaforms service port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8000
```

**Declared in:** [nixos/modules/services/networking/liberaforms](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms)

## `services.liberaforms.reverseProxy.enable`

Whether to enable a HTTP reverse proxy for LiberaForms.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/liberaforms/reverse-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/reverse-proxy.nix)

## `services.liberaforms.reverseProxy.host`

The fully qualified domain name to bind to. Sets `services.liberaforms.settings.BASE_URL`.

This is required when using `services.liberaforms.reverseProxy.enable = true`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"liberaforms.localdomain"
```

**Declared in:** [nixos/modules/services/networking/liberaforms/reverse-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/reverse-proxy.nix)

## `services.liberaforms.reverseProxy.ssl`

Whether to enable SSL for the reverse proxy.

This is required when using `services.liberaforms.reverseProxy.enable = true`.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/liberaforms/reverse-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/reverse-proxy.nix)

## `services.liberaforms.secrets.cryptoFile`

Encryption key for form data. Required if E2EE_MODE is not DISABLED. Generate with: liberaforms-flask cryptokey create

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/liberaforms-crypto-key"
```

**Declared in:** [nixos/modules/services/networking/liberaforms](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms)

## `services.liberaforms.secrets.keyFile`

File containing the secret key for session management and CSRF protection. Generate with: python3 -c 'import secrets; print(secrets.token_hex(32))'.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/liberaforms-secret-key"
```

**Declared in:** [nixos/modules/services/networking/liberaforms](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms)

## `services.liberaforms.settings`

Configuration for LiberaForms, which will be passed as environment variables. See <https://codeberg.org/LiberaForms/server/src/branch/main/dotenv.example>.

**Type:** `open submodule of attribute set of (Python value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/liberaforms](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms)

## `services.liberaforms.settings.BASE_URL`

Base URL for the LiberaForms instance.

**Type:** `string`

**Example:**

```nix
"https://mydomain.com"
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.DEFAULT_LANGUAGE`

Default language for the interface.

**Type:** `one of "ca-ES", "cs-CZ", "de-DE", "en-US", "es-ES", "eu-ES", "fr-FR", "gl-ES", "ru-RU", "ta-IN", "uk-UA", "zh-CN"`

**Default:**

```nix
"en-US"
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.DEFAULT_TIMEZONE`

Default timezone. See [assets/timezones.txt](https://codeberg.org/LiberaForms/server/src/branch/main/assets/timezones.txt) for valid options.

**Type:** `string`

**Default:**

```nix
"Europe/Madrid"
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.DEFAULT_USER_UPLOADS_LIMIT`

Default storage limit per user.

**Type:** `string`

**Default:**

```nix
"50 MB"
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.E2EE_MODE`

End-to-End Encryption mode for forms.

- **DISABLED**: E2EE not available
- **AVAILABLE**: Users may enable E2EE per form
- **ENABLED_BY_DEFAULT**: E2EE enabled by default, users may decline
- **REQUIRED**: E2EE required, unencrypted forms cannot be created

**Type:** `one of "DISABLED", "AVAILABLE", "ENABLED_BY_DEFAULT", "REQUIRED"`

**Default:**

```nix
"AVAILABLE"
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.ENABLE_CONFIRMATION_EMAIL`

Enable confirmation emails for form submissions.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.ENABLE_PROMETHEUS_METRICS`

Enable Prometheus /metrics endpoint for monitoring.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.ENABLE_REMOTE_STORAGE`

Enable remote storage (S3-compatible) for uploads.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.ENABLE_RSS_FEED`

Enable RSS feed for public forms.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.ENABLE_UPLOADS`

Enable file uploads on forms.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.FLASK_CONFIG`

Flask application configuration mode.

**Type:** `one of "production", "development"`

**Default:**

```nix
"production"
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.FLASK_DEBUG`

Enable Flask debug mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.LOG_DIR`

Directory where logs will be saved.

**Type:** `string`

**Default:**

```nix
"/var/log/liberaforms"
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.LOG_LEVEL`

Logging level.

CRITICAL:50 \<- ERROR:40 \<- WARNING:30 \<- INFO:20 \<- DEBUG:10.

**Type:** `one of "CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"`

**Default:**

```nix
"INFO"
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.LOG_SERVER_PORT`

Port for the log server.

**Type:** `signed integer`

**Default:**

```nix
9000
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.MAX_ATTACHMENT_SIZE`

Maximum attachment file size in bytes (1572864 = 1.5 MiB).

**Type:** `signed integer`

**Default:**

```nix
1572864
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.MAX_MEDIA_SIZE`

Maximum media file size in bytes (512000 = 500 KiB).

**Type:** `signed integer`

**Default:**

```nix
512000
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.ROOT_USER`

Email address of the root/admin user.

**Type:** `string`

**Example:**

```nix
"admin@example.com"
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.SECONDS_TO_POST`

Client-side spam prevention. Forms submitted before this many seconds must wait. Set to 0 to disable.

**Type:** `signed integer`

**Default:**

```nix
20
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.SESSION_TYPE`

Session storage backend. Using 'filesystem' is good for most installations, while 'sqlalchemy' is good for development and smaller installations. Using 'memcached' is good for larger installations, but requires a Memcached server.

**Type:** `one of "filesystem", "memcached", "sqlalchemy"`

**Default:**

```nix
"filesystem"
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.TMP_DIR`

Temporary directory for file operations.

**Type:** `string`

**Default:**

```nix
"/var/cache/liberaforms"
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.TOKEN_EXPIRATION`

Maximum valid age for password resets and invitations, in seconds. 86400 = 24h, 604800 = 7 days.

**Type:** `signed integer`

**Default:**

```nix
604800
```

**Example:**

```nix
86400
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)

## `services.liberaforms.settings.TOTAL_UPLOADS_LIMIT`

Total storage limit for all uploads combined.

**Type:** `string`

**Default:**

```nix
"1 GB"
```

**Declared in:** [nixos/modules/services/networking/liberaforms/settings.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/liberaforms/settings.nix)
