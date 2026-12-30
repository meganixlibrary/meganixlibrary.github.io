---
title: "services.pretalx"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pretalx"
license: "MIT"
options: 26
---

# services.pretalx

## `services.pretalx.enable`

Whether to enable pretalx.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.package`

The pretalx package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pretalx
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.celery.extraArgs`

Extra arguments to pass to celery.

See <https://docs.celeryq.dev/en/stable/reference/cli.html#celery-worker> for more info.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.database.createLocally`

Whether to automatically set up the database on the local DBMS instance.

Currently only supported for PostgreSQL. Not required for sqlite.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.environmentFiles`

Environment files that allow passing secret configuration values.

Each line must follow the `PRETALX_SECTION_KEY=value` pattern.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/secrets/pretalx/env"
]
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.finalPackage`

The effective pretalx package used. This is the base package with the selected plugins applied.

**Type:** `package` (read only)

**Default:**

```nix
''
  config.services.package.override {
    inherit (config.services.pretalx) plugins;
  }
''
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.group`

Group under which pretalx should run.

**Type:** `string`

**Default:**

```nix
"pretalx"
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.gunicorn.extraArgs`

Extra arguments to pass to gunicorn. See <https://docs.pretalx.org/administrator/installation.html#step-6-starting-pretalx-as-a-service> for details.

**Type:** `list of string`

**Default:**

```nix
[
  "--name=pretalx"
]
```

**Example:**

```nix
[
  "--name=pretalx"
  "--workers=4"
  "--max-requests=1200"
  "--max-requests-jitter=50"
  "--log-level=info"
]
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.nginx.enable`

Whether to set up an nginx virtual host.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.nginx.domain`

The domain name under which to set up the virtual host.

**Type:** `string`

**Example:**

```nix
"talks.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.plugins`

Pretalx plugins to install into the Python environment.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with config.services.pretalx.package.plugins; [
  pages
  youtube
];
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.settings`

pretalx configuration as a Nix attribute set. All settings can also be passed from the environment.

See <https://docs.pretalx.org/administrator/configure.html> for possible options.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.settings.celery.backend`

URI to the celery backend used for the asynchronous job queue.

**Type:** `null or string`

**Default:**

```nix
redis+socket://${config.services.redis.servers.pretalx.unixSocket}?virtual_host=1
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.settings.celery.broker`

URI to the celery broker used for the asynchronous job queue.

**Type:** `null or string`

**Default:**

```nix
redis+socket://${config.services.redis.servers.pretalx.unixSocket}?virtual_host=2
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.settings.database.backend`

Database backend to use.

Currently only PostgreSQL gets tested, and as such we don't support any other DBMS.

**Type:** `value "postgresql" (singular enum)` (read only)

**Default:**

```nix
"postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.settings.database.host`

Database host or socket path.

**Type:** `null or absolute path`

**Default:**

```nix
if config.services.pretalx.settings..database.backend == "postgresql" then "/run/postgresql"
else if config.services.pretalx.settings.database.backend == "mysql" then "/run/mysqld/mysqld.sock"
else null
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.settings.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"pretalx"
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.settings.database.user`

Database username.

**Type:** `string`

**Default:**

```nix
"pretalx"
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.settings.files.upload_limit`

Maximum file upload size in MiB.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
10
```

**Example:**

```nix
50
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.settings.filesystem.data`

Base path for all other storage paths.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/pretalx"
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.settings.filesystem.logs`

Path to the log directory, that pretalx logs message to.

**Type:** `absolute path`

**Default:**

```nix
"/var/log/pretalx"
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.settings.filesystem.static`

Path to the directory that contains static files.

**Type:** `absolute path` (read only)

**Default:**

```nix
"\${config.services.pretalx.finalPackage.static}/"
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.settings.redis.location`

URI to the redis server, used to speed up locking, caching and session storage.

**Type:** `null or string`

**Default:**

```nix
"unix://${config.services.redis.servers.pretalx.unixSocket}?db=0"
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.settings.redis.session`

Whether to use redis as the session storage.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.settings.site.url`

The base URI below which your pretalx instance will be reachable.

**Type:** `string`

**Default:**

```nix
https://${config.services.pretalx.nginx.domain}
```

**Example:**

```nix
"https://talks.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)

## `services.pretalx.user`

User under which pretalx should run.

**Type:** `string`

**Default:**

```nix
"pretalx"
```

**Declared in:** [nixos/modules/services/web-apps/pretalx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pretalx.nix)
