---
title: "services.endlessh"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.endlessh"
license: "MIT"
options: 4
---

# services.endlessh

## `services.endlessh.enable`

Whether to enable endlessh service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/endlessh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/endlessh.nix)

## `services.endlessh.extraOptions`

Additional command line options to pass to the endlessh daemon.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-6"
  "-d 9000"
  "-v"
]
```

**Declared in:** [nixos/modules/services/security/endlessh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/endlessh.nix)

## `services.endlessh.openFirewall`

Whether to open a firewall port for the SSH listener.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/endlessh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/endlessh.nix)

## `services.endlessh.port`

Specifies on which port the endlessh daemon listens for SSH connections.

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

**Declared in:** [nixos/modules/services/security/endlessh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/endlessh.nix)
