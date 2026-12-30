---
title: "services.tempo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tempo"
license: "MIT"
options: 4
---

# services.tempo

## `services.tempo.enable`

Whether to enable Grafana Tempo.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/tracing/tempo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/tracing/tempo.nix)

## `services.tempo.configFile`

Specify a path to a configuration file that Tempo should use.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/tracing/tempo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/tracing/tempo.nix)

## `services.tempo.extraFlags`

Additional flags to pass to the `ExecStart=` in `tempo.service`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "-config.expand-env=true" ]
```

**Declared in:** [nixos/modules/services/tracing/tempo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/tracing/tempo.nix)

## `services.tempo.settings`

Specify the configuration for Tempo in Nix.

See <https://grafana.com/docs/tempo/latest/configuration/> for available options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/tracing/tempo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/tracing/tempo.nix)
