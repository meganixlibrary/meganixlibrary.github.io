---
title: "hardware.deviceTree"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.deviceTree"
license: "MIT"
options: 13
---

# hardware.deviceTree

## `hardware.deviceTree.enable`

Build device tree files. These are used to describe the non-discoverable hardware of a system.

**Type:** `boolean`

**Default:**

```nix
config.boot.kernelPackages.kernel.buildDTBs
```

**Declared in:** [nixos/modules/hardware/device-tree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/device-tree.nix)

## `hardware.deviceTree.dtbSource`

Path to dtb directory that overlays and other processing will be applied to. Uses device trees bundled with the Linux kernel by default.

**Type:** `absolute path`

**Default:**

```nix
${cfg.kernelPackage}/dtbs
```

**Declared in:** [nixos/modules/hardware/device-tree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/device-tree.nix)

## `hardware.deviceTree.dtboBuildExtraIncludePaths`

Additional include paths that will be passed to the preprocessor when creating the final .dts to compile into .dtbo

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  ./my_custom_include_dir_1
  ./custom_include_dir_2
]
```

**Declared in:** [nixos/modules/hardware/device-tree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/device-tree.nix)

## `hardware.deviceTree.dtboBuildExtraPreprocessorFlags`

Additional flags to pass to the preprocessor during dtbo compilations

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "-DMY_DTB_DEFINE" ]
```

**Declared in:** [nixos/modules/hardware/device-tree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/device-tree.nix)

## `hardware.deviceTree.filter`

Only include .dtb files matching glob expression.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"*rpi*.dtb"
```

**Declared in:** [nixos/modules/hardware/device-tree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/device-tree.nix)

## `hardware.deviceTree.kernelPackage`

Kernel package where device tree include directory is from. Also used as default source of dtb package to apply overlays to

**Type:** `absolute path`

**Default:**

```nix
config.boot.kernelPackages.kernel
```

**Example:**

```nix
pkgs.linux_latest
```

**Declared in:** [nixos/modules/hardware/device-tree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/device-tree.nix)

## `hardware.deviceTree.name`

The name of an explicit dtb to be loaded, relative to the dtb base. Useful in extlinux scenarios if the bootloader doesn't pick the right .dtb file from FDTDIR.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"some-dtb.dtb"
```

**Declared in:** [nixos/modules/hardware/device-tree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/device-tree.nix)

## `hardware.deviceTree.overlays`

List of overlays to apply to base device-tree (.dtb) files.

**Type:** `list of ((submodule) or absolute path convertible to it)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  { name = "pps"; dtsFile = ./dts/pps.dts; }
  { name = "spi";
    dtsText = "...";
  }
  { name = "precompiled"; dtboFile = ./dtbos/example.dtbo; }
]
```

**Declared in:** [nixos/modules/hardware/device-tree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/device-tree.nix)

## `hardware.deviceTree.overlays.*.dtboFile`

Path to .dtbo compiled overlay file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/hardware/device-tree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/device-tree.nix)

## `hardware.deviceTree.overlays.*.dtsFile`

Path to .dts overlay file, overlay is applied to each .dtb file matching "compatible" of the overlay.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
./dts/overlays.dts
```

**Declared in:** [nixos/modules/hardware/device-tree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/device-tree.nix)

## `hardware.deviceTree.overlays.*.dtsText`

Literal DTS contents, overlay is applied to each .dtb file matching "compatible" of the overlay.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
''
  /dts-v1/;
  /plugin/;
  / {
          compatible = "raspberrypi";
  };
  &{/soc} {
          pps {
                  compatible = "pps-gpio";
                  status = "okay";
          };
  };
''
```

**Declared in:** [nixos/modules/hardware/device-tree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/device-tree.nix)

## `hardware.deviceTree.overlays.*.filter`

Only apply to .dtb files matching glob expression.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"*rpi*.dtb"
```

**Declared in:** [nixos/modules/hardware/device-tree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/device-tree.nix)

## `hardware.deviceTree.overlays.*.name`

Name of this overlay

**Type:** `string`

**Declared in:** [nixos/modules/hardware/device-tree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/device-tree.nix)
