---
title: "services.maubot"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.maubot"
license: "MIT"
options: 32
---

# services.maubot

## `services.maubot.enable`

Whether to enable maubot.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.package`

The maubot package to use.

**Type:** `package`

**Default:**

```nix
pkgs.maubot
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.configMutable`

Whether maubot should write updated config into `extraConfigFile`. **This will make your Nix module settings have no effect besides the initial config, as extraConfigFile takes precedence over NixOS settings!**

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.dataDir`

The directory where maubot stores its stateful data.

**Type:** `string`

**Default:**

```nix
"/var/lib/maubot"
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.extraConfigFile`

A file for storing secrets. You can pass homeserver registration keys here. If it already exists, **it must contain `server.unshared_secret`** which is used for signing API keys. If `configMutable` is not set to true, **maubot user must have write access to this file**.

**Type:** `string`

**Default:**

```nix
"${config.services.maubot.dataDir}/config.yaml"
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.plugins`

List of additional maubot plugins to make available.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with config.services.maubot.package.plugins; [
  xyz.maubot.reactbot
  xyz.maubot.rss
];
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.pythonPackages`

List of additional Python packages to make available for maubot.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs.python3Packages; [
  aiohttp
];
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings`

YAML settings for maubot. See the [example configuration](https://github.com/maubot/maubot/blob/master/maubot/example-config.yaml) for more info.

Secrets should be passed in by using `extraConfigFile`.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.admins`

List of administrator users. Plaintext passwords will be bcrypted on startup. Set empty password to prevent normal login. Root is a special user that can't have a password and will always exist.

**Type:** `attribute set of string`

**Default:**

```nix
{
  root = "";
}
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.api_features`

API feature switches.

**Type:** `attribute set of boolean`

**Default:**

```nix
{
  client = true;
  client_auth = true;
  client_proxy = true;
  dev_open = true;
  instance = true;
  instance_database = true;
  log = true;
  login = true;
  plugin = true;
  plugin_upload = true;
}
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.crypto_database`

Separate database URL for the crypto database. By default, the regular database is also used for crypto.

**Type:** `string`

**Default:**

```nix
"default"
```

**Example:**

```nix
"postgresql://username:password@hostname/dbname"
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.database`

The full URI to the database. SQLite and Postgres are fully supported. Other DBMSes supported by SQLAlchemy may or may not work.

**Type:** `string`

**Default:**

```nix
"sqlite:maubot.db"
```

**Example:**

```nix
"postgresql://username:password@hostname/dbname"
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.database_opts`

Additional arguments for asyncpg.create_pool() or sqlite3.connect()

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.homeservers`

Known homeservers. This is required for the `mbc auth` command and also allows more convenient access from the management UI. If you want to specify registration secrets, pass this via extraConfigFile instead.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{
  "matrix.org" = {
    url = "https://matrix-client.matrix.org";
  };
}
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.homeservers.<name>.url`

Client-server API URL

**Type:** `string`

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.logging`

Python logging configuration. See [section 16.7.2 of the Python documentation](https://docs.python.org/3.6/library/logging.config.html#configuration-dictionary-schema) for more info.

**Type:** `attribute set`

**Default:**

```nix
{
  formatters = {
    colored = {
      "()" = "maubot.lib.color_log.ColorFormatter";
      format = "[%(asctime)s] [%(levelname)s@%(name)s] %(message)s";
    };
    normal = {
      format = "[%(asctime)s] [%(levelname)s@%(name)s] %(message)s";
    };
  };
  handlers = {
    console = {
      class = "logging.StreamHandler";
      formatter = "colored";
    };
    file = {
      backupCount = 10;
      class = "logging.handlers.RotatingFileHandler";
      filename = "./maubot.log";
      formatter = "normal";
      maxBytes = 10485760;
    };
  };
  loggers = {
    aiohttp = {
      level = "INFO";
    };
    mau = {
      level = "DEBUG";
    };
    maubot = {
      level = "DEBUG";
    };
  };
  root = {
    handlers = [
      "file"
      "console"
    ];
    level = "DEBUG";
  };
  version = 1;
}
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.plugin_databases`

Plugin database settings

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.plugin_databases.postgres`

The connection URL for plugin database. See [example config](https://github.com/maubot/maubot/blob/master/maubot/example-config.yaml) for exact format.

**Type:** `null or string`

**Default:**

```nix
if isPostgresql config.services.maubot.settings.database then "default" else null
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.plugin_databases.postgres_max_conns_per_plugin`

Maximum number of connections per plugin instance.

**Type:** `null or signed integer`

**Default:**

```nix
3
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.plugin_databases.postgres_opts`

Overrides for the default database_opts when using a non-default postgres connection URL.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.plugin_databases.sqlite`

The directory where SQLite plugin databases should be stored.

**Type:** `string`

**Default:**

```nix
"${config.services.maubot.dataDir}/plugins"
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.plugin_directories`

Plugin directory paths

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.plugin_directories.load`

The directories from which plugins should be loaded. Duplicate plugin IDs will be moved to the trash.

**Type:** `list of string`

**Default:**

```nix
[ "${config.services.maubot.dataDir}/plugins" ]
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.plugin_directories.trash`

The directory where old plugin versions and conflicting plugins should be moved. Set to null to delete files immediately.

**Type:** `null or string`

**Default:**

```nix
"${config.services.maubot.dataDir}/trash"
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.plugin_directories.upload`

The directory where uploaded new plugins should be stored.

**Type:** `string`

**Default:**

```nix
"${config.services.maubot.dataDir}/plugins"
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.server`

Listener config

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.server.hostname`

The IP to listen on

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.server.override_resource_path`

Override path from where to load UI resources.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.server.plugin_base_path`

The base path for plugin endpoints. The instance ID will be appended directly.

**Type:** `string`

**Default:**

```nix
"${config.services.maubot.settings.server.ui_base_path}/plugin/"
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.server.port`

The port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
29316
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.server.public_url`

Public base URL where the server is visible.

**Type:** `string`

**Default:**

```nix
"http://${config.services.maubot.settings.server.hostname}:${toString config.services.maubot.settings.server.port}"
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)

## `services.maubot.settings.server.ui_base_path`

The base path for the UI.

**Type:** `string`

**Default:**

```nix
"/_matrix/maubot"
```

**Declared in:** [nixos/modules/services/matrix/maubot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/maubot.nix)
