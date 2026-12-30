---
title: "services.umami"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.umami"
license: "MIT"
options: 15
---

# services.umami

## `services.umami.enable`

Whether to enable umami.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)

## `services.umami.package`

The umami package to use.

**Type:** `package`

**Default:**

```nix
pkgs.umami
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)

## `services.umami.createPostgresqlDatabase`

Whether to automatically create the database for Umami using PostgreSQL. Both the database name and username will be `umami`, and the connection is made through unix sockets using peer authentication.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)

## `services.umami.settings`

Additional configuration (environment variables) for Umami, see <https://umami.is/docs/environment-variables> for supported values.

**Type:** `open submodule of attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  APP_SECRET_FILE = "/run/secrets/umamiAppSecret";
  DISABLE_TELEMETRY = true;
}
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)

## `services.umami.settings.APP_SECRET_FILE`

A file containing a secure random string. This is used for signing user sessions. The contents of the file are read through systemd credentials, therefore the user running umami does not need permissions to read the file. If you wish to set this to a string instead (not recommended since it will be placed world-readable in the Nix store), you can use the APP_SECRET option.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/umamiAppSecret"
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)

## `services.umami.settings.BASE_PATH`

Allows you to host Umami under a subdirectory. You may need to update your reverse proxy settings to correctly handle the BASE_PATH prefix.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"/analytics"
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)

## `services.umami.settings.COLLECT_API_ENDPOINT`

Allows you to send metrics to a location different than the default `/api/send`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/api/alternate-send"
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)

## `services.umami.settings.DATABASE_URL`

Connection string for the database. Must start with `postgresql://` or `postgres://`.

**Type:** `null or string`

**Default:**

```nix
if config.services.umami.createPostgresqlDatabase then "postgresql://umami@localhost/umami?host=/run/postgresql" else null
```

**Example:**

```nix
"postgresql://root:root@localhost/umami"
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)

## `services.umami.settings.DATABASE_URL_FILE`

A file containing a connection string for the database. The connection string must start with `postgresql://` or `postgres://`. The contents of the file are read through systemd credentials, therefore the user running umami does not need permissions to read the file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/umamiDatabaseUrl"
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)

## `services.umami.settings.DISABLE_TELEMETRY`

Umami collects completely anonymous telemetry data in order help improve the application. You can choose to disable this if you don't want to participate.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)

## `services.umami.settings.DISABLE_UPDATES`

Disables the check for new versions of Umami.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)

## `services.umami.settings.HOSTNAME`

The address to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)

## `services.umami.settings.PORT`

The port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Example:**

```nix
3010
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)

## `services.umami.settings.TRACKER_SCRIPT_NAME`

Allows you to assign a custom name to the tracker script different from the default `script.js`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "tracker.js"
]
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)

## `services.umami.settings.TWO_FACTOR_ENCRYPTION_KEY_FILE`

A file containing a secure random string (best not the same as the app secret). This is used for encrypting two-factor authentication keys. The contents of the file are read through systemd credentials, therefore the user running umami does not need permissions to read the file. If you wish to set this to a string instead (not recommended since it will be placed world-readable in the Nix store), you can use the TWO_FACTOR_ENCRYPTION_KEY option.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/umami2faSecret"
```

**Declared in:** [nixos/modules/services/web-apps/umami.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/umami.nix)
