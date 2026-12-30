---
title: "services.fakeroute"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.fakeroute"
license: "MIT"
options: 2
---

# services.fakeroute

## `services.fakeroute.enable`

Whether to enable the fakeroute service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/fakeroute.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/fakeroute.nix)

## `services.fakeroute.route`

Fake route that will appear after the real one to any host running a traceroute.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "216.102.187.130"
  "4.0.1.122"
  "198.116.142.34"
  "63.199.8.242"
]
```

**Declared in:** [nixos/modules/services/networking/fakeroute.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/fakeroute.nix)
