---
title: "services.speedtest-tracker"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.speedtest-tracker"
license: "MIT"
options: 15
---

# services.speedtest-tracker

## `services.speedtest-tracker.enable`

Whether to enable Speedtest Tracker: A self-hosted internet performance tracking application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)

## `services.speedtest-tracker.enableNginx`

Whether to enable nginx or not. If enabled, an nginx virtual host will be created for access to Speedtest Tracker. If not enabled, then you may use `${config.services.speedtest-tracker.package}` as your document root in whichever webserver you wish to setup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)

## `services.speedtest-tracker.package`

The speedtest-tracker package to use.

**Type:** `package`

**Default:**

```nix
pkgs.speedtest-tracker
```

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)

## `services.speedtest-tracker.dataDir`

The place where Speedtest Tracker stores its state.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/speedtest-tracker"
```

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)

## `services.speedtest-tracker.group`

Group under which Speedtest Tracker runs. It is best to set this to the group of whatever webserver is being used as the frontend.

**Type:** `string`

**Default:**

```nix
"If `services.speedtest-tracker.enableNginx` is true then `nginx` else speedtest-tracker"
```

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)

## `services.speedtest-tracker.poolConfig`

Options for the Speedtest Tracker PHP pool. See the documentation on `php-fpm.conf` for details on configuration directives.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
''
  {
    "pm" = "dynamic";
    "pm.max_children" = 32;
    "pm.start_servers" = 2;
    "pm.min_spare_servers" = 2;
    "pm.max_spare_servers" = 4;
    "pm.max_requests" = 500;
  }
''
```

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)

## `services.speedtest-tracker.settings`

Options for Speedtest Tracker configuration. Refer to <https://github.com/alexjustesen/speedtest-tracker> for details on supported values. All `_FILE` values are supported: append `_FILE` to the setting name to provide a path to a file containing the secret value.

**Type:** `open submodule of attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  APP_KEY_FILE = "/var/secrets/speedtest-tracker-app-key.txt";
  DB_CONNECTION = "mysql";
  DB_HOST = "db";
  DB_PORT = 3306;
  DB_DATABASE = "speedtest-tracker";
  DB_USERNAME = "speedtest-tracker";
  DB_PASSWORD_FILE = "/var/secrets/speedtest-tracker-mysql-password.txt";
}
```

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)

## `services.speedtest-tracker.settings.APP_KEY_FILE`

The path to your appkey. The file should contain a 32 character random app key. This may be set using `echo "base64:$(head -c 32 /dev/urandom | base64)" > /path/to/key-file`.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)

## `services.speedtest-tracker.settings.APP_URL`

The APP_URL used by Speedtest Tracker internally. Please make sure this URL matches the external URL of your installation. It is used to validate specific requests and to generate URLs in notifications.

**Type:** `string`

**Default:**

```nix
''
  http(s)://''${config.services.speedtest-tracker.virtualHost}
''
```

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)

## `services.speedtest-tracker.settings.DB_CONNECTION`

The type of database you wish to use. Can be one of "sqlite", "mysql", "mariadb" or "pgsql".

**Type:** `one of "sqlite", "mysql", "mariadb", "pgsql"`

**Default:**

```nix
"sqlite"
```

**Example:**

```nix
"pgsql"
```

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)

## `services.speedtest-tracker.settings.DB_DATABASE`

The name of the database, or path to the sqlite file.

**Type:** `string`

**Default:**

```nix
''
  "''${config.services.speedtest-tracker.dataDir}/storage/database/database.sqlite" if DB_CONNECTION is "sqlite", "speedtest-tracker" otherwise
''
```

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)

## `services.speedtest-tracker.settings.DB_HOST`

The IP or hostname which hosts your database.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)

## `services.speedtest-tracker.settings.DB_PORT`

The port your database is listening at. sqlite does not require this value to be filled.

**Type:** `null or signed integer`

**Default:**

```nix
''
  `null` if DB_CONNECTION is "sqlite", `3306` if "mysql" or "mariadb", `5432` if "pgsql"
''
```

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)

## `services.speedtest-tracker.user`

User account under which Speedtest Tracker runs.

**Type:** `string`

**Default:**

```nix
"speedtest-tracker"
```

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)

## `services.speedtest-tracker.virtualHost`

The hostname at which you wish Speedtest Tracker to be served. If you have enabled nginx using `services.speedtest-tracker.enableNginx` then this will be used.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/speedtest-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/speedtest-tracker.nix)
