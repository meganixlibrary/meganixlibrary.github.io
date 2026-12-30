---
title: "services.zabbixAgent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zabbixAgent"
license: "MIT"
options: 9
---

# services.zabbixAgent

## `services.zabbixAgent.enable`

Whether to enable the Zabbix Agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-agent.nix)

## `services.zabbixAgent.package`

The agent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zabbix.agent
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-agent.nix)

## `services.zabbixAgent.extraPackages`

Packages to be added to the Zabbix `PATH`. Typically used to add executables for scripts, but can be anything.

**Type:** `list of package`

**Default:**

```nix
with pkgs; [ net-tools ]
```

**Example:**

```nix
with pkgs; [ net-tools mysql ]
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-agent.nix)

## `services.zabbixAgent.listen.ip`

List of comma delimited IP addresses that the agent should listen on.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-agent.nix)

## `services.zabbixAgent.listen.port`

Agent will listen on this port for connections from the server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
10050
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-agent.nix)

## `services.zabbixAgent.modules`

A set of modules to load.

**Type:** `attribute set of package`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "dummy.so" = pkgs.stdenv.mkDerivation {
    name = "zabbix-dummy-module-${cfg.package.version}";
    src = cfg.package.src;
    buildInputs = [ cfg.package ];
    sourceRoot = "zabbix-${cfg.package.version}/src/modules/dummy";
    installPhase = ''
      mkdir -p $out/lib
      cp dummy.so $out/lib/
    '';
  };
}
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-agent.nix)

## `services.zabbixAgent.openFirewall`

Open ports in the firewall for the Zabbix Agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-agent.nix)

## `services.zabbixAgent.server`

The IP address or hostname of the Zabbix server to connect to.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/zabbix-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-agent.nix)

## `services.zabbixAgent.settings`

Zabbix Agent configuration. Refer to <https://www.zabbix.com/documentation/current/manual/appendix/config/zabbix_agentd> for details on supported values.

**Type:** `attribute set of (signed integer or string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DebugLevel = 4;
  Hostname = "example.org";
}
```

**Declared in:** [nixos/modules/services/monitoring/zabbix-agent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/zabbix-agent.nix)
