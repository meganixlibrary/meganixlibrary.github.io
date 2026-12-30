---
title: "services.freefall"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.freefall"
license: "MIT"
options: 3
---

# services.freefall

## `services.freefall.enable`

Whether to protect HP/Dell laptop hard drives (not SSDs) in free fall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/freefall.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/freefall.nix)

## `services.freefall.package`

The freefall package to use.

**Type:** `package`

**Default:**

```nix
pkgs.freefall
```

**Declared in:** [nixos/modules/services/hardware/freefall.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/freefall.nix)

## `services.freefall.devices`

Device paths to all internal spinning hard drives.

**Type:** `list of string`

**Default:**

```nix
[
  "/dev/sda"
]
```

**Declared in:** [nixos/modules/services/hardware/freefall.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/freefall.nix)
