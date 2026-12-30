---
title: "services.glpiAgent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.glpiAgent"
license: "MIT"
options: 4
---

# services.glpiAgent

## `services.glpiAgent.enable`

Whether to enable GLPI Agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/glpi-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/glpi-agent.nix)

## `services.glpiAgent.package`

The glpi-agent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.glpi-agent
```

**Declared in:** [nixos/modules/services/monitoring/glpi-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/glpi-agent.nix)

## `services.glpiAgent.settings`

GLPI Agent configuration options. See <https://glpi-agent.readthedocs.io/en/latest/configuration.html> for all available options.

The 'server' option is mandatory and must point to your GLPI server.

**Type:** `attribute set of (boolean or signed integer or string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  server = [ "https://glpi.example.com/inventory" ];
  delaytime = 3600;
  tag = "production";
  logger = [ "stderr" "file" ];
  debug = 1;
  "no-category" = [ "printer" "software" ];
}
```

**Declared in:** [nixos/modules/services/monitoring/glpi-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/glpi-agent.nix)

## `services.glpiAgent.stateDir`

Directory where GLPI Agent stores its state.

**Type:** `string`

**Default:**

```nix
"/var/lib/glpi-agent"
```

**Declared in:** [nixos/modules/services/monitoring/glpi-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/glpi-agent.nix)
