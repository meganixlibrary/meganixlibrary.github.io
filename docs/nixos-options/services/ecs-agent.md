---
title: "services.ecs-agent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ecs-agent"
license: "MIT"
options: 3
---

# services.ecs-agent

## `services.ecs-agent.enable`

Whether to enable Amazon ECS agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/ecs-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/ecs-agent.nix)

## `services.ecs-agent.package`

The ecs-agent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ecs-agent
```

**Declared in:** [nixos/modules/virtualisation/ecs-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/ecs-agent.nix)

## `services.ecs-agent.extra-environment`

The environment the ECS agent should run with. See the ECS agent documentation for keys that work here.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/ecs-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/ecs-agent.nix)
