---
title: "services.mimir"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mimir"
license: "MIT"
options: 5
---

# services.mimir

## `services.mimir.enable`

Whether to enable mimir.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/mimir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/mimir.nix)

## `services.mimir.package`

The mimir package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mimir
```

**Declared in:** [nixos/modules/services/monitoring/mimir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/mimir.nix)

## `services.mimir.configFile`

Specify a configuration file that Mimir should use.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/mimir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/mimir.nix)

## `services.mimir.configuration`

Specify the configuration for Mimir in Nix.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/mimir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/mimir.nix)

## `services.mimir.extraFlags`

Specify a list of additional command line flags, which get escaped and are then passed to Mimir.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--config.expand-env=true"
]
```

**Declared in:** [nixos/modules/services/monitoring/mimir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/mimir.nix)
