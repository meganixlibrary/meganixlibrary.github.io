---
title: "services.gmediarender"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gmediarender"
license: "MIT"
options: 8
---

# services.gmediarender

## `services.gmediarender.enable`

Whether to enable the gmediarender DLNA renderer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/gmediarender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/gmediarender.nix)

## `services.gmediarender.package`

The gmediarender package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gmrender-resurrect
```

**Declared in:** [nixos/modules/services/audio/gmediarender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/gmediarender.nix)

## `services.gmediarender.audioDevice`

The audio device to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/gmediarender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/gmediarender.nix)

## `services.gmediarender.audioSink`

The audio sink to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/gmediarender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/gmediarender.nix)

## `services.gmediarender.friendlyName`

A "friendly name" for identifying the endpoint.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/gmediarender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/gmediarender.nix)

## `services.gmediarender.initialVolume`

A default volume attenuation (in dB) for the endpoint.

**Type:** `null or signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/audio/gmediarender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/gmediarender.nix)

## `services.gmediarender.port`

Port that will be used to accept client connections.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/gmediarender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/gmediarender.nix)

## `services.gmediarender.uuid`

A UUID for uniquely identifying the endpoint. If you have multiple renderers on your network, you MUST set this.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/gmediarender.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/gmediarender.nix)
