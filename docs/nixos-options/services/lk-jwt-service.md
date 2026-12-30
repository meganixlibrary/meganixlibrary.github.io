---
title: "services.lk-jwt-service"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lk-jwt-service"
license: "MIT"
options: 5
---

# services.lk-jwt-service

## `services.lk-jwt-service.enable`

Whether to enable lk-jwt-service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/lk-jwt-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/lk-jwt-service.nix)

## `services.lk-jwt-service.package`

The lk-jwt-service package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lk-jwt-service
```

**Declared in:** [nixos/modules/services/matrix/lk-jwt-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/lk-jwt-service.nix)

## `services.lk-jwt-service.keyFile`

Path to a file containing the credential mapping (`<keyname>: <secret>`) to access LiveKit.

Example: `lk-jwt-service: f6lQGaHtM5HfgZjIcec3cOCRfiDqIine4CpZZnqdT5cE`

For more information, see <https://github.com/element-hq/lk-jwt-service#configuration>.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/matrix/lk-jwt-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/lk-jwt-service.nix)

## `services.lk-jwt-service.livekitUrl`

The public websocket URL for livekit. The proto needs to be either `wss://` (recommended) or `ws://` (insecure).

**Type:** `string matching the pattern ^wss?://.*`

**Example:**

```nix
"wss://example.com/livekit/sfu"
```

**Declared in:** [nixos/modules/services/matrix/lk-jwt-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/lk-jwt-service.nix)

## `services.lk-jwt-service.port`

Port that lk-jwt-service should listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/matrix/lk-jwt-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/lk-jwt-service.nix)
