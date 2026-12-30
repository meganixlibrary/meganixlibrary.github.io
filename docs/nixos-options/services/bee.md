---
title: "services.bee"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bee"
license: "MIT"
options: 6
---

# services.bee

## `services.bee.enable`

Whether to enable Ethereum Swarm Bee.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/bee.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bee.nix)

## `services.bee.package`

The bee package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bee
```

**Example:**

```nix
bee-unstable
```

**Declared in:** [nixos/modules/services/networking/bee.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bee.nix)

## `services.bee.daemonNiceLevel`

Daemon process priority for bee. 0 is the default Unix process priority, 19 is the lowest.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/bee.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bee.nix)

## `services.bee.group`

Group the bee binary should execute under.

**Type:** `string`

**Default:**

```nix
"bee"
```

**Declared in:** [nixos/modules/services/networking/bee.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bee.nix)

## `services.bee.settings`

Ethereum Swarm Bee configuration. Refer to <https://gateway.ethswarm.org/bzz/docs.swarm.eth/docs/installation/configuration/> for details on supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/bee.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bee.nix)

## `services.bee.user`

User the bee binary should execute under.

**Type:** `string`

**Default:**

```nix
"bee"
```

**Declared in:** [nixos/modules/services/networking/bee.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bee.nix)
