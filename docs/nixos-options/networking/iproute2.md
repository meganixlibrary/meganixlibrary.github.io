---
title: "networking.iproute2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.iproute2"
license: "MIT"
options: 2
---

# networking.iproute2

## `networking.iproute2.enable`

Whether to enable copying IP route configuration files.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/config/iproute2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/iproute2.nix)

## `networking.iproute2.rttablesExtraConfig`

Verbatim lines to add to /etc/iproute2/rt_tables

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/config/iproute2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/iproute2.nix)
