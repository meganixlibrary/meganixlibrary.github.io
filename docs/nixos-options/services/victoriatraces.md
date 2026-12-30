---
title: "services.victoriatraces"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.victoriatraces"
license: "MIT"
options: 8
---

# services.victoriatraces

## `services.victoriatraces.enable`

Whether to enable VictoriaTraces is an open source distributed traces storage and query engine from VictoriaMetrics.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/victoriatraces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriatraces.nix)

## `services.victoriatraces.package`

The victoriatraces package to use.

**Type:** `package`

**Default:**

```nix
pkgs.victoriatraces
```

**Declared in:** [nixos/modules/services/databases/victoriatraces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriatraces.nix)

## `services.victoriatraces.basicAuthPasswordFile`

File that contains the Basic Auth password used to protect VictoriaTraces instance by authorization

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/victoriatraces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriatraces.nix)

## `services.victoriatraces.basicAuthUsername`

Basic Auth username used to protect VictoriaTraces instance by authorization

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/victoriatraces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriatraces.nix)

## `services.victoriatraces.extraOptions`

Extra options to pass to VictoriaTraces. See `victoria-traces -help` for possible options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-loggerLevel=WARN"
  "-retention.maxDiskSpaceUsageBytes=1073741824"
]
```

**Declared in:** [nixos/modules/services/databases/victoriatraces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriatraces.nix)

## `services.victoriatraces.listenAddress`

TCP address to listen for incoming http requests.

**Type:** `string`

**Default:**

```nix
":10428"
```

**Declared in:** [nixos/modules/services/databases/victoriatraces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriatraces.nix)

## `services.victoriatraces.retentionPeriod`

Retention period for trace data. Data older than retentionPeriod is automatically deleted.

**Type:** `string`

**Default:**

```nix
"7d"
```

**Example:**

```nix
"30d"
```

**Declared in:** [nixos/modules/services/databases/victoriatraces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriatraces.nix)

## `services.victoriatraces.stateDir`

Directory below `/var/lib` to store VictoriaTraces data. This directory will be created automatically using systemd's StateDirectory mechanism.

**Type:** `string`

**Default:**

```nix
"victoriatraces"
```

**Declared in:** [nixos/modules/services/databases/victoriatraces.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriatraces.nix)
