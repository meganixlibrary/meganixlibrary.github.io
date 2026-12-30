---
title: "services.loki"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.loki"
license: "MIT"
options: 8
---

# services.loki

## `services.loki.enable`

Whether to enable Grafana Loki.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/loki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/loki.nix)

## `services.loki.package`

The grafana-loki package to use.

**Type:** `package`

**Default:**

```nix
pkgs.grafana-loki
```

**Declared in:** [nixos/modules/services/monitoring/loki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/loki.nix)

## `services.loki.configFile`

Specify a configuration file that Loki should use.

Cannot be specified together with [`services.loki.configuration`](#serviceslokiconfiguration).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/loki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/loki.nix)

## `services.loki.configuration`

Specify the configuration for Loki in Nix.

See [documentation of Grafana Loki](https://grafana.com/docs/loki/latest/configure/) for all available options.

Cannot be specified together with [`services.loki.configFile`](#serviceslokiconfigfile).

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/loki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/loki.nix)

## `services.loki.dataDir`

Specify the data directory for Loki.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/loki"
```

**Declared in:** [nixos/modules/services/monitoring/loki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/loki.nix)

## `services.loki.extraFlags`

Specify a list of additional command line flags, which get escaped and are then passed to Loki.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--server.http-listen-port=3101"
]
```

**Declared in:** [nixos/modules/services/monitoring/loki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/loki.nix)

## `services.loki.group`

Group under which the Loki service runs.

**Type:** `string`

**Default:**

```nix
"loki"
```

**Declared in:** [nixos/modules/services/monitoring/loki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/loki.nix)

## `services.loki.user`

User under which the Loki service runs.

**Type:** `string`

**Default:**

```nix
"loki"
```

**Declared in:** [nixos/modules/services/monitoring/loki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/loki.nix)
