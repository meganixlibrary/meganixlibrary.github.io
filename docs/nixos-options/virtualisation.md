---
title: "virtualisation"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation"
license: "MIT"
options: 24
---

# virtualisation

More options under `virtualisation` are on their own pages: see [the list](index/specialisation-zramSwap.md#options-under-virtualisation).

## `virtualisation.additionalPaths`

A list of paths whose closure should be made available to the VM.

When the Nix store is mounted from the host, the closure is registered in the Nix database in the VM. All other paths in the host Nix store appear in the guest Nix store as well, but are considered garbage (because they are not registered in the Nix database of the guest).

When [`virtualisation.useNixStoreImage`](#virtualisationusenixstoreimage) is set, the closure is copied to the Nix store image.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.bios`

An alternate BIOS (such as `qboot`) with which to start the VM. Should contain a file named `bios.bin`. If `null`, QEMU's builtin SeaBIOS will be used.

**Type:** `null or package`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.bootLoaderDevice`

The path (inside th VM) to the device to boot from when legacy booting.

**Type:** `absolute path`

**Default:**

```nix
/dev/disk/by-id/virtio-root
```

**Example:**

```nix
"/dev/disk/by-id/virtio-boot-loader-device"
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.bootPartition`

The path (inside the VM) to the device containing the EFI System Partition (ESP).

If you are *not* booting from a UEFI firmware, this value is, by default, `null`. The ESP is mounted to `boot.loader.efi.efiSysMountpoint`.

**Type:** `null or absolute path`

**Default:**

```nix
if cfg.useEFIBoot then "/dev/disk/by-label/ESP"
else if cfg.useBIOSBoot then "/dev/disk/by-label/BOOT"
else null
```

**Example:**

```nix
"/dev/disk/by-label/esp"
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.cores`

Specify the number of cores the guest is permitted to use. The number can be higher than the available cores on the host system.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.diskImage`

Path to the disk image containing the root filesystem. The image will be created on startup if it does not exist.

If null, a tmpfs will be used as the root filesystem and the VM's state will not be persistent.

**Type:** `null or string`

**Default:**

```nix
"./${config.system.name}.qcow2"
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.diskSize`

The disk size in MiB (1024×1024 bytes) of the virtual machine.

**Type:** `value "auto" (singular enum) or (positive integer, meaning >0)`

**Default:**

```nix
if virtualisation.diskSizeAutoSupported then "auto" else 1024
```

**Declared in:** [nixos/modules/virtualisation/disk-size-option.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/disk-size-option.nix)

## `virtualisation.graphics`

Whether to run QEMU with a graphics window, or in nographic mode. Serial console will be enabled on both settings, but this will change the preferred console.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.installBootLoader`

Install boot loader to target image.

This is best-effort and may break with unconventional partition setups. Use `virtualisation.useDefaultFilesystems` for a known-working configuration.

**Type:** `boolean`

**Default:**

```nix
"cfg.useBootLoader && cfg.useDefaultFilesystems"
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.memorySize`

The memory size of the virtual machine in MiB (1024×1024 bytes).

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1024
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.mountHostNixStore`

Mount the host Nix store via a virtual filesystem.

**Type:** `boolean`

**Default:**

```nix
!cfg.useNixStoreImage && !cfg.useBootLoader
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.resolution`

The resolution of the virtual machine display (relevant only if virtualised machine uses grub bootloader).

**Type:** `attribute set`

**Default:**

```nix
{
  x = 1024;
  y = 768;
}
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.restrictNetwork`

If this option is enabled, the guest will be isolated, i.e. it will not be able to contact the host and no guest IP packets will be routed over the host to the outside. This option does not affect any explicitly set forwarding rules.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.rootDevice`

The path (inside the VM) to the device containing the root filesystem.

**Type:** `null or absolute path`

**Default:**

```nix
/dev/disk/by-label/nixos
```

**Example:**

```nix
"/dev/disk/by-label/nixos"
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.useBIOSBoot`

If enabled for legacy MBR VMs, the VM image will have a separate boot partition mounted at /boot. useBIOSBoot is ignored if useEFIBoot == true.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.useBootLoader`

Use a boot loader to boot the system. This allows, among other things, testing the boot loader.

If disabled, the kernel and initrd are directly booted, forgoing any bootloader.

Check the documentation on [`virtualisation.directBoot.enable`](virtualisation/directBoot.md#virtualisationdirectbootenable) for details.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.useDefaultFilesystems`

If enabled, the boot disk of the virtual machine will be formatted and mounted with the default filesystems for testing. Swap devices and LUKS will be disabled.

If disabled, a root filesystem has to be specified and formatted (for example in the initial ramdisk).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.useEFIBoot`

If enabled, the virtual machine will provide a EFI boot manager. useEFIBoot is ignored if useBootLoader == false.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.useHostCerts`

If enabled, when `NIX_SSL_CERT_FILE` is set on the host, pass the CA certificates from the host to the VM.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.useNixStoreImage`

Build and use a disk image for the Nix store, instead of accessing the host's one.

For applications which do a lot of reads from the store, this can drastically improve performance, but at the cost of disk space and image build time.

The Nix store image is built just-in-time right before the VM is started. Because it does not produce another derivation, the image is not cached between invocations and never lands in the store or binary cache.

If you want a full disk image with a partition table and a root filesystem instead of only a store image, enable [`virtualisation.useBootLoader`](#virtualisationusebootloader) instead.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.vmVariant`

Machine configuration to be added for the vm script produced by `nixos-rebuild build-vm`.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/build-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/build-vm.nix)

## `virtualisation.vmVariantWithBootLoader`

Machine configuration to be added for the vm script produced by `nixos-rebuild build-vm-with-bootloader`.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/build-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/build-vm.nix)

## `virtualisation.writableStore`

If enabled, the Nix store in the VM is made writable by layering an overlay filesystem on top of the host's Nix store.

By default, this is enabled if you mount a host Nix store.

**Type:** `boolean`

**Default:**

```nix
cfg.mountHostNixStore
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)

## `virtualisation.writableStoreUseTmpfs`

Use a tmpfs for the writable store instead of writing to the VM's own filesystem.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/qemu-vm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/qemu-vm.nix)
