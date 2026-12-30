---
title: "dm-crypt/Encrypting an entire system: LVM on LUKS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dm-crypt/Encrypting_an_entire_system#LVM_on_LUKS"
license: "GFDL-1.3-or-later"
aliases: ["Full disk encryption"]
categories: ["Data-at-rest encryption", "Installation process"]
revision: 886861
updated: "2026-10-04"
part_of: "Dm-crypt/Encrypting_an_entire_system.md"
---

# dm-crypt/Encrypting an entire system: LVM on LUKS

The straightforward method is to set up [LVM](../../LVM.md) on top of the encrypted partition instead of the other way round. Technically the LVM is setup inside one big encrypted block device. Hence, the LVM is not visible until the block device is unlocked and the underlying volume structure is scanned and mounted during boot.

The disk layout in this example is:

```
+-----------------------------------------------------------------------+ +----------------+
| Logical volume 1      | Logical volume 2      | Logical volume 3      | | Boot partition |
|                       |                       |                       | |                |
| [SWAP]                | /                     | /home                 | | /boot          |
|                       |                       |                       | |                |
| /dev/MyVolGroup/swap  | /dev/MyVolGroup/root  | /dev/MyVolGroup/home  | |                |
|_ _ _ _ _ _ _ _ _ _ _ _|_ _ _ _ _ _ _ _ _ _ _ _|_ _ _ _ _ _ _ _ _ _ _ _| | (may be on     |
|                                                                       | | other device)  |
|                         LUKS encrypted partition                      | |                |
|                           /dev/sda1                                   | | /dev/sdb1      |
+-----------------------------------------------------------------------+ +----------------+
```

