---
title: "services.ocsinventory-agent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ocsinventory-agent"
license: "MIT"
options: 9
---

# services.ocsinventory-agent

## `services.ocsinventory-agent.enable`

Whether to enable OCS Inventory Agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/ocsinventory-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ocsinventory-agent.nix)

## `services.ocsinventory-agent.package`

The ocsinventory-agent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ocsinventory-agent
```

**Declared in:** [nixos/modules/services/monitoring/ocsinventory-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ocsinventory-agent.nix)

## `services.ocsinventory-agent.interval`

How often we run the ocsinventory-agent service. Runs by default every daily.

The format is described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"daily"
```

**Example:**

```nix
"06:00"
```

**Declared in:** [nixos/modules/services/monitoring/ocsinventory-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ocsinventory-agent.nix)

## `services.ocsinventory-agent.settings`

Configuration for /etc/ocsinventory-agent/ocsinventory-agent.cfg.

Refer to `ocsinventory-agent(1)` for available options.

**Type:** `open submodule of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  debug = true;
  server = "https://ocsinventory.localhost:8080/ocsinventory";
  tag = "01234567890123";
}
```

**Declared in:** [nixos/modules/services/monitoring/ocsinventory-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ocsinventory-agent.nix)

## `services.ocsinventory-agent.settings.ca`

Path to CA certificates file in PEM format, for server SSL certificate validation.

**Type:** `absolute path`

**Default:**

```nix
config.security.pki.caBundle
```

**Declared in:** [nixos/modules/services/monitoring/ocsinventory-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ocsinventory-agent.nix)

## `services.ocsinventory-agent.settings.debug`

Whether to enable debug mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/ocsinventory-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ocsinventory-agent.nix)

## `services.ocsinventory-agent.settings.local`

If specified, the OCS Inventory Agent will run in offline mode and the resulting inventory file will be stored in the specified path.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/ocsinventory-agent/reports"
```

**Declared in:** [nixos/modules/services/monitoring/ocsinventory-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ocsinventory-agent.nix)

## `services.ocsinventory-agent.settings.server`

The URI of the OCS Inventory server where to send the inventory file.

This option is ignored if [`services.ocsinventory-agent.settings.local`](#servicesocsinventory-agentsettingslocal) is set.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://ocsinventory.localhost:8080/ocsinventory"
```

**Declared in:** [nixos/modules/services/monitoring/ocsinventory-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ocsinventory-agent.nix)

## `services.ocsinventory-agent.settings.tag`

Tag for the generated inventory.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"01234567890123"
```

**Declared in:** [nixos/modules/services/monitoring/ocsinventory-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ocsinventory-agent.nix)
