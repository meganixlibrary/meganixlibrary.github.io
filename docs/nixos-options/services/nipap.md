---
title: "services.nipap"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nipap"
license: "MIT"
options: 23
---

# services.nipap

## `services.nipap.enable`

Whether to enable global Neat IP Address Planner (NIPAP) configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.authBackendSettings`

auth.backends options to set in /etc/nipap/nipap.conf.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{
  local = {
    db_path = "/var/lib/nipap/local_auth.db";
    type = "SqliteAuth";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.nipap-www.enable`

Whether to enable nipap-www server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.nipap-www.package`

The nipap-www package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nipap-www
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.nipap-www.host`

Host to bind to.

**Type:** `null or string`

**Default:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.nipap-www.port`

Port to bind to.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
21337
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.nipap-www.umask`

umask for files written by Gunicorn, including UNIX socket.

**Type:** `string`

**Default:**

```nix
"0"
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.nipap-www.unixSocket`

Path to UNIX socket to bind to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/nipap/nipap-www.sock"
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.nipap-www.workers`

Number of worker processes for Gunicorn to fork.

**Type:** `signed integer`

**Default:**

```nix
4
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.nipap-www.xmlrpcURIFile`

Path to file containing XMLRPC URI for use by web UI - this is a secret, since it contains auth credentials. If null, it will be initialized assuming that the auth database is local.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.nipapd.enable`

Whether to enable nipapd server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.nipapd.package`

The nipap package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nipap
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.nipapd.database.createLocally`

Create a nipap database automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.settings`

Configuration options to set in /etc/nipap/nipap.conf.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.settings.auth.auth_cache_timeout`

Seconds to store cached auth entries for.

**Type:** `signed integer`

**Default:**

```nix
3600
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.settings.auth.default_backend`

Name of auth backend to use by default.

**Type:** `string`

**Default:**

```nix
"local"
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.settings.nipapd.db_host`

PostgreSQL host to connect to. Empty means use UNIX socket.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.settings.nipapd.db_name`

Name of database to use on PostgreSQL server.

**Type:** `string`

**Default:**

```nix
"nipap"
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.settings.nipapd.debug`

Enable debug logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.settings.nipapd.foreground`

Remain in foreground rather than forking to background.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.settings.nipapd.listen`

IP address to bind nipapd to.

**Type:** `string`

**Default:**

```nix
"::1"
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.settings.nipapd.port`

Port to bind nipapd to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1337
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)

## `services.nipap.user`

User to use for running NIPAP services.

**Type:** `string`

**Default:**

```nix
"nipap"
```

**Declared in:** [nixos/modules/services/web-apps/nipap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nipap.nix)
