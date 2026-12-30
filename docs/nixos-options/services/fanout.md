---
title: "services.fanout"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.fanout"
license: "MIT"
options: 3
---

# services.fanout

## `services.fanout.enable`

Whether to enable fanout.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/config/fanout.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/fanout.nix)

## `services.fanout.bufferSize`

Size of /dev/fanout buffer in bytes

**Type:** `signed integer`

**Default:**

```nix
16384
```

**Declared in:** [nixos/modules/config/fanout.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/fanout.nix)

## `services.fanout.fanoutDevices`

Number of /dev/fanout devices

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/config/fanout.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/fanout.nix)
