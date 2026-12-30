---
title: "services.mackerel-agent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mackerel-agent"
license: "MIT"
options: 8
---

# services.mackerel-agent

## `services.mackerel-agent.enable`

Whether to enable mackerel.io agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/mackerel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/mackerel-agent.nix)

## `services.mackerel-agent.apiKeyFile`

Path to file containing the Mackerel API key. The file should contain a single line of the following form:

`apikey = "EXAMPLE_API_KEY"`

**Type:** `absolute path`

**Example:**

```nix
"/run/keys/mackerel-api-key"
```

**Declared in:** [nixos/modules/services/monitoring/mackerel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/mackerel-agent.nix)

## `services.mackerel-agent.autoRetirement`

Whether to enable retiring the host upon OS shutdown .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/mackerel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/mackerel-agent.nix)

## `services.mackerel-agent.runAsRoot`

Whether to enable running as root.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/mackerel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/mackerel-agent.nix)

## `services.mackerel-agent.settings`

Options for mackerel-agent.conf.

Documentation: <https://mackerel.io/docs/entry/spec/agent>

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  silent = false;
  verbose = false;
}
```

**Declared in:** [nixos/modules/services/monitoring/mackerel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/mackerel-agent.nix)

## `services.mackerel-agent.settings.diagnostic`

Whether to enable collecting memory usage for the agent itself.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/mackerel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/mackerel-agent.nix)

## `services.mackerel-agent.settings.host_status.on_start`

Host status after agent startup.

**Type:** `one of "working", "standby", "maintenance", "poweroff"`

**Default:**

```nix
"working"
```

**Declared in:** [nixos/modules/services/monitoring/mackerel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/mackerel-agent.nix)

## `services.mackerel-agent.settings.host_status.on_stop`

Host status after agent shutdown.

**Type:** `one of "working", "standby", "maintenance", "poweroff"`

**Default:**

```nix
"poweroff"
```

**Declared in:** [nixos/modules/services/monitoring/mackerel-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/mackerel-agent.nix)
