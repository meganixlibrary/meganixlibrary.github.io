---
title: "services.etebase-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.etebase-server"
license: "MIT"
options: 15
---

# services.etebase-server

## `services.etebase-server.enable`

Whether to enable the Etebase server.

Once enabled you need to create an admin user by invoking the shell command `etebase-server createsuperuser` with the user specified by the `user` option or a superuser. Then you can login and create accounts on your-etebase-server.com/admin

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)

## `services.etebase-server.package`

The etebase-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.etebase-server
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)

## `services.etebase-server.dataDir`

Directory to store the Etebase server data.

**Type:** `string`

**Default:**

```nix
"/var/lib/etebase-server"
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)

## `services.etebase-server.openFirewall`

Whether to open ports in the firewall for the server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)

## `services.etebase-server.port`

Port to listen on.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8001
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)

## `services.etebase-server.settings`

Configuration for `etebase-server`. Refer to <https://github.com/etesync/server/blob/master/etebase-server.ini.example> and <https://github.com/etesync/server/wiki> for details on supported values.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  allowed_hosts = {
    allowed_host2 = "localhost";
  };
  global = {
    debug = true;
    media_root = "/path/to/media";
  };
}
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)

## `services.etebase-server.settings.allowed_hosts.allowed_host1`

The main host that is allowed access.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)

## `services.etebase-server.settings.database.engine`

The database engine to use.

**Type:** `one of "django.db.backends.sqlite3", "django.db.backends.postgresql"`

**Default:**

```nix
"django.db.backends.sqlite3"
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)

## `services.etebase-server.settings.database.name`

The database name.

**Type:** `string`

**Default:**

```nix
"${config.services.etebase-server.dataDir}/db.sqlite3"
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)

## `services.etebase-server.settings.global.debug`

Whether to set django's DEBUG flag.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)

## `services.etebase-server.settings.global.media_root`

The media directory.

**Type:** `string`

**Default:**

```nix
"${config.services.etebase-server.dataDir}/media"
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)

## `services.etebase-server.settings.global.secret_file`

The path to a file containing the secret used as django's SECRET_KEY.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)

## `services.etebase-server.settings.global.static_root`

The directory for static files.

**Type:** `string`

**Default:**

```nix
"${config.services.etebase-server.dataDir}/static"
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)

## `services.etebase-server.unixSocket`

The path to the socket to bind to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/etebase-server/etebase-server.sock"
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)

## `services.etebase-server.user`

User under which Etebase server runs.

**Type:** `string`

**Default:**

```nix
"etebase-server"
```

**Declared in:** [nixos/modules/services/misc/etebase-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etebase-server.nix)
