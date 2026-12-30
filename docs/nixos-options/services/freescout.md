---
title: "services.freescout"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.freescout"
license: "MIT"
options: 8
---

# services.freescout

## `services.freescout.enable`

Whether to enable FreeScout helpdesk application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/freescout.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freescout.nix)

## `services.freescout.package`

The freescout package to use.

**Type:** `package`

**Default:**

```nix
pkgs.freescout
```

**Declared in:** [nixos/modules/services/web-apps/freescout.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freescout.nix)

## `services.freescout.databaseSetup.enable`

Whether to enable automatic database setup and configuration

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/freescout.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freescout.nix)

## `services.freescout.databaseSetup.kind`

Type of database to automatically set up

**Type:** `one of "mysql", "pgsql"`

**Default:**

```nix
"pgsql"
```

**Example:**

```nix
"mysql"
```

**Declared in:** [nixos/modules/services/web-apps/freescout.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freescout.nix)

## `services.freescout.domain`

Domain the freescout installation will run under

**Type:** `string`

**Example:**

```nix
"support.mydomain.net"
```

**Declared in:** [nixos/modules/services/web-apps/freescout.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freescout.nix)

## `services.freescout.phpPackage`

The php package to use

**Type:** `package`

**Default:**

```nix
pkgs.php
```

**Declared in:** [nixos/modules/services/web-apps/freescout.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freescout.nix)

## `services.freescout.poolConfig`

Options for the freescout PHP pool. See the documentation on `php-fpm.conf` for details on configuration directives.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{
  pm = "ondemand";
  "pm.max_children" = 32;
  "pm.max_requests" = 500;
  "pm.process_idle_timeout" = "120s";
}
```

**Declared in:** [nixos/modules/services/web-apps/freescout.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freescout.nix)

## `services.freescout.settings`

Settings to be set in the `.env` file. See <https://github.com/freescout-help-desk/freescout/blob/master/.env.example> for reference on available environment variables.

Will be merged with the shown defaults.

**Type:** `attribute set of anything`

**Default:**

```nix
{
  APP_ENV = "production";
  APP_FORCE_HTTPS = true;
  APP_URL = "https://${config.services.freescout.domain}";
  APP_TIMEZONE = config.time.timeZone;
  APP_DISABLE_UPDATING = true;
}
```

**Example:**

```nix
{
  # NOTE: MUST be 256 bits (32 bytes) in length, the form of base64:<base64 encoded key> is recommended.
  # You can generate a valid one using `echo "base64:$(openssl rand -base64 32)"`
  APP_KEY_FILE = "/run/secret/freescout/app_key";
  DB_CONNECTION = "mysql";
  DB_HOST = "localhost";
  DB_PORT = 3306;
  DB_DATABASE = "freescout";
  DB_USERNAME = "freescout";
  DB_PASSWORD._secret = "/run/secret/freescout/db_pass";
}
```

**Declared in:** [nixos/modules/services/web-apps/freescout.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/freescout.nix)
