---
title: "services.pgscv"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pgscv"
license: "MIT"
options: 4
---

# services.pgscv

## `services.pgscv.enable`

Whether to enable pgSCV, a PostgreSQL ecosystem metrics collector.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/pgscv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/pgscv.nix)

## `services.pgscv.package`

The pgscv package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pgscv
```

**Declared in:** [nixos/modules/services/monitoring/pgscv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/pgscv.nix)

## `services.pgscv.logLevel`

Log level for pgSCV.

**Type:** `one of "debug", "info", "warn", "error"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/monitoring/pgscv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/pgscv.nix)

## `services.pgscv.settings`

Configuration for pgSCV, in YAML format.

See [configuration reference](https://github.com/cherts/pgscv/wiki/Configuration-settings-reference).

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/pgscv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/pgscv.nix)
