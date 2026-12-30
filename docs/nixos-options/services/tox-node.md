---
title: "services.tox-node"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tox-node"
license: "MIT"
options: 9
---

# services.tox-node

## `services.tox-node.enable`

Whether to enable Tox Node service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tox-node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tox-node.nix)

## `services.tox-node.keysFile`

Path to the file where DHT keys are stored.

**Type:** `string`

**Default:**

```nix
"/var/lib/tox-node/keys"
```

**Declared in:** [nixos/modules/services/networking/tox-node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tox-node.nix)

## `services.tox-node.lanDiscovery`

Enable local network discovery.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tox-node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tox-node.nix)

## `services.tox-node.logType`

Logging implementation.

**Type:** `one of "Stderr", "Stdout", "Syslog", "None"`

**Default:**

```nix
"Stderr"
```

**Declared in:** [nixos/modules/services/networking/tox-node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tox-node.nix)

## `services.tox-node.motd`

Message of the day

**Type:** `string`

**Default:**

```nix
"Hi from tox-rs! I'm up {{uptime}}. TCP: incoming {{tcp_packets_in}}, outgoing {{tcp_packets_out}}, UDP: incoming {{udp_packets_in}}, outgoing {{udp_packets_out}}"
```

**Declared in:** [nixos/modules/services/networking/tox-node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tox-node.nix)

## `services.tox-node.tcpAddresses`

TCP addresses to run TCP relay.

**Type:** `list of string`

**Default:**

```nix
[
  "0.0.0.0:33445"
]
```

**Declared in:** [nixos/modules/services/networking/tox-node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tox-node.nix)

## `services.tox-node.tcpConnectionLimit`

Maximum number of active TCP connections relay can hold

**Type:** `signed integer`

**Default:**

```nix
8192
```

**Declared in:** [nixos/modules/services/networking/tox-node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tox-node.nix)

## `services.tox-node.threads`

Number of threads for execution

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/networking/tox-node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tox-node.nix)

## `services.tox-node.udpAddress`

UDP address to run DHT node.

**Type:** `string`

**Default:**

```nix
"0.0.0.0:33445"
```

**Declared in:** [nixos/modules/services/networking/tox-node.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tox-node.nix)
