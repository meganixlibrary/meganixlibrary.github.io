---
title: "services.scollector"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.scollector"
license: "MIT"
options: 8
---

# services.scollector

## `services.scollector.enable`

Whether to run scollector.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/scollector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scollector.nix)

## `services.scollector.package`

The scollector package to use.

**Type:** `package`

**Default:**

```nix
pkgs.scollector
```

**Declared in:** [nixos/modules/services/monitoring/scollector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scollector.nix)

## `services.scollector.bosunHost`

Host and port of the bosun server that will store the collected data.

**Type:** `string`

**Default:**

```nix
"localhost:8070"
```

**Declared in:** [nixos/modules/services/monitoring/scollector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scollector.nix)

## `services.scollector.collectors`

An attribute set mapping the frequency of collection to a list of binaries that should be executed at that frequency. You can use "0" to run a binary forever.

**Type:** `attribute set of list of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ "0" = [ "${postgresStats}/bin/collect-stats" ]; }
```

**Declared in:** [nixos/modules/services/monitoring/scollector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scollector.nix)

## `services.scollector.extraConfig`

Extra scollector configuration added to the end of scollector.toml

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/scollector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scollector.nix)

## `services.scollector.extraOpts`

Extra scollector command line options

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-d"
]
```

**Declared in:** [nixos/modules/services/monitoring/scollector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scollector.nix)

## `services.scollector.group`

Group account under which scollector runs.

**Type:** `string`

**Default:**

```nix
"scollector"
```

**Declared in:** [nixos/modules/services/monitoring/scollector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scollector.nix)

## `services.scollector.user`

User account under which scollector runs.

**Type:** `string`

**Default:**

```nix
"scollector"
```

**Declared in:** [nixos/modules/services/monitoring/scollector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/scollector.nix)
