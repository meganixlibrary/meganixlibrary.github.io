---
title: "services.goss"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.goss"
license: "MIT"
options: 4
---

# services.goss

## `services.goss.enable`

Whether to enable Goss daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/goss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/goss.nix)

## `services.goss.package`

The goss package to use.

**Type:** `package`

**Default:**

```nix
pkgs.goss
```

**Declared in:** [nixos/modules/services/monitoring/goss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/goss.nix)

## `services.goss.environment`

Environment variables to set for the goss service.

See <https://github.com/goss-org/goss/blob/master/docs/manual.md>

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  GOSS_FMT = "json";
  GOSS_LISTEN = ":8080";
  GOSS_LOGLEVEL = "FATAL";
}
```

**Declared in:** [nixos/modules/services/monitoring/goss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/goss.nix)

## `services.goss.settings`

The global options in `config` file in yaml format.

Refer to <https://github.com/goss-org/goss/blob/master/docs/goss-json-schema.yaml> for schema.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  addr = {
    "tcp://localhost:8080" = {
      local-address = "127.0.0.1";
      reachable = true;
    };
  };
  service = {
    goss = {
      enabled = true;
      running = true;
    };
  };
}
```

**Declared in:** [nixos/modules/services/monitoring/goss.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/goss.nix)
