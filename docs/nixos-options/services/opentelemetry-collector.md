---
title: "services.opentelemetry-collector"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.opentelemetry-collector"
license: "MIT"
options: 6
---

# services.opentelemetry-collector

## `services.opentelemetry-collector.enable`

Whether to enable Opentelemetry Collector.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/opentelemetry-collector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/opentelemetry-collector.nix)

## `services.opentelemetry-collector.package`

The opentelemetry-collector package to use.

**Type:** `package`

**Default:**

```nix
pkgs.opentelemetry-collector
```

**Declared in:** [nixos/modules/services/monitoring/opentelemetry-collector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/opentelemetry-collector.nix)

## `services.opentelemetry-collector.configFile`

Specify a path to a configuration file that Opentelemetry Collector should use.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/opentelemetry-collector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/opentelemetry-collector.nix)

## `services.opentelemetry-collector.settings`

Specify the configuration for Opentelemetry Collector in Nix.

See <https://opentelemetry.io/docs/collector/configuration/> for available options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/opentelemetry-collector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/opentelemetry-collector.nix)

## `services.opentelemetry-collector.validateConfigFile`

Whether to enable Validate configuration file.

**Type:** `boolean`

**Default:**

`true` unless `configFile` is a path outside the store

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/opentelemetry-collector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/opentelemetry-collector.nix)

## `services.opentelemetry-collector.validateConfigOverrides`

Property overrides passed to `otelcol validate` as `--set` arguments, used only for validation and not for the configuration that is deployed. Use this configuration option if you are relying on confmap providers like `${file:/path}` and `${env:VAR}` in your setup.

Note: `::` separates path elements, because component names may themselves contain `.` and `/`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "extensions::bearertokenauth::token=stub"
]
```

**Declared in:** [nixos/modules/services/monitoring/opentelemetry-collector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/opentelemetry-collector.nix)
