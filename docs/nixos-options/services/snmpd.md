---
title: "services.snmpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.snmpd"
license: "MIT"
options: 7
---

# services.snmpd

## `services.snmpd.enable`

Whether to enable snmpd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/snmpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/snmpd.nix)

## `services.snmpd.package`

The net-snmp package to use.

**Type:** `package`

**Default:**

```nix
pkgs.net-snmp
```

**Declared in:** [nixos/modules/services/monitoring/snmpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/snmpd.nix)

## `services.snmpd.configFile`

Path to the snmpd.conf file. By default, if `configText` is set, a config file will be automatically generated.

**Type:** `absolute path`

**Default:**

The value of `configText`.

**Declared in:** [nixos/modules/services/monitoring/snmpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/snmpd.nix)

## `services.snmpd.configText`

The contents of the snmpd.conf. If the `configFile` option is set, this value will be ignored.

Note that the contents of this option will be added to the Nix store as world-readable plain text, `configFile` can be used in addition to a secret management tool to protect sensitive data.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/snmpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/snmpd.nix)

## `services.snmpd.listenAddress`

The address to listen on for SNMP and AgentX messages.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/monitoring/snmpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/snmpd.nix)

## `services.snmpd.openFirewall`

Open port in firewall for snmpd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/snmpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/snmpd.nix)

## `services.snmpd.port`

The port to listen on for SNMP and AgentX messages.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
161
```

**Declared in:** [nixos/modules/services/monitoring/snmpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/snmpd.nix)
