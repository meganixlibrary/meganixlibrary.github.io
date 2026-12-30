---
title: "services.leaps"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.leaps"
license: "MIT"
options: 4
---

# services.leaps

## `services.leaps.enable`

Whether to enable leaps, a pair programming service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/leaps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/leaps.nix)

## `services.leaps.address`

Hostname or IP-address to listen to. By default it will listen on all interfaces.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/leaps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/leaps.nix)

## `services.leaps.path`

Subdirectory used for reverse proxy setups

**Type:** `absolute path`

**Default:**

```nix
"/"
```

**Declared in:** [nixos/modules/services/misc/leaps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/leaps.nix)

## `services.leaps.port`

A port where leaps listens for incoming http requests

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/misc/leaps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/leaps.nix)
