---
title: "services.heapster"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.heapster"
license: "MIT"
options: 5
---

# services.heapster

## `services.heapster.enable`

Whether to enable Heapster monitoring.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/heapster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/heapster.nix)

## `services.heapster.package`

The heapster package to use.

**Type:** `package`

**Default:**

```nix
pkgs.heapster
```

**Declared in:** [nixos/modules/services/monitoring/heapster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/heapster.nix)

## `services.heapster.extraOpts`

Heapster extra options

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/heapster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/heapster.nix)

## `services.heapster.sink`

Heapster metic sink

**Type:** `string`

**Example:**

```nix
"influxdb:http://localhost:8086"
```

**Declared in:** [nixos/modules/services/monitoring/heapster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/heapster.nix)

## `services.heapster.source`

Heapster metric source

**Type:** `string`

**Example:**

```nix
"kubernetes:https://kubernetes.default"
```

**Declared in:** [nixos/modules/services/monitoring/heapster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/heapster.nix)
