---
title: "services.bookorbit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bookorbit"
license: "MIT"
options: 11
---

# services.bookorbit

## `services.bookorbit.enable`

Whether to enable BookOrbit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bookorbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bookorbit.nix)

## `services.bookorbit.package`

The bookorbit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bookorbit
```

**Declared in:** [nixos/modules/services/web-apps/bookorbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bookorbit.nix)

## `services.bookorbit.createDatabaseLocally`

Create the database locally.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bookorbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bookorbit.nix)

## `services.bookorbit.environment`

Environment variables to pass to the BookOrbit service. See <https://bookorbit.app/installation.html#configuration> for available options.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  APP_URL = "https://bookorbit.example.com";
  JWT_SECRET = "change-me";
  SETUP_BOOTSTRAP_TOKEN = "change-me";
}
```

**Declared in:** [nixos/modules/services/web-apps/bookorbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bookorbit.nix)

## `services.bookorbit.environment.APP_DATA_PATH`

Data storage directory.

**Type:** `string`

**Default:**

```nix
"/var/lib/bookorbit"
```

**Declared in:** [nixos/modules/services/web-apps/bookorbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bookorbit.nix)

## `services.bookorbit.environment.DATABASE_URL`

The URL of the postgresql database.

**Type:** `string`

**Default:**

```nix
if cfg.createDatabaseLocally then "postgresql:///bookorbit?host=/run/postgresql&user=bookorbit" else ""
```

**Declared in:** [nixos/modules/services/web-apps/bookorbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bookorbit.nix)

## `services.bookorbit.environment.PORT`

TCP port for the BookOrbit server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/bookorbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bookorbit.nix)

## `services.bookorbit.environmentFile`

Path of a file with extra environment variables to be loaded from disk. This file is not added to the nix store, so it can be used to pass secrets to BookOrbit. See <https://bookorbit.app/installation.html#configuration> for available options.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/bookorbit"
```

**Declared in:** [nixos/modules/services/web-apps/bookorbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bookorbit.nix)

## `services.bookorbit.group`

Group under which BookOrbit runs.

**Type:** `string`

**Default:**

```nix
"bookorbit"
```

**Declared in:** [nixos/modules/services/web-apps/bookorbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bookorbit.nix)

## `services.bookorbit.openFirewall`

Open the appropriate ports in the firewall for BookOrbit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bookorbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bookorbit.nix)

## `services.bookorbit.user`

User account under which BookOrbit runs.

**Type:** `string`

**Default:**

```nix
"bookorbit"
```

**Declared in:** [nixos/modules/services/web-apps/bookorbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bookorbit.nix)
