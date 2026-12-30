---
title: "services.ratbagd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ratbagd"
license: "MIT"
options: 2
---

# services.ratbagd

## `services.ratbagd.enable`

Whether to enable ratbagd for configuring gaming mice.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/ratbagd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/ratbagd.nix)

## `services.ratbagd.package`

The libratbag package to use.

**Type:** `package`

**Default:**

```nix
pkgs.libratbag
```

**Declared in:** [nixos/modules/services/hardware/ratbagd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/ratbagd.nix)
