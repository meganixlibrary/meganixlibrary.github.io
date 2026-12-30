---
title: "services.hologram-agent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hologram-agent"
license: "MIT"
options: 3
---

# services.hologram-agent

## `services.hologram-agent.enable`

Whether to enable the Hologram agent for AWS instance credentials

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/hologram-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-agent.nix)

## `services.hologram-agent.dialAddress`

Hologram server and port.

**Type:** `string`

**Default:**

```nix
"localhost:3100"
```

**Declared in:** [nixos/modules/services/security/hologram-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-agent.nix)

## `services.hologram-agent.httpPort`

Port for metadata service to listen on.

**Type:** `string`

**Default:**

```nix
"80"
```

**Declared in:** [nixos/modules/services/security/hologram-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/hologram-agent.nix)
