---
title: "services.endlessh-go"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.endlessh-go"
license: "MIT"
options: 9
---

# services.endlessh-go

## `services.endlessh-go.enable`

Whether to enable endlessh-go service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/endlessh-go.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/endlessh-go.nix)

## `services.endlessh-go.package`

The endlessh-go package to use.

**Type:** `package`

**Default:**

```nix
pkgs.endlessh-go
```

**Declared in:** [nixos/modules/services/security/endlessh-go.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/endlessh-go.nix)

## `services.endlessh-go.extraOptions`

Additional command line options to pass to the endlessh-go daemon.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-conn_type=tcp4"
  "-max_clients=8192"
]
```

**Declared in:** [nixos/modules/services/security/endlessh-go.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/endlessh-go.nix)

## `services.endlessh-go.listenAddress`

Interface address to bind the endlessh-go daemon to SSH connections.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"[::]"
```

**Declared in:** [nixos/modules/services/security/endlessh-go.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/endlessh-go.nix)

## `services.endlessh-go.openFirewall`

Whether to open a firewall port for the SSH listener.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/endlessh-go.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/endlessh-go.nix)

## `services.endlessh-go.port`

Specifies on which port the endlessh-go daemon listens for SSH connections.

Setting this to `22` may conflict with `services.openssh`.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2222
```

**Example:**

```nix
22
```

**Declared in:** [nixos/modules/services/security/endlessh-go.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/endlessh-go.nix)

## `services.endlessh-go.prometheus.enable`

Whether to enable Prometheus integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/endlessh-go.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/endlessh-go.nix)

## `services.endlessh-go.prometheus.listenAddress`

Interface address to bind the endlessh-go daemon to answer Prometheus queries.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"[::]"
```

**Declared in:** [nixos/modules/services/security/endlessh-go.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/endlessh-go.nix)

## `services.endlessh-go.prometheus.port`

Specifies on which port the endlessh-go daemon listens for Prometheus queries.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2112
```

**Example:**

```nix
9119
```

**Declared in:** [nixos/modules/services/security/endlessh-go.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/endlessh-go.nix)
