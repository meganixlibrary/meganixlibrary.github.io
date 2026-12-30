---
title: "services.influxdb"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.influxdb"
license: "MIT"
options: 6
---

# services.influxdb

## `services.influxdb.enable`

Whether to enable the influxdb server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/influxdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/influxdb.nix)

## `services.influxdb.package`

The influxdb package to use.

**Type:** `package`

**Default:**

```nix
pkgs.influxdb
```

**Declared in:** [nixos/modules/services/databases/influxdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/influxdb.nix)

## `services.influxdb.dataDir`

Data directory for influxd data files.

**Type:** `absolute path`

**Default:**

```nix
"/var/db/influxdb"
```

**Declared in:** [nixos/modules/services/databases/influxdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/influxdb.nix)

## `services.influxdb.group`

Group under which influxdb runs

**Type:** `string`

**Default:**

```nix
"influxdb"
```

**Declared in:** [nixos/modules/services/databases/influxdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/influxdb.nix)

## `services.influxdb.settings`

Extra configuration options for influxdb

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/databases/influxdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/influxdb.nix)

## `services.influxdb.user`

User account under which influxdb runs

**Type:** `string`

**Default:**

```nix
"influxdb"
```

**Declared in:** [nixos/modules/services/databases/influxdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/influxdb.nix)
