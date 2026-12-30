---
title: "virtualisation.emptyDiskImages"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.emptyDiskImages"
license: "MIT"
options: 6
---

# virtualisation.emptyDiskImages

## `virtualisation.emptyDiskImages`

Additional disk images to provide to the VM. The value is a list of size in MiB (1024×1024 bytes) of each disk. These disks are writeable by the VM.

**Type:** `list of ((submodule) or (positive integer, meaning >0) convertible to it)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.emptyDiskImages.*.driveConfig`

Drive configuration to pass to [`virtualisation.qemu.drives`](qemu.md#virtualisationqemudrives)

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.emptyDiskImages.*.driveConfig.deviceExtraOpts`

Extra options passed to device flag.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.emptyDiskImages.*.driveConfig.driveExtraOpts`

Extra options passed to drive flag.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.emptyDiskImages.*.driveConfig.name`

A name for the drive. Must be unique in the drives list. Not passed to qemu.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.emptyDiskImages.*.size`

The size of the disk in MiB

**Type:** `positive integer, meaning >0`

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)
