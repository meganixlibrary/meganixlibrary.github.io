---
title: "services.fider"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.fider"
license: "MIT"
options: 6
---

# services.fider

## `services.fider.enable`

Whether to enable the Fider server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/fider.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/fider.nix)

## `services.fider.package`

The fider package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fider
```

**Declared in:** [nixos/modules/services/web-apps/fider.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/fider.nix)

## `services.fider.dataDir`

Default data folder for Fider.

**Type:** `string`

**Default:**

```nix
"/var/lib/fider"
```

**Example:**

```nix
"/mnt/fider"
```

**Declared in:** [nixos/modules/services/web-apps/fider.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/fider.nix)

## `services.fider.database.url`

URI to use for the main PostgreSQL database. If this needs to include credentials that shouldn't be world-readable in the Nix store, set an environment file on the systemd service and override the `DATABASE_URL` entry. Pass the string `local` to setup a database on the local server.

**Type:** `string`

**Default:**

```nix
"local"
```

**Declared in:** [nixos/modules/services/web-apps/fider.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/fider.nix)

## `services.fider.environment`

Environment variables to set for the service. Secrets should be specified using `environmentFiles`. Refer to <https://github.com/getfider/fider/blob/stable/.example.env> and <https://github.com/getfider/fider/blob/stable/app/pkg/env/env.go> for available options.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  BASE_URL = "https://fider.example.com";
  BLOB_STORAGE = "fs";
  EMAIL = "smtp";
  EMAIL_NOREPLY = "fider@example.com";
  EMAIL_SMTP_HOST = "mail.example.com";
  EMAIL_SMTP_PORT = "587";
  EMAIL_SMTP_USERNAME = "fider@example.com";
  PORT = "31213";
}
```

**Declared in:** [nixos/modules/services/web-apps/fider.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/fider.nix)

## `services.fider.environmentFiles`

Files to load environment variables from. Loaded variables override values set in `environment`.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
"/run/secrets/fider.env"
```

**Declared in:** [nixos/modules/services/web-apps/fider.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/fider.nix)
