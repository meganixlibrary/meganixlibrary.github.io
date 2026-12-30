---
title: "dm-crypt/Encrypting an entire system: LUKS on LVM"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dm-crypt/Encrypting_an_entire_system#LUKS_on_LVM"
license: "GFDL-1.3-or-later"
aliases: ["Full disk encryption"]
categories: ["Data-at-rest encryption", "Installation process"]
revision: 886861
updated: "2026-10-04"
part_of: "Dm-crypt/Encrypting_an_entire_system.md"
---

# dm-crypt/Encrypting an entire system: LUKS on LVM

To use encryption on top of [LVM](../../LVM.md), the LVM volumes are set up first and then used as the base for the encrypted partitions. This way, a mixture of encrypted and non-encrypted volumes/partitions is possible as well.

> **Tip:** Unlike [#LVM on LUKS](lvm-on-luks.md), this method allows normally spanning the logical volumes over multiple disks.

The following short example creates a LUKS on LVM setup and mixes in the use of a key-file for the /home partition and a temporary encrypted volume for swap. This is considered desirable from a security perspective, because no potentially sensitive temporary data survives the reboot, when the encryption is re-initialised. If you are experienced with LVM, you will be able to ignore/replace LVM and other specifics according to your plan.

If you want to span a logical volume over multiple disks that have already been set up, or expand the logical volume for `/home` (or any other volume), a procedure to do so is described in [dm-crypt/Specialties#Expanding LVM on multiple disks](../Specialties.md#expanding-lvm-on-multiple-disks). It is important to note that the LUKS encrypted container has to be resized as well.

> **This article or section needs expansion.** **Reason:** The intro of this scenario needs some adjustment now that a comparison has been added to [#Overview](overview.md). A suggested structure is to make it similar to the [#LUKS on a partition](luks-on-a-partition.md) intro. (Discuss in [Talk:Dm-crypt/Encrypting an entire system](https://wiki.archlinux.org/title/Talk:Dm-crypt/Encrypting_an_entire_system))

## Preparing the disk

Partitioning scheme:

```
+----------------+-------------------------------------------------------------------------------------------------+
| Boot partition | dm-crypt plain encrypted volume | LUKS encrypted volume         | LUKS encrypted volume         |
|                |                                 |                               |                               |
| /boot          | [SWAP]                          | /                             | /home                         |
|                |                                 |                               |                               |
|                | /dev/mapper/swap                | /dev/mapper/root              | /dev/mapper/home              |
|                |_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _|_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _|_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _|
|                | Logical volume 1                | Logical volume 2              | Logical volume 3              |
|                | /dev/MyVolGroup/cryptswap       | /dev/MyVolGroup/cryptroot     | /dev/MyVolGroup/crypthome     |
|                |_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _|_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _|_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _|
|                |                                                                                                 |
|   /dev/sda1    |                                   /dev/sda2                                                     |
+----------------+-------------------------------------------------------------------------------------------------+
```

Randomise `/dev/sda2` according to [dm-crypt/Drive preparation#dm-crypt wipe on an empty device or partition](../Drive_preparation.md#dm-crypt-wipe-on-an-empty-device-or-partition).

## Preparing the logical volumes

```
# pvcreate /dev/sda2
# vgcreate MyVolGroup /dev/sda2
# lvcreate -L 4G -n cryptswap MyVolGroup
# lvcreate -L 32G -n cryptroot MyVolGroup
# lvcreate -l 100%FREE -n crypthome MyVolGroup
```

```
# cryptsetup luksFormat /dev/MyVolGroup/cryptroot
# cryptsetup open /dev/MyVolGroup/cryptroot root
```

[Create a file system](../../File_systems.md#create-a-file-system) on unlocked LUKS device and mount it. For example, to create an [Ext4](../../Ext4.md) file system, run:

```
# mkfs.ext4 /dev/mapper/root
# mount /dev/mapper/root /mnt
```

More information about the encryption options can be found in [dm-crypt/Device encryption#Encryption options for LUKS mode](../Device_encryption.md#encryption-options-for-luks-mode). Note that `/home` will be encrypted in [#Encrypting logical volume /home](luks-on-lvm.md#encrypting-logical-volume-home).

> **Tip:** If you ever have to access the encrypted root from the Arch-ISO, the above `open` action will allow you to after the [LVM shows up](../../LVM.md#logical-volumes-do-not-show-up).

## Preparing the boot partition

Create a [file system](../../File_systems.md) on the partition intended for `/boot`. For an [EFI system partition](../../EFI_system_partition.md) on UEFI systems, execute the following command to format the newly created partition:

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
rd.luks.name=device-UUID=root root=/dev/mapper/root
```

If using the `encrypt` hook, the following need to be set instead:

```
cryptdevice=UUID=device-UUID:root root=/dev/mapper/root
```

The `device-UUID` refers to the UUID of the LUKS superblock, in this example it is the UUID of `/dev/MyVolGroup/cryptroot` e.g. `a144e931-7580-40bf-ae8c-6beff4c1ac45`. See [Persistent block device naming](../../Persistent_block_device_naming.md) for details.

See [dm-crypt/System configuration#Kernel parameters](../System_configuration.md#kernel-parameters) for details.

> **Tip:** For systemd-based initramfs, instead of using `rd.luks` kernel parameters, encrypted devices can be specified in [crypttab](../System_configuration.md#crypttab) with the `x-initrd.attach` option. See [dm-crypt/System configuration#Using systemd-cryptsetup-generator](../System_configuration.md#using-systemd-cryptsetup-generator).

## Configuring fstab and crypttab

Both [crypttab](../System_configuration.md#crypttab) and [fstab](../../Fstab.md) entries are required to both unlock the device and mount the file systems, respectively. The following lines will re-encrypt the swap volume on each reboot:

`/etc/crypttab`
```
swap	/dev/MyVolGroup/cryptswap	/dev/urandom	swap,cipher=aes-xts-plain64,size=256,sector-size=4096
```

`/etc/fstab`
```
/dev/mapper/root                          /     ext4   defaults  0 1
UUID=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx /boot ext4   defaults  0 2
/dev/mapper/swap                          none  swap   defaults  0 0
```

## Encrypting logical volume /home

Since this scenario uses LVM as the primary and dm-crypt as secondary mapper, each encrypted logical volume requires its own encryption. Yet, unlike the temporary file systems configured with volatile encryption above, the logical volume for `/home` should of course be persistent. The following assumes you have rebooted into the installed system, otherwise you have to adjust paths. To save on entering a second passphrase at boot, a [keyfile](../Device_encryption.md#keyfiles) is created:

```
# dd bs=512 count=4 if=/dev/random iflag=fullblock | install -m 0600 /dev/stdin /etc/cryptsetup-keys.d/home.key
```

The logical volume is encrypted with it:

```
# cryptsetup luksFormat -v /dev/MyVolGroup/crypthome /etc/cryptsetup-keys.d/home.key
# cryptsetup -d /etc/cryptsetup-keys.d/home.key open /dev/MyVolGroup/crypthome home
```

[Create a file system](../../File_systems.md#create-a-file-system) on unlocked LUKS device and mount it. For example, to create an [Ext4](../../Ext4.md) file system, run:

```
# mkfs.ext4 /dev/mapper/home
# mount /dev/mapper/home /home
```

The encrypted mount is configured in both [crypttab](../System_configuration.md#crypttab) and [fstab](../../Fstab.md):

`/etc/crypttab`
```
home	/dev/MyVolGroup/crypthome   none
```

`/etc/fstab`
```
/dev/mapper/home        /home   ext4        defaults        0       2
```
