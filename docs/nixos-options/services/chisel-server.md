---
title: "services.chisel-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.chisel-server"
license: "MIT"
options: 8
---

# services.chisel-server

## `services.chisel-server.enable`

Whether to enable Chisel Tunnel Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/chisel-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/chisel-server.nix)

## `services.chisel-server.authfile`

Path to auth.json file

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/chisel-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/chisel-server.nix)

## `services.chisel-server.backend`

HTTP server to proxy normal requests to

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"http://127.0.0.1:8888"
```

**Declared in:** [nixos/modules/services/networking/chisel-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/chisel-server.nix)

## `services.chisel-server.host`

Address to listen on, falls back to 0.0.0.0

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"[::1]"
```

**Declared in:** [nixos/modules/services/networking/chisel-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/chisel-server.nix)

## `services.chisel-server.keepalive`

Keepalive interval, falls back to 25s

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"5s"
```

**Declared in:** [nixos/modules/services/networking/chisel-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/chisel-server.nix)

## `services.chisel-server.port`

Port to listen on, falls back to 8080

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/chisel-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/chisel-server.nix)

## `services.chisel-server.reverse`

Allow clients reverse port forwarding

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/chisel-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/chisel-server.nix)

## `services.chisel-server.socks5`

Allow clients access to internal SOCKS5 proxy

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/chisel-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/chisel-server.nix)
