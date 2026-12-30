---
title: "Clover"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Clover"
license: "GFDL-1.3-or-later"
categories: ["Boot loaders"]
revision: 847219
updated: "2025-09-22"
---

# Clover

**Related articles**

- [Arch boot process](Arch_boot_process.md)
- [Unified Extensible Firmware Interface](Unified_Extensible_Firmware_Interface.md)
- [EFI boot stub](EFI_boot_stub.md)

[Clover EFI](https://github.com/CloverHackyColor/CloverBootloader) is a [boot loader](Arch_boot_process.md#boot-loader) developed to boot macOS ([Hackintoshes](https://en.wikipedia.org/wiki/en:Hackintosh)), Windows and Linux in legacy or UEFI mode.

The main advantages of Clover are:

- Emulate UEFI on legacy BIOS systems
- Boot Linux kernels with [EFI boot stub](EFI_boot_stub.md) support
- Supports native resolution GUI on wide screens people commonly use today
- Easy to use
- Easily customizable

## Supported file systems

Clover inherits the support for the file systems [from the firmware](Arch_boot_process.md#uefi) (i.e. at least FAT12, FAT16 and FAT32). Additionally it loads any [UEFI drivers](Unified_Extensible_Firmware_Interface.md#uefi-drivers) placed in the `drivers` subdirectory of its own installation directory on the ESP (i.e. `esp/EFI/clover/drivers/`)[\[1\]](https://github.com/CloverHackyColor/CloverBootloader/blob/master/FileSystems/HFSPlus/ReadMe.md).

Clover also ships with multiple [EFI file system drivers](https://github.com/CloverHackyColor/CloverBootloader/tree/master/FileSystems).

## Installation

As Clover emulates a UEFI environment on BIOS systems, the steps for each type of system are similar.

### UEFI Systems

Mount [EFI system partition](EFI_system_partition.md) to `/boot`. This is the preferred method when directly booting an [EFI boot stub](EFI_boot_stub.md) kernel from UEFI.

Generate initial ramdisk environment with [mkinitcpio](Mkinitcpio.md)

Download Clover Bootable ISO from [here](https://github.com/CloverHackyColor/CloverBootloader/releases).

Extract the archive `Clover-*-X64.iso.7z` and find the `Clover-*-X64.iso` file, mount it to a directory like `/mnt/iso`. It should be noted all file/folder names will be displayed in lower case in Linux, which is different from Windows and Mac OS.

Copy the whole `/mnt/iso/efi` folder to your [EFI system partition](EFI_system_partition.md). The tree for `/boot` should look likes the following

```
/boot/EFI
/boot/EFI/BOOT
/boot/EFI/CLOVER
/boot/initramfs-linux-fallback.img
/boot/initramfs-linux.img
/boot/vmlinuz-linux
```

### BIOS Systems

> **Note:** Even though this is Legacy BIOS, the [UEFI/GPT](Partitioning.md#uefigpt-layout-example) partitioning layout is required. The only difference is the "Legacy BIOS bootable" flag needs to be set on the [EFI system partition](EFI_system_partition.md).

Download the [Clover Bootable ISO](https://github.com/CloverHackyColor/CloverBootloader/releases).

Extract the archive `Clover-*-X64.iso.7z` and find the `Clover-*-X64.iso` file, mount it to directory like `/mnt/iso`.

The Clover code must be merged now with current Master and *P*artition *B*oot *R*ecords. Example with block device `/dev/sda` and ESP on 1st partition `/dev/sda1`, change if necessary:

```
# dd if=/dev/sda1 of=/tmp/original_PBR bs=512 count=1 conv=notrunc
# cp /mnt/iso/usr/standalone/i386/boot1f32 /tmp/new_PBR
# dd if=/tmp/original_PBR of=/tmp/new_PBR skip=3 seek=3 bs=1 count=87 conv=notrunc
# dd if=/tmp/new_PBR of=/dev/sda1 bs=512 count=1 conv=notrunc
# dd if=/mnt/iso/usr/standalone/i386/boot0ss of=/dev/sda bs=440 count=1 conv=notrunc
```

Mount the [EFI system partition](EFI_system_partition.md) to `/boot`.

Copy the whole `/mnt/iso/efi` folder to your [EFI system partition](EFI_system_partition.md).

Copy the legacy [boot loader](Arch_boot_process.md#boot-loader) to the [EFI system partition](EFI_system_partition.md):

```
# cp /mnt/iso/usr/standalone/i386/x64/boot6 /boot/boot
```

## Configuration

Configuration is done through an XML file `config.plist` under path `EFI/CLOVER` from the [EFI system partition](EFI_system_partition.md).

For the meaning of each key, please reference [their wiki for custom entries](https://sourceforge.net/p/cloverefiboot/wiki/GUI/#custom-entries). The key `Volume` should be the [PARTUUID](Persistent_block_device_naming.md#by-partuuid) of the EFI system partition and must be in uppercase. The minimal initramfs `initramfs-linux.img` in `Arguments`and the Linux kernel executable `vmlinuz-linux` in `Path` are relative to the EFI system partition. Backslashes should be used in accordance with EFI standards. For other arguments in `Arguments`, please reference [EFI boot stub](EFI_boot_stub.md) and [Kernel parameters#Parameter list](Kernel_parameters.md#parameter-list).

In this example, the initramfs and kernel files are placed at the root of the EFI system partition, at the same level as the `efi` directory. The EFI system partition is mounted at `/boot`

`/boot/EFI/CLOVER/config.plist`
```
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "https://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>GUI</key>
  <dict>
    <key>Custom</key>
    <dict>
      <key>Entries</key>
      <array>
        <dict>
          <key>Arguments</key>
          <string>initrd=\initramfs-linux.img root=PARTUUID=d5d0fceb-c58e-c745-a7ff-f2f1b2824e66 rw add_efi_memmap</string>
          <key>Path</key>
          <string>\vmlinuz-linux</string>
          <key>Title</key>
          <string>Arch Linux</string>
          <key>Type</key>
          <string>Linux</string>
          <key>Volume</key>
          <string>33BA6C23-4772-294D-9053-72A49FCAEF39</string>
          <key>VolumeType</key>
          <string>Internal</string>
        </dict>
        <dict>
          <key>Arguments</key>
          <string>initrd=\initramfs-linux-fallback.img root=PARTUUID=d5d0fceb-c58e-c745-a7ff-f2f1b2824e66 rw debug add_efi_memmap</string>
          <key>Path</key>
          <string>\vmlinuz-linux</string>
          <key>Title</key>
          <string>Arch Linux Rescue Mode</string>
          <key>Type</key>
          <string>Linux</string>
          <key>Volume</key>
          <string>33BA6C23-4772-294D-9053-72A49FCAEF39</string>
          <key>VolumeType</key>
          <string>Internal</string>
        </dict>
      </array>
    </dict>
  </dict>
</dict>
</plist>
```

### chainload systemd-boot

If you need a [boot loader](Arch_boot_process.md#boot-loader) for BIOS systems that follows [The Boot Loader Specification](https://uapi-group.org/specifications/specs/boot_loader_specification/), then systemd-boot can be pressed into service on BIOS systems. This is the configuration file needed make Clover chainload systemd-boot.

`/boot/EFI/CLOVER/config.plist`
```
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "https://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>Boot</key>
	<dict>
		<key>DefaultVolume</key>
		<string>EFI</string>
		<key>DefaultLoader</key>
		<string>\EFI\systemd\systemd-bootx64.efi</string>
		<key>Fast</key>
		<true/>
	</dict>
	<key>GUI</key>
	<dict>
		<key>Custom</key>
		<dict>
			<key>Entries</key>
			<array>
				<dict>
					<key>Hidden</key>
					<false/>
					<key>Disabled</key>
					<false/>
					<key>Image</key>
					<string>os_arch</string>
					<key>Volume</key>
					<string>EFI</string>
					<key>Path</key>
					<string>\EFI\systemd\systemd-bootx64.efi</string>
					<key>Title</key>
					<string>Arch Linux</string>
					<key>Type</key>
					<string>Linux</string>
				</dict>
			</array>
		</dict>
	</dict>
</dict>
</plist>
```

## See also

- [Project homepage](https://github.com/CloverHackyColor/CloverBootloader/)
- [Clover Wiki](https://sourceforge.net/p/cloverefiboot/wiki/Home/)
