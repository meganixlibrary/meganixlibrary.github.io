---
title: "programs.openlogi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.openlogi"
license: "MIT"
options: 2
---

# programs.openlogi

## `programs.openlogi.enable`

Whether to enable OpenLogi, a local-first companion for Logitech HID++ peripherals.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/openlogi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/openlogi.nix)

## `programs.openlogi.package`

The openlogi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openlogi
```

**Declared in:** [nixos/modules/programs/openlogi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/openlogi.nix)
