---
title: "services.throttled"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.throttled"
license: "MIT"
options: 2
---

# services.throttled

## `services.throttled.enable`

Whether to enable fix for Intel CPU throttling.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/throttled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/throttled.nix)

## `services.throttled.extraConfig`

Alternative configuration

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/throttled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/throttled.nix)
