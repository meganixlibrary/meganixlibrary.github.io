---
title: "services.joycond"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.joycond"
license: "MIT"
options: 2
---

# services.joycond

## `services.joycond.enable`

Whether to enable support for Nintendo Pro Controllers and Joycons.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/joycond.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/joycond.nix)

## `services.joycond.package`

The joycond package to use.

**Type:** `package`

**Default:**

```nix
pkgs.joycond
```

**Declared in:** [nixos/modules/services/hardware/joycond.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/joycond.nix)
