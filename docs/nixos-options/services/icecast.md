---
title: "services.icecast"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.icecast"
license: "MIT"
options: 7
---

# services.icecast

## `services.icecast.enable`

Whether to enable Icecast server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/icecast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/icecast.nix)

## `services.icecast.admin.password`

Password used for all administration functions.

**Type:** `string`

**Declared in:** [nixos/modules/services/audio/icecast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/icecast.nix)

## `services.icecast.admin.user`

Username used for all administration functions.

**Type:** `string`

**Default:**

```nix
"admin"
```

**Declared in:** [nixos/modules/services/audio/icecast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/icecast.nix)

## `services.icecast.extraConfig`

Extra configuration added to `icecast.xml` inside the `<icecast>` element.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/audio/icecast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/icecast.nix)

## `services.icecast.hostname`

DNS name or IP address that will be used for the stream directory lookups or possibly the playlist generation if a Host header is not provided.

**Type:** `null or string`

**Default:**

```nix
config.networking.domain
```

**Declared in:** [nixos/modules/services/audio/icecast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/icecast.nix)

## `services.icecast.listen.address`

Address Icecast will listen on.

**Type:** `string`

**Default:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/audio/icecast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/icecast.nix)

## `services.icecast.listen.port`

TCP port that will be used to accept client connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8000
```

**Declared in:** [nixos/modules/services/audio/icecast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/icecast.nix)
