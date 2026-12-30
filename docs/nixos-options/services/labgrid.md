---
title: "services.labgrid"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.labgrid"
license: "MIT"
options: 6
---

# services.labgrid

## `services.labgrid.coordinator.enable`

Whether to enable Labgrid Coordinator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/labgrid/coordinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/labgrid/coordinator.nix)

## `services.labgrid.coordinator.package`

The labgrid package to use.

**Type:** `package`

**Default:**

```nix
pkgs.python3Packages.labgrid
```

**Declared in:** [nixos/modules/services/development/labgrid/coordinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/labgrid/coordinator.nix)

## `services.labgrid.coordinator.bindAddress`

Bind address for the labgrid coordinator.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/development/labgrid/coordinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/labgrid/coordinator.nix)

## `services.labgrid.coordinator.debug`

Whether to enable debug mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/development/labgrid/coordinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/labgrid/coordinator.nix)

## `services.labgrid.coordinator.openFirewall`

Whether to automatically open the coordinator listen port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/development/labgrid/coordinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/labgrid/coordinator.nix)

## `services.labgrid.coordinator.port`

Coordinator port to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
20408
```

**Declared in:** [nixos/modules/services/development/labgrid/coordinator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/labgrid/coordinator.nix)
