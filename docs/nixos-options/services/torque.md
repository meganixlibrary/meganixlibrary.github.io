---
title: "services.torque"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.torque"
license: "MIT"
options: 3
---

# services.torque

## `services.torque.mom.enable`

Whether to enable torque computing node.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/computing/torque/mom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/torque/mom.nix)

## `services.torque.mom.serverNode`

Hostname running pbs server.

**Type:** `string`

**Declared in:** [nixos/modules/services/computing/torque/mom.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/torque/mom.nix)

## `services.torque.server.enable`

Whether to enable torque server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/computing/torque/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/computing/torque/server.nix)
