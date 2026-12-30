---
title: "location"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=location"
license: "MIT"
options: 3
---

# location

## `location.latitude`

Your current latitude, between `-90.0` and `90.0`. Must be provided along with longitude.

**Type:** `floating point number`

**Declared in:** [nixos/modules/config/locale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/locale.nix)

## `location.longitude`

Your current longitude, between between `-180.0` and `180.0`. Must be provided along with latitude.

**Type:** `floating point number`

**Declared in:** [nixos/modules/config/locale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/locale.nix)

## `location.provider`

The location provider to use for determining your location. If set to `manual` you must also provide latitude/longitude.

**Type:** `one of "manual", "geoclue2"`

**Default:**

```nix
"manual"
```

**Declared in:** [nixos/modules/config/locale.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/locale.nix)
