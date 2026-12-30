---
title: "services.rustical"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rustical"
license: "MIT"
options: 9
---

# services.rustical

## `services.rustical.enable`

Whether to enable RustiCali CalDAV/CardDAV server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/rustical.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rustical.nix)

## `services.rustical.package`

The rustical package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rustical
```

**Declared in:** [nixos/modules/services/web-apps/rustical.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rustical.nix)

## `services.rustical.environmentFiles`

Environment files to load into the runtime environment.

Check the documentation for how to construct [environment variables](https://lennart-k.github.io/rustical/installation/configuration/#environment-variables).

> **Tip:** Environment variables can substitute any config value and are useful for hiding secrets.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/keys/rustical.env"
]
```

**Declared in:** [nixos/modules/services/web-apps/rustical.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rustical.nix)

## `services.rustical.settings`

Your `/etc/rustical/config.toml` as a Nix attribute set.

Possible options can be found in the [Config struct](https://lennart-k.github.io/rustical/_crate/rustical/config/struct.Config.html). A default configuration can be viewed by running `rustical gen-config`.

**Type:** `open submodule of (TOML value)`

**Declared in:** [nixos/modules/services/web-apps/rustical.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rustical.nix)

## `services.rustical.settings.data_store.sqlite.db_url`

Path where the sqlite database is stored.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/rustical/db.sqlite3"
```

**Declared in:** [nixos/modules/services/web-apps/rustical.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rustical.nix)

## `services.rustical.settings.dav_push.enabled`

Whether to enable [WebDav Push](https://github.com/bitfireAT/webdav-push/) support.

This allows the server to notify clients about changed data.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/rustical.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rustical.nix)

## `services.rustical.settings.frontend.enabled`

Whether to enable the HTTP frontend.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/rustical.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rustical.nix)

## `services.rustical.settings.http.bind`

Address and port or UNIX socket path to bind the HTTP service to.

> **Note:** Rustical expects to be hosted behind a reverse proxy that provides HTTPS. Without HTTPS, the web frontend and some clients (e.g. Apple Calendar) may not work.

**Type:** `string`

**Default:**

```nix
"unix:/run/rustical/sock"
```

**Example:**

```nix
"[::]:4000"
```

**Declared in:** [nixos/modules/services/web-apps/rustical.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rustical.nix)

## `services.rustical.settings.nextcloud_login.enabled`

Whether to emulate the Nextcloud login flow.

This is supported in [DAVx5](https://www.davx5.com/) and enables automatic app token generation.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/rustical.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rustical.nix)
