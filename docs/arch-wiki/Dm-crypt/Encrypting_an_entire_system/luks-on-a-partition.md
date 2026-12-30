---
title: "dm-crypt/Encrypting an entire system: LUKS on a partition"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dm-crypt/Encrypting_an_entire_system#LUKS_on_a_partition"
license: "GFDL-1.3-or-later"
aliases: ["Full disk encryption"]
categories: ["Data-at-rest encryption", "Installation process"]
revision: 886861
updated: "2026-10-04"
part_of: "Dm-crypt/Encrypting_an_entire_system.md"
---

# dm-crypt/Encrypting an entire system: LUKS on a partition

This example covers a full system encryption with *dm-crypt* + LUKS in a simple partition layout:

```
+-----------------------+------------------------+-----------------------+
| Boot partition        | LUKS encrypted root    | Optional free space   |
|                       | partition              | for additional        |
|                       |                        | partitions to be set  |
| /boot                 | /                      | up later              |
|                       |                        |                       |
|                       | /dev/mapper/root       |                       |
|                       |------------------------|                       |
| /dev/sda1             | /dev/sda2              |                       |
+-----------------------+------------------------+-----------------------+
```

The first steps can be performed directly after booting the Arch Linux install image.

## Preparing the disk

Prior to creating any partitions, you should inform yourself about the importance and methods to securely erase the disk, described in [dm-crypt/Drive preparation](../Drive_preparation.md).

Then create the needed partitions, at least one for `/` (e.g. `/dev/sda2`) and `/boot` (`/dev/sda1`). See [Partitioning](../../Partitioning.md).

## Preparing non-boot partitions

This and the next section replace the instructions of [Installation guide#Format the partitions](https://wiki.archlinux.org/title/Installation_guide#Format_the_partitions).

The following commands create and mount the encrypted root partition. They correspond to the procedure described in detail in [dm-crypt/Device encryption#Encrypting devices with LUKS mode](../Device_encryption.md#encrypting-devices-with-luks-mode). If you want to use particular non-default encryption options (e.g. cipher, key length, sector size), see the [encryption options](../Device_encryption.md#encryption-options-for-luks-mode) before executing the first command.

```
# cryptsetup -v luksFormat /dev/sda2
# cryptsetup open /dev/sda2 root
```

[Create a file system](../../File_systems.md#create-a-file-system) on unlocked LUKS device. For example, to create an [Ext4](../../Ext4.md) file system, run:

```
# mkfs.ext4 /dev/mapper/root
```

Mount the root volume to `/mnt`:

```
# mount /dev/mapper/root /mnt
```

Check the mapping works as intended:

```
# umount /mnt
# cryptsetup close root
# cryptsetup open /dev/sda2 root
# mount /dev/mapper/root /mnt
```

If you created separate partitions (e.g. `/home`), these steps have to be adapted and repeated for all of them, *except* for `/boot`. See [dm-crypt/Encrypting a non-root file system#Automated unlocking and mounting](../Encrypting_a_non-root_file_system.md#automated-unlocking-and-mounting) on how to handle additional partitions at boot.

Note that each block device requires its own passphrase. This may be inconvenient, because it results in a separate passphrase to be input during boot. An alternative is to use a keyfile stored in the root partition to unlock the separate partition via `crypttab`. See [dm-crypt/Device encryption#Using LUKS to format partitions with a keyfile](../Device_encryption.md#using-luks-to-format-partitions-with-a-keyfile) for instructions.

## Preparing the boot partition

What you do have to setup is a non-encrypted `/boot` partition, which is needed for an encrypted root. For an [EFI system partition](../../EFI_system_partition.md) on UEFI systems, execute the following command to format the newly created partition:

> **Warning:** Only format the EFI system partition if you created it during the partitioning step. If there already was an EFI system partition on disk beforehand, reformatting it can destroy the boot loaders of other installed operating systems.

```
# mkfs.fat -F32 /dev/sda1
```

or for an ordinary boot partition on BIOS systems:

```
# mkfs.ext4 /dev/sda1
```

Afterwards create the directory for the mountpoint and mount the partition:

```
# mount --mkdir /dev/sda1 /mnt/boot
```

## Mounting the devices

At the step [Installation guide#Mount the file systems](https://wiki.archlinux.org/title/Installation_guide#Mount_the_file_systems), you should mount the `/dev/mapper/*` devices (the contents of LUKS), not the actual partitions. Of course, the partition for `/boot`, which is not encrypted, should still be mounted directly. During installation, it should be mounted to `/mnt/boot` (assuming the device for the root file system is mounted to `/mnt` during installation).

## Configuring mkinitcpio

Before following [Installation guide#Initramfs](https://wiki.archlinux.org/title/Installation_guide#Initramfs) you must do the following to your new system:

If using the default [systemd-based initramfs](../../Mkinitcpio.md), add the `keyboard` and `sd-encrypt` hooks to [mkinitcpio.conf](../../Mkinitcpio.md#configuration). If you use a non-US console keymap or a non-default console font, additionally add the `sd-vconsole` hook.

```
HOOKS=(base systemd autodetect microcode modconf kms keyboard sd-vconsole block sd-encrypt filesystems fsck)
```

If using a busybox-based initramfs, add the `keyboard` and `encrypt` hooks. If you use a non-US console keymap or a non-default console font, additionally add the `keymap` and `consolefont` hooks, respectively.

```
HOOKS=(base udev autodetect microcode modconf kms keyboard keymap consolefont block encrypt filesystems fsck)
```

[Regenerate the initramfs](../../Mkinitcpio.md#image-creation-and-activation) after saving the changes. See [dm-crypt/System configuration#mkinitcpio](../System_configuration.md#mkinitcpio) for details and other hooks that you may need.

## Configuring the boot loader

In order to unlock the encrypted root partition at boot, the following [kernel parameters](../../Kernel_parameters.md) need to be set by the boot loader:

```
rd.luks.name=device-UUID=root root=/dev/mapper/root
```

If using the `encrypt` hook, the following need to be set instead:

```
cryptdevice=UUID=device-UUID:root root=/dev/mapper/root
```

The `device-UUID` refers to the UUID of the LUKS superblock. See [Persistent block device naming](../../Persistent_block_device_naming.md) for details.

Also see [dm-crypt/System configuration#Kernel parameters](../System_configuration.md#kernel-parameters) for more details.

> **Tip:**
> - If the root partition is on the same disk as the `/boot` partition and your UEFI boot loader supports [GPT partition automounting](../../Systemd.md#gpt-partition-automounting), you can configure the [partition type GUID](https://en.wikipedia.org/wiki/GUID_Partition_Table#Partition_type_GUIDs) (type should be "Root partition", not "LUKS partition") and rely on [systemd-gpt-auto-generator(8)](https://man.archlinux.org/man/systemd-gpt-auto-generator.8) instead of using the kernel parameters.
> - For systemd-based initramfs, instead of using `rd.luks` kernel parameters, encrypted devices can be specified in [crypttab](../System_configuration.md#crypttab) with the `x-initrd.attach` option. See [dm-crypt/System configuration#Using systemd-cryptsetup-generator](../System_configuration.md#using-systemd-cryptsetup-generator).
