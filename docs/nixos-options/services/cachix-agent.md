---
title: "services.cachix-agent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cachix-agent"
license: "MIT"
options: 7
---

# services.cachix-agent

## `services.cachix-agent.enable`

Whether to enable Cachix Deploy Agent: <https://docs.cachix.org/deploy/>.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/cachix-agent/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-agent/default.nix)

## `services.cachix-agent.package`

The cachix package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cachix
```

**Declared in:** [nixos/modules/services/system/cachix-agent/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-agent/default.nix)

## `services.cachix-agent.credentialsFile`

Required file that needs to contain CACHIX_AGENT_TOKEN=...

**Type:** `absolute path`

**Default:**

```nix
"/etc/cachix-agent.token"
```

**Declared in:** [nixos/modules/services/system/cachix-agent/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-agent/default.nix)

## `services.cachix-agent.host`

Cachix uri to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/system/cachix-agent/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-agent/default.nix)

## `services.cachix-agent.name`

Agent name, usually same as the hostname

**Type:** `string`

**Default:**

```nix
"config.networking.hostName"
```

**Declared in:** [nixos/modules/services/system/cachix-agent/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-agent/default.nix)

## `services.cachix-agent.profile`

Profile name, defaults to 'system' (NixOS).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/system/cachix-agent/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-agent/default.nix)

## `services.cachix-agent.verbose`

Enable verbose output

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/system/cachix-agent/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-agent/default.nix)
