---
title: "hardware"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware"
license: "MIT"
options: 6
---

# hardware

More options under `hardware` are on their own pages: see [the list](index/_module-security.md#options-under-hardware).

## `hardware.enableAllFirmware`

Whether to enable all firmware, including [unfree packages that must be explictly allowed](https://nixos.org/manual/nixpkgs/unstable/#sec-allow-unfree).

Alternatively, use the [`hardware.enableRedistributableFirmware`](#hardwareenableredistributablefirmware) option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/all-firmware.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/all-firmware.nix)

## `hardware.enableAllHardware`

Whether to enable Enable support for most hardware.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/all-hardware.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/all-hardware.nix)

## `hardware.enableRedistributableFirmware`

Whether to enable firmware with a license allowing redistribution.

**Type:** `boolean`

**Default:**

```nix
config.hardware.enableAllFirmware
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/all-firmware.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/all-firmware.nix)

## `hardware.firmware`

List of packages containing firmware files. Such files will be loaded automatically if the kernel asks for them (i.e., when it has detected specific hardware that requires firmware to function). If multiple packages contain firmware files with the same name, the first package in the list takes precedence. Note that you must rebuild your system if you add files to any of these directories.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/udev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/udev.nix)

## `hardware.firmwareCompression`

Whether to compress firmware files. Defaults depend on the kernel version. For kernels older than 5.3, firmware files are not compressed. For kernels 5.3 and newer, firmware files are compressed with xz. For kernels 5.19 and newer, firmware files are compressed with zstd.

**Type:** `one of "xz", "zstd", "none"`

**Default:**

```nix
"auto"
```

**Declared in:** [nixos/modules/services/hardware/udev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/udev.nix)

## `hardware.wirelessRegulatoryDatabase`

Whether to enable loading the wireless regulatory database at boot.

**Type:** `boolean`

**Default:**

Enabled if proprietary firmware is allowed via `enableRedistributableFirmware` or `enableAllFirmware`.

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/all-firmware.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/all-firmware.nix)
