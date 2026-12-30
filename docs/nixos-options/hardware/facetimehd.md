---
title: "hardware.facetimehd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.facetimehd"
license: "MIT"
options: 2
---

# hardware.facetimehd

## `hardware.facetimehd.enable`

Whether to enable the facetimehd kernel module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/webcam/facetimehd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/webcam/facetimehd.nix)

## `hardware.facetimehd.withCalibration`

Whether to include sensor calibration files for facetimehd. This makes colors look much better but is experimental, see <https://github.com/patjak/facetimehd/wiki/Extracting-the-sensor-calibration-files> for details.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/webcam/facetimehd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/webcam/facetimehd.nix)
