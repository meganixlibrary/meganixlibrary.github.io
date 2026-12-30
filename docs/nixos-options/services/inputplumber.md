---
title: "services.inputplumber"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.inputplumber"
license: "MIT"
options: 2
---

# services.inputplumber

## `services.inputplumber.enable`

Whether to enable InputPlumber.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/inputplumber.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/inputplumber.nix)

## `services.inputplumber.package`

The inputplumber package to use.

**Type:** `package`

**Default:**

```nix
pkgs.inputplumber
```

**Declared in:** [nixos/modules/services/hardware/inputplumber.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/inputplumber.nix)
