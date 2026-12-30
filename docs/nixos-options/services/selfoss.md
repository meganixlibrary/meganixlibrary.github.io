---
title: "services.selfoss"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.selfoss"
license: "MIT"
options: 12
---

# services.selfoss

## `services.selfoss.enable`

Whether to enable selfoss.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/selfoss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/selfoss.nix)

## `services.selfoss.nginx.enable`

Whether to configure a Nginx virtual host to serve selfoss.

Further nginx configuration can be done by adapting `services.nginx.virtualHosts.${config.services.selfoss.nginx.virtualHost}`. See [`services.nginx.virtualHosts`](nginx/virtualHosts.md#servicesnginxvirtualhosts-1) for further information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/selfoss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/selfoss.nix)

## `services.selfoss.nginx.virtualHost`

Name of the nginx virtualhost to use and set up. Only relevant when [`services.selfoss.nginx.enable`](#servicesselfossnginxenable) is `true`.

**Type:** `string`

**Default:**

```nix
"selfoss"
```

**Declared in:** [nixos/modules/services/web-apps/selfoss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/selfoss.nix)

## `services.selfoss.pool`

Name of existing phpfpm pool that is used to run web-application. If not specified a pool will be created automatically with default values.

**Type:** `string`

**Default:**

```nix
"selfoss_pool"
```

**Declared in:** [nixos/modules/services/web-apps/selfoss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/selfoss.nix)

## `services.selfoss.settings`

Configuration for selfoss, see <https://selfoss.aditu.de/docs/administration/options/> for supported values.

**Type:** `open submodule of attribute set of (INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/selfoss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/selfoss.nix)

## `services.selfoss.settings.db_database`

Name of the existing database (has no effect if type is "sqlite").

**Type:** `string`

**Default:**

```nix
"tt_rss"
```

**Declared in:** [nixos/modules/services/web-apps/selfoss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/selfoss.nix)

## `services.selfoss.settings.db_host`

Host of the database (has no effect if type is "sqlite").

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/selfoss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/selfoss.nix)

## `services.selfoss.settings.db_password`

The database user's password (has no effect if type is "sqlite").

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/selfoss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/selfoss.nix)

## `services.selfoss.settings.db_port`

The database's port. If not set, the default ports will be provided (5432 and 3306 for pgsql and mysql respectively) (has no effect if type is "sqlite").

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/selfoss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/selfoss.nix)

## `services.selfoss.settings.db_type`

Database to store feeds. Supported are sqlite, pgsql and mysql.

**Type:** `one of "pgsql", "mysql", "sqlite"`

**Default:**

```nix
"sqlite"
```

**Declared in:** [nixos/modules/services/web-apps/selfoss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/selfoss.nix)

## `services.selfoss.settings.db_user`

The database user. The user must exist and has access to the specified database (has no effect if type is "sqlite").

**Type:** `string`

**Default:**

```nix
"tt_rss"
```

**Declared in:** [nixos/modules/services/web-apps/selfoss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/selfoss.nix)

## `services.selfoss.user`

User account under which both the service and the web-application run.

**Type:** `string`

**Default:**

```nix
config.services.nginx.user
```

**Declared in:** [nixos/modules/services/web-apps/selfoss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/selfoss.nix)
