---
title: "services.kapla"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kapla"
license: "MIT"
options: 10
---

# services.kapla

## `services.kapla.enable`

Whether to enable Kapla storage and transport service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/kapla.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/kapla.nix)

## `services.kapla.package`

Package to use for Kapla.

**Type:** `package`

**Default:**

```nix
"pkgs.ocamlPackages.kapla"
```

**Declared in:** [nixos/modules/services/networking/kapla.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/kapla.nix)

## `services.kapla.dataDirectory`

Directory where the ERIS blocks are stored.

**Type:** `string`

**Default:**

```nix
"/var/lib/kapla"
```

**Example:**

```nix
"/var/lib/kapla"
```

**Declared in:** [nixos/modules/services/networking/kapla.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/kapla.nix)

## `services.kapla.erisSocket.path`

The socket to listen for eris connections on.

**Type:** `string`

**Default:**

```nix
"/var/lib/kapla/eris.sock"
```

**Example:**

```nix
"/var/lib/kapla/eris.sock"
```

**Declared in:** [nixos/modules/services/networking/kapla.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/kapla.nix)

## `services.kapla.erisSocket.setSessionVariable`

Whether to enable Expose the eris socket in ERIS_UNIX_SOCKET.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/kapla.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/kapla.nix)

## `services.kapla.extraArgs`

Extra arguments to pass to `kapla serve`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/kapla.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/kapla.nix)

## `services.kapla.group`

Group required to access the kapla socket

**Type:** `string`

**Default:**

```nix
"kapla"
```

**Example:**

```nix
"kapla"
```

**Declared in:** [nixos/modules/services/networking/kapla.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/kapla.nix)

## `services.kapla.openFirewall`

Whether to enable Open the UDP ports for CoAP peers to connect.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/kapla.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/kapla.nix)

## `services.kapla.stateDirectory`

Directory for kapla's socket and lock files.

**Type:** `string`

**Default:**

```nix
"/var/lib/kapla"
```

**Example:**

```nix
"/var/lib/kapla"
```

**Declared in:** [nixos/modules/services/networking/kapla.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/kapla.nix)

## `services.kapla.user`

User the kapla binary should execute under.

**Type:** `string`

**Default:**

```nix
"kapla"
```

**Example:**

```nix
"kapla"
```

**Declared in:** [nixos/modules/services/networking/kapla.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/kapla.nix)
