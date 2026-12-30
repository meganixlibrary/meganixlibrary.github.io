---
title: "services.nezha-agent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nezha-agent"
license: "MIT"
options: 18
---

# services.nezha-agent

## `services.nezha-agent.enable`

Whether to enable Agent of Nezha Monitoring.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.package`

The nezha-agent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nezha-agent
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.clientSecretFile`

Path to the file contained the client_secret of the dashboard.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.debug`

Whether to enable verbose log.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.genUuid`

Whether to generate uuid from fqdn automatically. Please note that changes in hostname/domain will result in different uuid.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.settings`

Generate to `config.json` as a Nix attribute set. Check the [guide](https://nezha.wiki/en_US/guide/agent.html) for possible options.

**Type:** `open submodule of (JSON value)`

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.settings.disable_command_execute`

Disable executing the command from dashboard.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.settings.disable_nat`

Disable NAT penetration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.settings.disable_send_query`

Disable sending TCP/ICMP/HTTP requests.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.settings.gpu`

Enable GPU monitoring.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.settings.report_delay`

The interval between system status reportings. The value must be an integer from 1 to 4.

**Type:** `integer between 1 and 4 (both inclusive)`

**Default:**

```nix
3
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.settings.server`

Address to the dashboard.

**Type:** `string`

**Example:**

```nix
"127.0.0.1:8008"
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.settings.skip_connection_count`

Do not monitor the number of connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.settings.skip_procs_count`

Do not monitor the number of processes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.settings.temperature`

Enable temperature monitoring.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.settings.tls`

Enable SSL/TLS encryption.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.settings.use_ipv6_country_code`

Use ipv6 countrycode to report location.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)

## `services.nezha-agent.settings.uuid`

Must be set to a unique identifier, preferably a UUID according to RFC 4122. UUIDs can be generated with `uuidgen` command, found in the `util-linux` package.

Set [`services.nezha-agent.genUuid`](#servicesnezha-agentgenuuid) to true to generate uuid from [`networking.fqdn`](../networking.md#networkingfqdn) automatically.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"6ba7b810-9dad-11d1-80b4-00c04fd430c8"
```

**Declared in:** [nixos/modules/services/monitoring/nezha-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha-agent.nix)
