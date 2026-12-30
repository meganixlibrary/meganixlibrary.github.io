---
title: "services.telegraf"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.telegraf"
license: "MIT"
options: 4
---

# services.telegraf

## `services.telegraf.enable`

Whether to enable telegraf server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/telegraf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/telegraf.nix)

## `services.telegraf.package`

The telegraf package to use.

**Type:** `package`

**Default:**

```nix
pkgs.telegraf
```

**Declared in:** [nixos/modules/services/monitoring/telegraf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/telegraf.nix)

## `services.telegraf.environmentFiles`

File to load as environment file. Environment variables from this file will be interpolated into the config file using envsubst with this syntax: `$ENVIRONMENT` or `${VARIABLE}`. This is useful to avoid putting secrets into the nix store.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/keys/telegraf.env"
]
```

**Declared in:** [nixos/modules/services/monitoring/telegraf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/telegraf.nix)

## `services.telegraf.extraConfig`

Extra configuration options for telegraf

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  inputs = {
    statsd = {
      delete_timings = true;
      service_address = ":8125";
    };
  };
  outputs = {
    influxdb = {
      database = "telegraf";
      urls = [
        "http://localhost:8086"
      ];
    };
  };
}
```

**Declared in:** [nixos/modules/services/monitoring/telegraf.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/telegraf.nix)
