---
title: "services.prefect"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.prefect"
license: "MIT"
options: 14
---

# services.prefect

## `services.prefect.enable`

enable prefect server and worker services

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/scheduling/prefect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/prefect.nix)

## `services.prefect.package`

The prefect package to use.

**Type:** `package`

**Default:**

```nix
pkgs.prefect
```

**Declared in:** [nixos/modules/services/scheduling/prefect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/prefect.nix)

## `services.prefect.baseUrl`

External url the UI is reached at, when served by a reverse proxy. Defaults to the address the server itself binds, which is what you want when there is no proxy in front of it.

**Type:** `string`

**Default:**

```nix
"http://${host}:${toString port}"
```

**Example:**

```nix
"https://example.com/prefect"
```

**Declared in:** [nixos/modules/services/scheduling/prefect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/prefect.nix)

## `services.prefect.dataDir`

Working directory for the server. Note that Prefect's own state - including the SQLite database - lives in the unit's `StateDirectory` rather than here, since the service runs as a `DynamicUser`.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/prefect-server"
```

**Declared in:** [nixos/modules/services/scheduling/prefect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/prefect.nix)

## `services.prefect.database`

which database to use for prefect server: sqlite or postgres

**Type:** `one of "sqlite", "postgres"`

**Default:**

```nix
"sqlite"
```

**Declared in:** [nixos/modules/services/scheduling/prefect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/prefect.nix)

## `services.prefect.databaseHost`

database host for postgres only

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/scheduling/prefect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/prefect.nix)

## `services.prefect.databaseName`

database name for postgres only

**Type:** `string`

**Default:**

```nix
"prefect"
```

**Declared in:** [nixos/modules/services/scheduling/prefect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/prefect.nix)

## `services.prefect.databasePasswordFile`

Path to a file containing the postgres password as an environment variable assignment:

```
PREFECT_SERVER_DATABASE_PASSWORD=supersecret
```

Stored outside the nix store, read by systemd as an `EnvironmentFile`.

Leave `null` when postgres authenticates the server some other way, such as peer authentication over a unix socket.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/prefect-database-password"
```

**Declared in:** [nixos/modules/services/scheduling/prefect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/prefect.nix)

## `services.prefect.databasePort`

database port for postgres only

**Type:** `string`

**Default:**

```nix
"5432"
```

**Declared in:** [nixos/modules/services/scheduling/prefect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/prefect.nix)

## `services.prefect.databaseUser`

database user for postgres only

**Type:** `string`

**Default:**

```nix
"postgres"
```

**Declared in:** [nixos/modules/services/scheduling/prefect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/prefect.nix)

## `services.prefect.host`

Prefect server host

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/scheduling/prefect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/prefect.nix)

## `services.prefect.port`

Prefect server port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4200
```

**Declared in:** [nixos/modules/services/scheduling/prefect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/prefect.nix)

## `services.prefect.workerPools`

define a set of worker pools with submodule config. example: workerPools.my-pool = { installPolicy = "never"; };

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/scheduling/prefect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/prefect.nix)

## `services.prefect.workerPools.<name>.installPolicy`

install policy for the worker (always, if-not-present, never, prompt)

**Type:** `one of "always", "if-not-present", "never", "prompt"`

**Default:**

```nix
"always"
```

**Declared in:** [nixos/modules/services/scheduling/prefect.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/prefect.nix)
