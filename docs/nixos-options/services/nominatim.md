---
title: "services.nominatim"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nominatim"
license: "MIT"
options: 14
---

# services.nominatim

## `services.nominatim.enable`

Whether to enable nominatim.

Also enables nginx virtual host management. Further nginx configuration can be done by adapting `services.nginx.virtualHosts.<name>`. See [`services.nginx.virtualHosts`](nginx/virtualHosts.md#servicesnginxvirtualhosts-1).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/search/nominatim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/nominatim.nix)

## `services.nominatim.package`

The nominatim-api package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nominatim-api
```

**Declared in:** [nixos/modules/services/search/nominatim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/nominatim.nix)

## `services.nominatim.database.apiUser`

Postgresql database user with read-only permissions used for Nominatim web API service.

**Type:** `string`

**Default:**

```nix
"nominatim-api"
```

**Declared in:** [nixos/modules/services/search/nominatim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/nominatim.nix)

## `services.nominatim.database.dbname`

Name of the postgresql database.

**Type:** `string`

**Default:**

```nix
"nominatim"
```

**Declared in:** [nixos/modules/services/search/nominatim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/nominatim.nix)

## `services.nominatim.database.extraConnectionParams`

Extra Nominatim database connection parameters.

Format: \<param1>=\<value1>;\<param2>=\<value2>

See <https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-PARAMKEYWORDS>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/search/nominatim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/nominatim.nix)

## `services.nominatim.database.host`

Host of the postgresql server. If not set to `localhost`, Nominatim database and postgresql superuser with appropriate permissions must exist on target host.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/search/nominatim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/nominatim.nix)

## `services.nominatim.database.passwordFile`

Password file used for Nominatim database connection. Must be readable only for the Nominatim web API user.

The file must be a valid `.pgpass` file as described in: <https://www.postgresql.org/docs/current/libpq-pgpass.html>

In most cases, the following will be enough:

```
*:*:*:*:<password>
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/search/nominatim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/nominatim.nix)

## `services.nominatim.database.port`

Port of the postgresql database.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5432
```

**Declared in:** [nixos/modules/services/search/nominatim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/nominatim.nix)

## `services.nominatim.database.superUser`

Postgresql database superuser used to create Nominatim database and import data. If `database.host` is set to `localhost`, a unix user and group of the same name will be automatically created.

**Type:** `string`

**Default:**

```nix
"nominatim"
```

**Declared in:** [nixos/modules/services/search/nominatim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/nominatim.nix)

## `services.nominatim.hostName`

Hostname to use for the nginx vhost.

**Type:** `string`

**Example:**

```nix
"nominatim.example.com"
```

**Declared in:** [nixos/modules/services/search/nominatim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/nominatim.nix)

## `services.nominatim.settings`

Nominatim configuration settings. For the list of available configuration options see <https://nominatim.org/release-docs/latest/customize/Settings>.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  NOMINATIM_REPLICATION_URL = "https://planet.openstreetmap.org/replication/minute";
  NOMINATIM_REPLICATION_MAX_DIFF = "100";
}
```

**Declared in:** [nixos/modules/services/search/nominatim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/nominatim.nix)

## `services.nominatim.ui.enable`

Whether to enable Nominatim UI.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/nominatim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/nominatim.nix)

## `services.nominatim.ui.package`

The nominatim-ui package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nominatim-ui
```

**Declared in:** [nixos/modules/services/search/nominatim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/nominatim.nix)

## `services.nominatim.ui.config`

Nominatim UI configuration placed to theme/config.theme.js file.

For the list of available configuration options see <https://github.com/osm-search/nominatim-ui/blob/master/dist/config.defaults.js>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
''
  Nominatim_Config.Page_Title='My Nominatim instance';
  Nominatim_Config.Nominatim_API_Endpoint='https://localhost/';
''
```

**Declared in:** [nixos/modules/services/search/nominatim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/nominatim.nix)