> **Note:** While using the `encrypt` hook this method does not allow you to span the logical volumes over multiple disks; either use the [sd-encrypt](../System_configuration.md#using-systemd-cryptsetup-generator) or see [dm-crypt/Specialties#Modifying the encrypt hook for multiple partitions](../Specialties.md#modifying-the-encrypt-hook-for-multiple-partitions).

> **Tip:** Two variants of this setup:
> - Instructions at [dm-crypt/Specialties#Encrypted system using a detached LUKS header](../Specialties.md#encrypted-system-using-a-detached-luks-header) use this setup with a detached LUKS header on a USB device to achieve a two factor authentication with it.
> - Instructions at [dm-crypt/Specialties#Encrypted /boot and a detached LUKS header on USB](../Specialties.md#encrypted-boot-and-a-detached-luks-header-on-usb) use this setup with a detached LUKS header, encrypted `/boot` partition, and encrypted keyfile all on a USB device.

## Preparing the disk

Prior to creating any partitions, you should inform yourself about the importance and methods to securely erase the disk, described in [dm-crypt/Drive preparation](../Drive_preparation.md).

> **Tip:** When using the [GRUB](../../GRUB.md) boot loader for BIOS booting from a [GPT](../../Partitioning.md#guid-partition-table) disk, create a [BIOS boot partition](../../GRUB/bios-systems.md#guid-partition-table-gpt-specific-instructions).

[Create a partition](https://wiki.archlinux.org/title/Installation_guide#Partition_the_disks) to be mounted at `/boot` with a size of 1 GiB or more.

> **Tip:** UEFI systems can use the [EFI system partition](../../EFI_system_partition.md) for `/boot`.

Create a partition which will later contain the encrypted container.

Create the LUKS encrypted container at the designated partition. Enter the chosen password twice.

```
# cryptsetup luksFormat /dev/sda1
```

For more information about the available cryptsetup options see the [LUKS encryption options](../Device_encryption.md#encryption-options-for-luks-mode) prior to above command.

Open the container:

```
# cryptsetup open /dev/sda1 cryptlvm
```

The decrypted container is now available at `/dev/mapper/cryptlvm`.

## Preparing the logical volumes

Create a physical volume on top of the opened LUKS container:

```
# pvcreate /dev/mapper/cryptlvm
```

Create a volume group (in this example named `MyVolGroup`, but it can be whatever you want) and add the previously created physical volume to it:

```
# vgcreate MyVolGroup /dev/mapper/cryptlvm
```

Create all your logical volumes on the volume group:

> **Tip:** If a logical volume will be formatted with [ext4](../../Ext4.md), leave at least 256 MiB free space in the volume group to allow using [e2scrub(8)](https://man.archlinux.org/man/e2scrub.8). After creating the last volume with `-l 100%FREE`, this can be accomplished by reducing its size with `lvreduce -L -256M MyVolGroup/home`.

```
# lvcreate -L 4G -n swap MyVolGroup
# lvcreate -L 32G -n root MyVolGroup
# lvcreate -l 100%FREE -n home MyVolGroup
```

[Format](../../File_systems.md#create-a-file-system) your file systems on each logical volume. For example, using [Ext4](../../Ext4.md) for the root and home volumes:

```
# mkfs.ext4 /dev/MyVolGroup/root
# mkfs.ext4 /dev/MyVolGroup/home
# mkswap /dev/MyVolGroup/swap
```

Mount your file systems:

```
# mount /dev/MyVolGroup/root /mnt
# mount --mkdir /dev/MyVolGroup/home /mnt/home
# swapon /dev/MyVolGroup/swap
```

## Preparing the boot partition

The boot loader loads the kernel, [initramfs](../../Arch_boot_process.md#initramfs), and its own configuration files from the `/boot` directory. Any file system on a disk that can be read by the boot loader is eligible.

Create a [file system](../../File_systems.md) on the partition intended for `/boot`. For an [EFI system partition](../../EFI_system_partition.md) on UEFI systems, execute the following command to format the newly created partition:

> **Warning:** Only format the EFI system partition if you created it during the partitioning step. If there already was an EFI system partition on disk beforehand, reformatting it can destroy the boot loaders of other installed operating systems.

```
# mkfs.fat -F32 /dev/sdb1
```

or for an ordinary boot partition on BIOS systems:

```
# mkfs.ext4 /dev/sdb1
```

Mount the partition to `/mnt/boot`:

```
# mount --mkdir /dev/sdb1 /mnt/boot
```

At this point resume the common [Installation guide#Installation](https://wiki.archlinux.org/title/Installation_guide#Installation) steps. Return to this page to customize the [Initramfs](https://wiki.archlinux.org/title/Installation_guide#Initramfs) and [Boot loader](https://wiki.archlinux.org/title/Installation_guide#Boot_loader) steps.

## Configuring mkinitcpio

Make sure the [lvm2](https://archlinux.org/packages/?name=lvm2) package is [installed](../../Help/Reading.md#installation-of-packages).

If using the default systemd-based initramfs, add the `keyboard`, `sd-encrypt` and `lvm2` hooks to [mkinitcpio.conf](../../Mkinitcpio.md#configuration). If you use a non-US console keymap or a non-default console font, additionally add the `sd-vconsole` hook.

```
HOOKS=(base systemd autodetect microcode modconf kms keyboard sd-vconsole block sd-encrypt lvm2 filesystems fsck)
```

If using a busybox-based initramfs, instead add the `keyboard`, `encrypt` and `lvm2` hooks. If you use a non-US console keymap or a non-default console font, additionally add the `keymap` and `consolefont` hooks, respectively.

```
HOOKS=(base udev autodetect microcode modconf kms keyboard keymap consolefont block encrypt lvm2 filesystems fsck)
```

[Regenerate the initramfs](../../Mkinitcpio.md#image-creation-and-activation) after saving the changes. See [dm-crypt/System configuration#mkinitcpio](../System_configuration.md#mkinitcpio) for details and other hooks that you may need.

## Configuring the boot loader

In order to unlock the encrypted root partition at boot, the following [kernel parameters](../../Kernel_parameters.md) need to be set by the boot loader:

```
rd.luks.name=device-UUID=cryptlvm root=/dev/MyVolGroup/root
```

If using the `encrypt` hook, the following needs to be set instead:

```
cryptdevice=UUID=device-UUID:cryptlvm root=/dev/MyVolGroup/root
```

The `device-UUID` refers to the UUID of the LUKS superblock, in this example it is the UUID of `/dev/sda1` e.g. `a144e931-7580-40bf-ae8c-6beff4c1ac45`. See [Persistent block device naming](../../Persistent_block_device_naming.md) for details.

If using [dracut](../../Dracut.md), these parameters are known to work:

```
rd.luks.uuid=device-UUID root=/dev/MyVolGroup/root
```

you may need a more extensive list of parameters, try:

```
rd.luks.uuid=luks-deviceUUID rd.lvm.lv=MyVolGroup/root  rd.lvm.lv=MyVolGroup/swap  root=/dev/mapper/MyVolGroup-root rootfstype=ext4 rootflags=rw,relatime
```

See [dm-crypt/System configuration#Kernel parameters](../System_configuration.md#kernel-parameters) for details.

> **Tip:** For systemd-based initramfs, instead of using `rd.luks` kernel parameters, encrypted devices can be specified in [crypttab](../System_configuration.md#crypttab) with the `x-initrd.attach` option. See [dm-crypt/System configuration#Using systemd-cryptsetup-generator](../System_configuration.md#using-systemd-cryptsetup-generator).
