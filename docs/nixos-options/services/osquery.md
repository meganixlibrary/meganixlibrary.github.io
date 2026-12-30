---
title: "services.osquery"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.osquery"
license: "MIT"
options: 7
---

# services.osquery

## `services.osquery.enable`

Whether to enable osqueryd daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/osquery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/osquery.nix)

## `services.osquery.package`

The osquery package to use.

**Type:** `package`

**Default:**

```nix
pkgs.osquery
```

**Declared in:** [nixos/modules/services/monitoring/osquery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/osquery.nix)

## `services.osquery.flags`

Attribute set of flag names and values to be written to the osqueryd flagfile. For more information, refer to <https://osquery.readthedocs.io/en/stable/installation/cli-flags>.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  config_refresh = "10";
}
```

**Declared in:** [nixos/modules/services/monitoring/osquery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/osquery.nix)

## `services.osquery.flags.database_path`

Path used for the database file.

> **Note:** If left as the default value, this directory will be automatically created before the service starts, otherwise you are responsible for ensuring the directory exists with the appropriate ownership and permissions.

**Type:** `absolute path` (read only)

**Default:**

```nix
"/var/lib/osquery/osquery.db"
```

**Declared in:** [nixos/modules/services/monitoring/osquery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/osquery.nix)

## `services.osquery.flags.logger_path`

Base directory used for logging.

> **Note:** If left as the default value, this directory will be automatically created before the service starts, otherwise you are responsible for ensuring the directory exists with the appropriate ownership and permissions.

**Type:** `absolute path` (read only)

**Default:**

```nix
"/var/log/osquery"
```

**Declared in:** [nixos/modules/services/monitoring/osquery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/osquery.nix)

## `services.osquery.flags.pidfile`

Path used for pid file.

**Type:** `absolute path` (read only)

**Default:**

```nix
"/run/osquery/osqueryd.pid"
```

**Declared in:** [nixos/modules/services/monitoring/osquery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/osquery.nix)

## `services.osquery.settings`

Configuration to be written to the osqueryd JSON configuration file. To understand the configuration format, refer to <https://osquery.readthedocs.io/en/stable/deployment/configuration/#configuration-components>.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  options = {
    utc = false;
  };
}
```

**Declared in:** [nixos/modules/services/monitoring/osquery.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/osquery.nix)
