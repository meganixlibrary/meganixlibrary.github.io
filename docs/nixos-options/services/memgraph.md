---
title: "services.memgraph"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.memgraph"
license: "MIT"
options: 12
---

# services.memgraph

## `services.memgraph.enable`

Whether to enable High-performance open-source in-memory graph database.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/memgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memgraph.nix)

## `services.memgraph.package`

The memgraph package to use.

**Type:** `package`

**Default:**

```nix
pkgs.memgraph
```

**Declared in:** [nixos/modules/services/databases/memgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memgraph.nix)

## `services.memgraph.environmentFile`

Path to environment file containing secrets like MEMGRAPH_USER or MEMGRAPH_PASSWORD. [`services.memgraph.settings`](#servicesmemgraphsettings) take precedence over these

See <https://memgraph.com/docs/database-management/configuration#environment-variables>

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/memgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memgraph.nix)

## `services.memgraph.openFirewall`

Whether to open the ports configured in [`services.memgraph.settings`](#servicesmemgraphsettings) on the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/memgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memgraph.nix)

## `services.memgraph.settings`

See <https://memgraph.com/docs/database-management/configuration#list-of-configuration-flags>

**Type:** `open submodule of attribute set of (string or signed integer or absolute path or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  telemetry-enabled = false;
  init-file = ./create_users.cypherl;
}
```

**Declared in:** [nixos/modules/services/databases/memgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memgraph.nix)

## `services.memgraph.settings.bolt-address`

IP address on which the Bolt server should listen

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/databases/memgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memgraph.nix)

## `services.memgraph.settings.bolt-port`

Port on which the Bolt server should listen

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7687
```

**Declared in:** [nixos/modules/services/databases/memgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memgraph.nix)

## `services.memgraph.settings.data-directory`

Path to directory in which to save all permanent data

**Type:** `absolute path` (read only)

**Default:**

```nix
"/var/lib/memgraph"
```

**Declared in:** [nixos/modules/services/databases/memgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memgraph.nix)

## `services.memgraph.settings.metrics-address`

Host for HTTP server for exposing metrics

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/databases/memgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memgraph.nix)

## `services.memgraph.settings.metrics-port`

Port for HTTP server for exposing metrics

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9091
```

**Declared in:** [nixos/modules/services/databases/memgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memgraph.nix)

## `services.memgraph.settings.monitoring-address`

IP address where the Memgraph's monitoring WebSocket server should listen

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/databases/memgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memgraph.nix)

## `services.memgraph.settings.monitoring-port`

Port on which the Memgraph's monitoring WebSocket server should listen

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7444
```

**Declared in:** [nixos/modules/services/databases/memgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/memgraph.nix)
