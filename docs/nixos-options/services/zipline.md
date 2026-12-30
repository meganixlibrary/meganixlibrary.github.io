---
title: "services.zipline"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zipline"
license: "MIT"
options: 8
---

# services.zipline

## `services.zipline.enable`

Whether to enable Zipline.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/zipline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zipline.nix)

## `services.zipline.package`

The zipline package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zipline
```

**Declared in:** [nixos/modules/services/web-apps/zipline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zipline.nix)

## `services.zipline.database.createLocally`

Whether to enable and configure a local PostgreSQL database server.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/zipline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zipline.nix)

## `services.zipline.environmentFiles`

Files to load environment variables from (in addition to [`services.zipline.settings`](#servicesziplinesettings)). This is useful to avoid putting secrets into the nix store. See <https://zipline.diced.sh/docs/config> for more information.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/secrets/zipline.env"
]
```

**Declared in:** [nixos/modules/services/web-apps/zipline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zipline.nix)

## `services.zipline.settings`

Configuration of Zipline. See <https://zipline.diced.sh/docs/config> for more information.

**Type:** `open submodule of attribute set of (string or signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  CORE_HOSTNAME = "0.0.0.0";
  CORE_PORT = "3000";
  CORE_SECRET = "changethis";
  DATABASE_URL = "postgres://postgres:postgres@postgres/postgres";
  DATASOURCE_LOCAL_DIRECTORY = "/var/lib/zipline/uploads";
  DATASOURCE_TYPE = "local";
}
```

**Declared in:** [nixos/modules/services/web-apps/zipline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zipline.nix)

## `services.zipline.settings.CORE_HOSTNAME`

The hostname to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/zipline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zipline.nix)

## `services.zipline.settings.CORE_PORT`

The port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Example:**

```nix
8000
```

**Declared in:** [nixos/modules/services/web-apps/zipline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zipline.nix)

## `services.zipline.settings.CORE_TEMP_DIRECTORY`

The temporary directory to use for file uploads.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.zipline.settings.DATASOURCE_LOCAL_DIRECTORY}/.tmp"
```

**Declared in:** [nixos/modules/services/web-apps/zipline.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/zipline.nix)
