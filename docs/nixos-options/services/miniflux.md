---
title: "services.miniflux"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.miniflux"
license: "MIT"
options: 10
---

# services.miniflux

## `services.miniflux.enable`

Whether to enable miniflux.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/miniflux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/miniflux.nix)

## `services.miniflux.package`

The miniflux package to use.

**Type:** `package`

**Default:**

```nix
pkgs.miniflux
```

**Declared in:** [nixos/modules/services/web-apps/miniflux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/miniflux.nix)

## `services.miniflux.adminCredentialsFile`

File containing the ADMIN_USERNAME and ADMIN_PASSWORD (length >= 6) in the format of an EnvironmentFile=, as described by [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/nixos/miniflux-admin-credentials"
```

**Declared in:** [nixos/modules/services/web-apps/miniflux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/miniflux.nix)

## `services.miniflux.config`

Configuration for Miniflux, refer to <https://miniflux.app/docs/configuration.html> for documentation on the supported values.

**Type:** `open submodule of attribute set of (string or signed integer)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/miniflux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/miniflux.nix)

## `services.miniflux.config.CREATE_ADMIN`

Create an admin user from environment variables.

**Type:** `signed integer or boolean convertible to it`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/miniflux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/miniflux.nix)

## `services.miniflux.config.DATABASE_URL`

Postgresql connection parameters. See [lib/pq](https://pkg.go.dev/github.com/lib/pq#hdr-Connection_String_Parameters) for more details.

**Type:** `null or string`

**Default:**

```nix
if createDatabaseLocally then "user=miniflux host=/run/postgresql dbname=miniflux" else null
```

**Declared in:** [nixos/modules/services/web-apps/miniflux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/miniflux.nix)

## `services.miniflux.config.LISTEN_ADDR`

Address to listen on. Use absolute path for a Unix socket. Multiple addresses can be specified, separated by commas.

**Type:** `string`

**Default:**

```nix
"localhost:8080"
```

**Example:**

```nix
"127.0.0.1:8080, 127.0.0.1:8081"
```

**Declared in:** [nixos/modules/services/web-apps/miniflux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/miniflux.nix)

## `services.miniflux.config.RUN_MIGRATIONS`

Run database migrations.

**Type:** `signed integer or boolean convertible to it`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/miniflux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/miniflux.nix)

## `services.miniflux.config.WATCHDOG`

Enable or disable Systemd watchdog.

**Type:** `signed integer or boolean convertible to it`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/miniflux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/miniflux.nix)

## `services.miniflux.createDatabaseLocally`

Whether a PostgreSQL database should be automatically created and configured on the local host. If set to `false`, you need provision a database yourself.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/miniflux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/miniflux.nix)
