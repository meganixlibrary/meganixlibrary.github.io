---
title: "services.linkding"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.linkding"
license: "MIT"
options: 19
---

# services.linkding

## `services.linkding.enable`

Whether to enable linkding, a self-hosted bookmark manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.package`

The linkding package to use.

**Type:** `package`

**Default:**

```nix
pkgs.linkding
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.address`

Address on which linkding listens.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.contextPath`

Configures a URL context path under which linkding is accessible. When set, linkding is available at `http://host:<port>/<contextPath>`. Must end with a `/` when non-empty.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"linkding/"
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.dataDir`

Directory used for all mutable state: SQLite database, secret key, favicons, previews, and assets.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/linkding"
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.database.createLocally`

Whether to automatically create a local PostgreSQL database and user.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.database.host`

PostgreSQL server host.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.database.name`

PostgreSQL database name.

**Type:** `string`

**Default:**

```nix
"linkding"
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.database.port`

PostgreSQL server port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5432
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.database.type`

Database engine to use. Defaults to SQLite.

**Type:** `one of "sqlite", "postgres"`

**Default:**

```nix
"sqlite"
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.database.user`

PostgreSQL user name.

**Type:** `string`

**Default:**

```nix
"linkding"
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.environmentFile`

Path to an environment file loaded by all linkding services. Useful for injecting secrets that should not appear in the Nix store, such as `LD_DB_PASSWORD` or `LD_SUPERUSER_PASSWORD`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/linkding.env"
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.group`

Group under which linkding runs.

> **Note:** If left as the default value this group will automatically be created on system activation, otherwise you are responsible for ensuring the group exists before the linkding service starts.

**Type:** `string`

**Default:**

```nix
"linkding"
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.openFirewall`

Open the linkding port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.port`

Port on which linkding listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9090
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.processes`

Number of uWSGI processes to spawn.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.settings`

Additional environment variables passed to linkding. Refer to the [linkding documentation](https://linkding.link/options/) for the full list of supported `LD_*` options.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  LD_DISABLE_BACKGROUND_TASKS = "True";
  LD_DISABLE_URL_VALIDATION = "True";
  LD_ENABLE_OIDC = "True";
}
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.threads`

Number of threads to spawn (per uWSGI process).

**Type:** `positive integer, meaning >0`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)

## `services.linkding.user`

User account under which linkding runs.

> **Note:** If left as the default value this user will automatically be created on system activation, otherwise you are responsible for ensuring the user exists before the linkding service starts.

**Type:** `string`

**Default:**

```nix
"linkding"
```

**Declared in:** [nixos/modules/services/web-apps/linkding.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/linkding.nix)
