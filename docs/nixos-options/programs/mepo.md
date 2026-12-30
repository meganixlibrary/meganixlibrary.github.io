---
title: "programs.mepo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.mepo"
license: "MIT"
options: 3
---

# programs.mepo

## `programs.mepo.enable`

Whether to enable Mepo, a fast, simple and hackable OSM map viewer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/mepo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/mepo.nix)

## `programs.mepo.locationBackends.geoclue`

Whether to enable location detection via geoclue

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/mepo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/mepo.nix)

## `programs.mepo.locationBackends.gpsd`

Whether to enable location detection via gpsd. This may require additional configuration of gpsd, see [here](../services/gpsd.md#servicesgpsdenable)

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/mepo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/mepo.nix)
