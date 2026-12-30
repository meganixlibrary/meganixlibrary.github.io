---
title: "services.mmsd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mmsd"
license: "MIT"
options: 2
---

# services.mmsd

## `services.mmsd.enable`

Whether to enable Multimedia Messaging Service Daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mmsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mmsd.nix)

## `services.mmsd.extraArgs`

Extra arguments passed to `mmsd-tng`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--debug"
]
```

**Declared in:** [nixos/modules/services/networking/mmsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mmsd.nix)
