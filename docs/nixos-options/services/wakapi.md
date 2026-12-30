---
title: "services.wakapi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.wakapi"
license: "MIT"
options: 9
---

# services.wakapi

## `services.wakapi.enable`

Whether to enable Wakapi.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/wakapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wakapi.nix)

## `services.wakapi.package`

The wakapi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wakapi
```

**Declared in:** [nixos/modules/services/web-apps/wakapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wakapi.nix)

## `services.wakapi.database.createLocally`

Whether to enable automatic database configuration.

> **Note:** Only PostgreSQL is supported for the time being.

.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/wakapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wakapi.nix)

## `services.wakapi.database.dialect`

The database type to use for Wakapi.

**Type:** `null or one of "postgres", "sqlite3", "mysql", "cockroach", "mssql"`

**Default:**

```nix
''
  Database dialect from settings if {option}`services.wakatime.settings.db.dialect`
  is set, or `null` otherwise.
''
```

**Declared in:** [nixos/modules/services/web-apps/wakapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wakapi.nix)

## `services.wakapi.database.name`

The name of the database to use for Wakapi.

**Type:** `string`

**Default:**

```nix
''
  Database name from settings if {option}`services.wakatime.settings.db.name`
  is set, or "wakapi" otherwise.
''
```

**Declared in:** [nixos/modules/services/web-apps/wakapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wakapi.nix)

## `services.wakapi.database.user`

The name of the user to use for Wakapi.

**Type:** `string`

**Default:**

```nix
''
  User from settings if {option}`services.wakatime.settings.db.user`
  is set, or "wakapi" otherwise.
''
```

**Declared in:** [nixos/modules/services/web-apps/wakapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wakapi.nix)

## `services.wakapi.environmentFiles`

Use this to set `WAKAPI_PASSWORD_SALT` and `WAKAPI_MAIL_SMTP_PASS`.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/wakapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wakapi.nix)

## `services.wakapi.settings`

Settings for Wakapi.

See [config.default.yml](https://github.com/muety/wakapi/blob/master/config.default.yml) for a list of all possible options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/wakapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wakapi.nix)

## `services.wakapi.stateDir`

The state directory where data is stored. Will also be used as the working directory for the wakapi service.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/wakapi"
```

**Declared in:** [nixos/modules/services/web-apps/wakapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wakapi.nix)
