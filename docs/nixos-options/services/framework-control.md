---
title: "services.framework-control"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.framework-control"
license: "MIT"
options: 2
---

# services.framework-control

## `services.framework-control.enable`

Whether to enable Framework Control device hardware service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/framework-control.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/framework-control.nix)

## `services.framework-control.package`

The framework-control package to use.

**Type:** `package`

**Default:**

```nix
pkgs.framework-control
```

**Declared in:** [nixos/modules/services/hardware/framework-control.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/framework-control.nix)
