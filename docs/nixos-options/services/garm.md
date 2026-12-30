---
title: "services.garm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.garm"
license: "MIT"
options: 8
---

# services.garm

## `services.garm.enable`

Whether to enable GARM, a self-hosted runner manager for GitHub Actions and Gitea Actions.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/continuous-integration/garm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/garm.nix)

## `services.garm.package`

The garm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.garm
```

**Declared in:** [nixos/modules/services/continuous-integration/garm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/garm.nix)

## `services.garm.settings`

Configuration for GARM, rendered to `config.toml`. See <https://github.com/cloudbase/garm/blob/main/doc/configuration.md> for available settings. At least `jwt_auth.secret` and `database.passphrase` must be set.

Settings containing secret data should be set to an attribute set containing the attribute `_secret = "/path/to/secret"`, where that file contains the actual value. Secret files are loaded through systemd credentials, so they only need to be readable by root.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  apiserver.bind = "0.0.0.0";
  jwt_auth.secret._secret = "/run/keys/garm-jwt-secret";
  database.passphrase._secret = "/run/keys/garm-db-passphrase";
  provider = [
    {
      name = "incus";
      description = "Incus external provider";
      provider_type = "external";
      external = {
        provider_executable = lib.getExe pkgs.garm-provider-incus;
        config_file = "/etc/garm/incus-provider.toml";
      };
    }
  ];
}
```

**Declared in:** [nixos/modules/services/continuous-integration/garm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/garm.nix)

## `services.garm.settings.apiserver.bind`

Address the API server binds to. Runner instances fetch their metadata from it and report back to it, so it has to be reachable from wherever the provider creates them.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/continuous-integration/garm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/garm.nix)

## `services.garm.settings.apiserver.port`

Port the API server listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9997
```

**Declared in:** [nixos/modules/services/continuous-integration/garm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/garm.nix)

## `services.garm.settings.database.backend`

Database backend to use.

**Type:** `string`

**Default:**

```nix
"sqlite3"
```

**Declared in:** [nixos/modules/services/continuous-integration/garm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/garm.nix)

## `services.garm.settings.database.sqlite3.db_file`

Location of the SQLite database.

**Type:** `string`

**Default:**

```nix
"/var/lib/garm/garm.db"
```

**Declared in:** [nixos/modules/services/continuous-integration/garm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/garm.nix)

## `services.garm.settings.jwt_auth.time_to_live`

Lifetime of the tokens issued to runner instances.

**Type:** `string`

**Default:**

```nix
"8760h"
```

**Declared in:** [nixos/modules/services/continuous-integration/garm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/continuous-integration/garm.nix)
