---
title: "services.jellystat"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jellystat"
license: "MIT"
options: 17
---

# services.jellystat

## `services.jellystat.enable`

Whether to enable Jellystat, a statistics app for Jellyfin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.package`

The jellystat package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jellystat
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.dataDir`

Persistent Jellystat state directory, holding the `backups` and `env` subdirectories.

Directories below `/var/lib` are managed with systemd's `StateDirectory=`, other locations with systemd-tmpfiles.

**Type:** `string`

**Default:**

```nix
"/var/lib/jellystat"
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.database.createLocally`

Whether to create a local PostgreSQL database for Jellystat. Jellystat connects to it over a Unix socket using peer authentication, so no password is required.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.group`

Group under which Jellystat runs. The group is only created automatically when left at the default.

**Type:** `string`

**Default:**

```nix
"jellystat"
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.openFirewall`

Whether to enable opening the firewall for Jellystat's HTTP port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.secretFiles`

Files whose contents are exported as environment variables, keyed by variable name. They are passed to the service with systemd `LoadCredential=` and never copied into the Nix store.

**Type:** `open submodule of attribute set of absolute path`

**Example:**

```nix
{
  JWT_SECRET = "/run/secrets/jellystat-jwt";
  JS_GEOLITE_LICENSE_KEY = "/run/secrets/geolite-key";
}
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.secretFiles.JWT_SECRET`

Path to a file containing the JWT signing secret.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.secretFiles.POSTGRES_PASSWORD`

Path to a file containing the PostgreSQL password. Not needed when [`services.jellystat.database.createLocally`](#servicesjellystatdatabasecreatelocally) is enabled.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.settings`

Environment variables passed to Jellystat. See the [upstream documentation](https://github.com/CyferShepard/Jellystat#environmental-variables) for the available variables. Secrets belong in [`services.jellystat.secretFiles`](#servicesjellystatsecretfiles) instead.

**Type:** `open submodule of attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  JS_BASE_URL = "/jellystat";
  POSTGRES_SSL_ENABLED = true;
  TZ = "Australia/Brisbane";
}
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.settings.JS_LISTEN_IP`

Address Jellystat listens on.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.settings.JS_PORT`

Port Jellystat listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.settings.POSTGRES_DB`

PostgreSQL database name.

**Type:** `string`

**Default:**

```nix
config.services.jellystat.settings.POSTGRES_USER
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.settings.POSTGRES_IP`

PostgreSQL host, or the directory containing its Unix socket.

**Type:** `string`

**Default:**

```nix
"/run/postgresql"
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.settings.POSTGRES_PORT`

PostgreSQL port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
config.services.postgresql.settings.port
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.settings.POSTGRES_USER`

PostgreSQL user.

**Type:** `string`

**Default:**

```nix
config.services.jellystat.user
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)

## `services.jellystat.user`

User account under which Jellystat runs. The user is only created automatically when left at the default.

**Type:** `string`

**Default:**

```nix
"jellystat"
```

**Declared in:** [nixos/modules/services/misc/jellystat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/jellystat.nix)
