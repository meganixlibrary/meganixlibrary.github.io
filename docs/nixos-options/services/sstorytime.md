---
title: "services.sstorytime"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sstorytime"
license: "MIT"
options: 11
---

# services.sstorytime

## `services.sstorytime.enable`

Whether to enable SSTorytime, a unified graph process for mapping knowledge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/sstorytime.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sstorytime.nix)

## `services.sstorytime.package`

The sstorytime package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sstorytime
```

**Declared in:** [nixos/modules/services/web-apps/sstorytime.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sstorytime.nix)

## `services.sstorytime.configDir`

Directory that contains configuration files to be installed under `/etc/sstorytime`.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.sstorytime.package}/share/SSTconfig"
```

**Declared in:** [nixos/modules/services/web-apps/sstorytime.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sstorytime.nix)

## `services.sstorytime.database.createLocally`

Local PostgreSQL role/database `sstoryline` and default `settings.POSTGRESQL_URI` using the Unix socket at `/run/postgresql` (peer auth as user `sstoryline`).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/sstorytime.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sstorytime.nix)

## `services.sstorytime.environmentFile`

Optional EnvironmentFile (e.g. secrets for `POSTGRESQL_URI` via sops). Used by the service and by `sstorytime-run`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/sstorytime.env"
```

**Declared in:** [nixos/modules/services/web-apps/sstorytime.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sstorytime.nix)

## `services.sstorytime.httpPort`

HTTP listen port (redirects to HTTPS).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/sstorytime.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sstorytime.nix)

## `services.sstorytime.httpsPort`

HTTPS listen port for the web UI and API.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8443
```

**Declared in:** [nixos/modules/services/web-apps/sstorytime.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sstorytime.nix)

## `services.sstorytime.openFirewall`

Whether to enable opening the SSTorytime ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/sstorytime.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sstorytime.nix)

## `services.sstorytime.settings`

Environment for the service and `sstorytime-run`. Null values are omitted. Extra freeform keys are passed through as additional environment variables.

**Type:** `open submodule of attribute set of (null or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  POSTGRESQL_URI = "postgresql://sstoryline@/sstoryline?host=/run/postgresql";
}
```

**Declared in:** [nixos/modules/services/web-apps/sstorytime.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sstorytime.nix)

## `services.sstorytime.settings.POSTGRESQL_URI`

PostgreSQL connection URI. When `database.createLocally` is true, defaults to a peer-auth socket URI. For remote databases prefer `environmentFile` if the URI contains secrets.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"postgresql://sstoryline@/sstoryline?host=/run/postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/sstorytime.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sstorytime.nix)

## `services.sstorytime.settings.SST_CONFIG_PATH`

Directory of SSTconfig ontology files (arrows, closures, …). Defaults to `/etc/sstorytime` when the service is enabled.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/sstorytime"
```

**Declared in:** [nixos/modules/services/web-apps/sstorytime.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sstorytime.nix)
