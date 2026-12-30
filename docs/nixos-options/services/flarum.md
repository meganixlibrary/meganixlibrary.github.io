---
title: "services.flarum"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.flarum"
license: "MIT"
options: 28
---

# services.flarum

## `services.flarum.enable`

Whether to enable Flarum discussion platform.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.package`

Flarum package to use.

Upgrading from Flarum 1.x to 2.x migrates the database and can't be undone, so back up the database and make sure all extensions support Flarum 2 before switching.

**Type:** `package`

**Default:**

```nix
if versionOlder config.system.stateVersion "26.11" then pkgs.flarum_1 else pkgs.flarum_2
```

**Related packages:**

- [`pkgs.flarum_1`](https://search.nixos.org/packages?show=flarum_1&sort=relevance&query=flarum_1)
- [`pkgs.flarum_2`](https://search.nixos.org/packages?show=flarum_2&sort=relevance&query=flarum_2)

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.adminEmail`

Email for first web application administrator

**Type:** `string`

**Default:**

```nix
"admin@example.com"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.adminUser`

Username for first web application administrator

**Type:** `string`

**Default:**

```nix
"flarum"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.adoptConfig`

Whether to let this module manage a pre-existing config.php, such as a hand-maintained one (typically with `createDatabaseLocally` = false).

By default, a config.php this module didn't create is left alone: `baseUrl` and `database` are not applied to it, so real settings can't get silently overwritten by their defaults.

Before enabling this, make sure `baseUrl` and `database` already match the file's real values. Once enabled, config.php is regenerated from these options on every activation, and anything in the file not covered by them is lost.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.baseUrl`

Change `domain` instead.

**Type:** `string`

**Default:**

```nix
"http://localhost"
```

**Example:**

```nix
"https://forum.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.createDatabaseLocally`

Create the database and database user locally, and run installation.

WARNING: Due to <https://github.com/flarum/framework/issues/4018>, this option is set to false by default. The 'flarum install' command may delete existing database tables. Only set this to true if you are certain you are working with a fresh, empty database.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.database`

MySQL database parameters.

WARNING: A `password` set here is stored world-readable in the Nix store. Use `databasePasswordFile` instead.

**Type:** `open submodule of attribute set of (string or boolean or signed integer)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.database.charset`

Character encoding for the database.

**Type:** `string`

**Default:**

```nix
"utf8mb4"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.database.collation`

Character collation for database sorting and comparison.

**Type:** `string`

**Default:**

```nix
"utf8mb4_unicode_ci"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.database.database`

Database name.

**Type:** `string`

**Default:**

```nix
"flarum"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.database.driver`

Database driver; i.e. MySQL, MariaDB...

**Type:** `string`

**Default:**

```nix
"mysql"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.database.engine`

Storage engine for new tables; MySQL-only.

**Type:** `string`

**Default:**

```nix
"InnoDB"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.database.host`

Database server hostname.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.database.password`

Password for database server access.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.database.port`

Database connection port; defaults to 3306 with MySQL.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3306
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.database.prefix`

Table prefix; useful for sharing a database with other services.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.database.prefix_indexes`

Apply table prefix to database index names.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.database.strict`

Enable strict SQL mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.database.username`

Username for database server access.

**Type:** `string`

**Default:**

```nix
"flarum"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.databasePasswordFile`

File containing the database password. Must be readable by the flarum user. Takes precedence over `database.password`.

The password must not contain `"` or `\` characters, as it is substituted into a JSON installation config verbatim.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/flarum-db-password"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.domain`

Domain to serve on.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"forum.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.forumTitle`

Title of the forum.

**Type:** `string`

**Default:**

```nix
"A Flarum Forum on NixOS"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.group`

System group to run Flarum

**Type:** `string`

**Default:**

```nix
"flarum"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.initialAdminPassword`

Initial password for the adminUser.

WARNING: This is stored world-readable in the Nix store. Use `initialAdminPasswordFile` instead.

**Type:** `string`

**Default:**

```nix
"flarum"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.initialAdminPasswordFile`

File containing the initial password for adminUser. Must be readable by the flarum user. Takes precedence over `initialAdminPassword`.

The password must not contain `"` or `\` characters, as it is substituted into a JSON installation config verbatim.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/flarum-admin-password"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.stateDir`

Home directory for writable storage

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/flarum"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)

## `services.flarum.user`

System user to run Flarum

**Type:** `string`

**Default:**

```nix
"flarum"
```

**Declared in:** [nixos/modules/services/web-apps/flarum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flarum.nix)
