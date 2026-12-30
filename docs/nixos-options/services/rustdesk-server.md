---
title: "services.rustdesk-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rustdesk-server"
license: "MIT"
options: 8
---

# services.rustdesk-server

## `services.rustdesk-server.enable`

Whether to enable RustDesk, a remote access and remote control software, allowing maintenance of computers and other devices.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/rustdesk-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/rustdesk-server.nix)

## `services.rustdesk-server.package`

The rustdesk-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rustdesk-server
```

**Declared in:** [nixos/modules/services/monitoring/rustdesk-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/rustdesk-server.nix)

## `services.rustdesk-server.openFirewall`

Open the connection ports. TCP (21115, 21116, 21117, 21118, 21119) UDP (21116)

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/rustdesk-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/rustdesk-server.nix)

## `services.rustdesk-server.relay.enable`

Whether to enable the RustDesk relay server.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/rustdesk-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/rustdesk-server.nix)

## `services.rustdesk-server.relay.extraArgs`

A list of extra command line arguments to pass to the `hbbr` process.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-k"
  "_"
]
```

**Declared in:** [nixos/modules/services/monitoring/rustdesk-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/rustdesk-server.nix)

## `services.rustdesk-server.signal.enable`

Whether to enable the RustDesk signal server.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/rustdesk-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/rustdesk-server.nix)

## `services.rustdesk-server.signal.extraArgs`

A list of extra command line arguments to pass to the `hbbs` process.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-k"
  "_"
]
```

**Declared in:** [nixos/modules/services/monitoring/rustdesk-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/rustdesk-server.nix)

## `services.rustdesk-server.signal.relayHosts`

The relay server IP addresses or DNS names of the RustDesk relay.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/rustdesk-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/rustdesk-server.nix)
