---
title: "services.wiki-js"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.wiki-js"
license: "MIT"
options: 11
---

# services.wiki-js

## `services.wiki-js.enable`

Whether to enable wiki-js.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/wiki-js.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wiki-js.nix)

## `services.wiki-js.environmentFile`

Environment file to inject e.g. secrets into the configuration.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/root/wiki-js.env"
```

**Declared in:** [nixos/modules/services/web-apps/wiki-js.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wiki-js.nix)

## `services.wiki-js.settings`

Settings to configure `wiki-js`. This directly corresponds to [the upstream configuration options](https://docs.requarks.io/install/config).

Secrets can be injected via the environment by

- specifying [`services.wiki-js.environmentFile`](#serviceswiki-jsenvironmentfile) to contain secrets
- and setting sensitive values to `$(ENVIRONMENT_VAR)` with this value defined in the environment-file.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/wiki-js.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wiki-js.nix)

## `services.wiki-js.settings.bindIP`

IPs the service should listen to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/wiki-js.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wiki-js.nix)

## `services.wiki-js.settings.db.db`

Name of the database to use.

**Type:** `string`

**Default:**

```nix
"wiki"
```

**Declared in:** [nixos/modules/services/web-apps/wiki-js.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wiki-js.nix)

## `services.wiki-js.settings.db.host`

Hostname or socket-path to connect to.

**Type:** `string`

**Example:**

```nix
"/run/postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/wiki-js.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wiki-js.nix)

## `services.wiki-js.settings.db.type`

Database driver to use for persistence. Please note that `sqlite` is currently not supported as the build process for it is currently not implemented in `pkgs.wiki-js` and it's not recommended by upstream for production use.

**Type:** `one of "postgres", "mysql", "mariadb", "mssql"`

**Default:**

```nix
"postgres"
```

**Declared in:** [nixos/modules/services/web-apps/wiki-js.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wiki-js.nix)

## `services.wiki-js.settings.logLevel`

Define how much detail is supposed to be logged at runtime.

**Type:** `one of "error", "warn", "info", "verbose", "debug", "silly"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/web-apps/wiki-js.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wiki-js.nix)

## `services.wiki-js.settings.offline`

Disable latest file updates and enable [sideloading](https://docs.requarks.io/install/sideload).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/wiki-js.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wiki-js.nix)

## `services.wiki-js.settings.port`

TCP port the process should listen to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/wiki-js.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wiki-js.nix)

## `services.wiki-js.stateDirectoryName`

Name of the directory in `/var/lib`.

**Type:** `string`

**Default:**

```nix
"wiki-js"
```

**Declared in:** [nixos/modules/services/web-apps/wiki-js.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wiki-js.nix)
