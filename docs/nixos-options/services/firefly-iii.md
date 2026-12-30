---
title: "services.firefly-iii"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.firefly-iii"
license: "MIT"
options: 15
---

# services.firefly-iii

## `services.firefly-iii.enable`

Whether to enable Firefly III: A free and open source personal finance manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)

## `services.firefly-iii.enableNginx`

Whether to enable nginx or not. If enabled, an nginx virtual host will be created for access to firefly-iii. If not enabled, then you may use `${config.services.firefly-iii.package}` as your document root in whichever webserver you wish to setup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)

## `services.firefly-iii.package`

The firefly-iii package to use.

**Type:** `package`

**Default:**

```nix
pkgs.firefly-iii
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)

## `services.firefly-iii.dataDir`

The place where firefly-iii stores its state.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/firefly-iii"
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)

## `services.firefly-iii.group`

Group under which firefly-iii runs. While this also changes which group has access to the phpfpm socket, changing `services.firefly-iii.poolConfig."listen.group"` is preferred.

**Type:** `string`

**Default:**

```nix
"firefly-iii"
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)

## `services.firefly-iii.poolConfig`

Options for the Firefly III PHP pool. See the documentation on \<literal>php-fpm.conf\</literal> for details on configuration directives.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
''
  {
    "listen.mode" = "0660";
    "listen.owner" = if config.services.firefly-iii.enableNginx then config.services.nginx.user else config.services.firefly-iii.user;
    "listen.group" = if config.services.firefly-iii.enableNginx then config.services.nginx.group else config.services.firefly-iii.group;
    "pm" = "dynamic";
    "pm.max_children" = 32;
    "pm.start_servers" = 2;
    "pm.min_spare_servers" = 2;
    "pm.max_spare_servers" = 4;
    "pm.max_requests" = 500;
  }
''
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)

## `services.firefly-iii.settings`

Options for firefly-iii configuration. Refer to <https://github.com/firefly-iii/firefly-iii/blob/main/.env.example> for details on supported values. All \<option>\_FILE values supported by upstream are supported here.

APP_URL will be the same as `services.firefly-iii.virtualHost` if the former is unset in `services.firefly-iii.settings`.

**Type:** `open submodule of attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  APP_ENV = "production";
  APP_KEY_FILE = "/var/secrets/firefly-iii-app-key.txt";
  SITE_OWNER = "mail@example.com";
  DB_CONNECTION = "mysql";
  DB_HOST = "db";
  DB_PORT = 3306;
  DB_DATABASE = "firefly";
  DB_USERNAME = "firefly";
  DB_PASSWORD_FILE = "/var/secrets/firefly-iii-mysql-password.txt";
}
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)

## `services.firefly-iii.settings.APP_ENV`

The app environment. It is recommended to keep this at "local". Possible values are "local", "production" and "testing"

**Type:** `one of "local", "production", "testing"`

**Default:**

```nix
"local"
```

**Example:**

```nix
"production"
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)

## `services.firefly-iii.settings.APP_KEY_FILE`

The path to your appkey. The file should contain a 32 character random app key. This may be set using `echo "base64:$(head -c 32 /dev/urandom | base64)" > /path/to/key-file`.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)

## `services.firefly-iii.settings.APP_URL`

The APP_URL used by firefly-iii internally. Please make sure this URL matches the external URL of your Firefly III installation. It is used to validate specific requests and to generate URLs in emails.

**Type:** `string`

**Default:**

```nix
''
  http(s)://''${config.services.firefly-iii.virtualHost}
''
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)

## `services.firefly-iii.settings.DB_CONNECTION`

The type of database you wish to use. Can be one of "sqlite", "mysql" or "pgsql".

**Type:** `one of "sqlite", "pgsql", "mysql"`

**Default:**

```nix
"sqlite"
```

**Example:**

```nix
"pgsql"
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)

## `services.firefly-iii.settings.DB_HOST`

The machine which hosts your database. This is left at the default value for "mysql" because we use the "DB_SOCKET" option to connect to a unix socket instead. "pgsql" requires that the unix socket location be specified here instead of at "DB_SOCKET". This option does not affect "sqlite".

**Type:** `string`

**Default:**

```nix
''
  "localhost" if DB_CONNECTION is "sqlite" or "mysql", "/run/postgresql" if "pgsql".
''
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)

## `services.firefly-iii.settings.DB_PORT`

The port your database is listening at. sqlite does not require this value to be filled.

**Type:** `null or signed integer`

**Default:**

```nix
''
  `null` if DB_CONNECTION is "sqlite", `3306` if "mysql", `5432` if "pgsql"
''
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)

## `services.firefly-iii.user`

User account under which firefly-iii runs.

**Type:** `string`

**Default:**

```nix
"firefly-iii"
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)

## `services.firefly-iii.virtualHost`

The hostname at which you wish firefly-iii to be served. If you have enabled nginx using `services.firefly-iii.enableNginx` then this will be used.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/firefly-iii.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/firefly-iii.nix)
