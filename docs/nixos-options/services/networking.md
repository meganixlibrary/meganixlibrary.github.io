---
title: "services.networking"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.networking"
license: "MIT"
options: 4
---

# services.networking

## `services.networking.websockify.enable`

Whether to enable websockify to forward websocket connections to TCP connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/websockify.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/websockify.nix)

## `services.networking.websockify.portMap`

Ports to map by default.

**Type:** `attribute set of 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/websockify.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/websockify.nix)

## `services.networking.websockify.sslCert`

Path to the SSL certificate.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/networking/websockify.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/websockify.nix)

## `services.networking.websockify.sslKey`

Path to the SSL key.

**Type:** `absolute path`

**Default:**

```nix
config.services.networking.websockify.sslCert
```

**Declared in:** [nixos/modules/services/networking/websockify.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/websockify.nix)
