---
title: "services.blackfire-agent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.blackfire-agent"
license: "MIT"
options: 4
---

# services.blackfire-agent

## `services.blackfire-agent.enable`

Whether to enable Blackfire profiler agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/blackfire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/blackfire.nix)

## `services.blackfire-agent.settings`

See <https://blackfire.io/docs/up-and-running/configuration/agent>

**Type:** `open submodule of attribute set of string`

**Declared in:** [nixos/modules/services/development/blackfire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/blackfire.nix)

## `services.blackfire-agent.settings.server-id`

Sets the server id used to authenticate with Blackfire

You can find your personal server-id at <https://blackfire.io/my/settings/credentials>

**Type:** `string`

**Declared in:** [nixos/modules/services/development/blackfire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/blackfire.nix)

## `services.blackfire-agent.settings.server-token`

Sets the server token used to authenticate with Blackfire

You can find your personal server-token at <https://blackfire.io/my/settings/credentials>

**Type:** `string`

**Declared in:** [nixos/modules/services/development/blackfire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/blackfire.nix)
