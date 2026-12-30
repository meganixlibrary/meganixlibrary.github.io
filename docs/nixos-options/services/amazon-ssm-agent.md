---
title: "services.amazon-ssm-agent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.amazon-ssm-agent"
license: "MIT"
options: 2
---

# services.amazon-ssm-agent

## `services.amazon-ssm-agent.enable`

Whether to enable Amazon SSM agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/amazon-ssm-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/amazon-ssm-agent.nix)

## `services.amazon-ssm-agent.package`

The amazon-ssm-agent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.amazon-ssm-agent
```

**Declared in:** [nixos/modules/services/misc/amazon-ssm-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/amazon-ssm-agent.nix)
