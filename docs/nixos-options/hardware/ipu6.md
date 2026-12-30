---
title: "hardware.ipu6"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.ipu6"
license: "MIT"
options: 3
---

# hardware.ipu6

## `hardware.ipu6.enable`

Whether to enable support for Intel IPU6/MIPI cameras.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/webcam/ipu6.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/webcam/ipu6.nix)

## `hardware.ipu6.platform`

Choose the version for your hardware platform.

Use `ipu6` for Tiger Lake, `ipu6ep` for Alder Lake or Raptor Lake, and `ipu6epmtl` for Meteor Lake.

**Type:** `one of "ipu6", "ipu6ep", "ipu6epmtl"`

**Declared in:** [nixos/modules/hardware/video/webcam/ipu6.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/webcam/ipu6.nix)

## `hardware.ipu6.videoDeviceNumber`

v4l2loopback device number for the relay output (`/dev/videoN`).

Must be fixed so application camera permission grants, which are keyed to the PipeWire node name (derived from the sysfs device path), survive reboots. Choose a number above the IPU6 raw node range (typically 3-34) and any other v4l2loopback devices on the system.

**Type:** `signed integer`

**Default:**

```nix
50
```

**Declared in:** [nixos/modules/hardware/video/webcam/ipu6.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/webcam/ipu6.nix)
