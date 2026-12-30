---
title: "services.firefox-syncserver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.firefox-syncserver"
license: "MIT"
options: 18
---

# services.firefox-syncserver

## `services.firefox-syncserver.enable`

Whether to enable the Firefox Sync storage service.

Out of the box this will not be very useful unless you also configure at least one service and one nodes by inserting them into the database manually, e.g. by running

```
  INSERT INTO services (id, service, pattern) VALUES (1, 'sync-1.5', '{node}/1.5/{uid}');
  INSERT INTO nodes (id, service, node, available, current_load,
      capacity, downed, backoff)
    VALUES (1, 1, 'https://mydomain.tld', 1, 0, 10, 0, 0);
```

[`services.firefox-syncserver.singleNode.enable`](#servicesfirefox-syncserversinglenodeenable) does this automatically when enabled .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.package`

Syncstorage server package to use. When `null`, the package is selected automatically based on [`services.firefox-syncserver.database.type`](#servicesfirefox-syncserverdatabasetype).

**Type:** `null or package`

**Default:**

```nix
if config.services.firefox-syncserver.database.type == "mysql" then
  pkgs.syncstorage-rs-mysql
else
  pkgs.syncstorage-rs-pgsql
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.database.createLocally`

Whether to create database and user on the local machine if they do not exist. This includes enabling the configured database service and setting up authentication for the configured user.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.database.host`

Database host name. `localhost` is treated specially and inserts systemd dependencies, other hostnames or IP addresses of the local machine do not.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.database.name`

Database to use for storage. Will be created automatically if it does not exist and `config.services.firefox-syncserver.database.createLocally` is set.

**Type:** `string matching the pattern [a-z_][a-z0-9_]*`

**Default:**

```nix
"firefox_syncserver"
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.database.type`

Which database backend to use for storage.

> **Note:** `"postgresql"` is recommended for new deployments. `"mysql"` is the backend used by legacy installations.

**Type:** `one of "mysql", "postgresql"`

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.database.user`

Username for database connections. When using PostgreSQL with `createLocally`, this defaults to the database name so that `ensureDBOwnership` works (it requires user and database names to match).

**Type:** `string`

**Default:**

```nix
if database.type == "postgresql" then "firefox_syncserver" else "firefox-syncserver"
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.logLevel`

Log level to run with. This can be a simple log level like `error` or `trace`, or a more complicated logging expression.

**Type:** `string`

**Default:**

```nix
"error"
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.secrets`

A file containing the various secrets. Should be in the format expected by systemd's `EnvironmentFile` directory. Two secrets are currently available: `SYNC_MASTER_SECRET` and `SYNC_TOKENSERVER__FXA_METRICS_HASH_SECRET`.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.settings`

Settings for the sync server. These take priority over values computed from NixOS options.

See the example config in <https://github.com/mozilla-services/syncstorage-rs/blob/master/config/local.example.toml> and the doc comments on the `Settings` structs in <https://github.com/mozilla-services/syncstorage-rs/blob/master/syncstorage-settings/src/lib.rs> and <https://github.com/mozilla-services/syncstorage-rs/blob/master/tokenserver-settings/src/lib.rs> for available options.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.settings.port`

Port to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.settings.tokenserver.enabled`

Whether to enable the token service as well.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.singleNode.enable`

Whether to enable auto-configuration for a simple single-node setup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.singleNode.enableNginx`

Whether to enable nginx virtualhost definitions.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.singleNode.enableTLS`

Whether to enable automatic TLS setup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.singleNode.capacity`

How many sync accounts are allowed on this server. Setting this value equal to or less than the number of currently active accounts will effectively deny service to accounts not yet registered here.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.singleNode.hostname`

Host name to use for this service.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)

## `services.firefox-syncserver.singleNode.url`

URL of the host. If you are not using the automatic webserver proxy setup you will have to change this setting or your sync server may not be functional.

**Type:** `string`

**Default:**

```nix
${if cfg.singleNode.enableTLS then "https" else "http"}://${config.services.firefox-syncserver.singleNode.hostname}
```

**Declared in:** [nixos/modules/services/networking/firefox-syncserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/firefox-syncserver.nix)
