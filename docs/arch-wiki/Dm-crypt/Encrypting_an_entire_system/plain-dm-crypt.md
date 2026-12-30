---
title: "dm-crypt/Encrypting an entire system: Plain dm-crypt"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dm-crypt/Encrypting_an_entire_system#Plain_dm-crypt"
license: "GFDL-1.3-or-later"
aliases: ["Full disk encryption"]
categories: ["Data-at-rest encryption", "Installation process"]
revision: 886861
updated: "2026-10-04"
part_of: "Dm-crypt/Encrypting_an_entire_system.md"
---

# dm-crypt/Encrypting an entire system: Plain dm-crypt

Contrary to LUKS, dm-crypt *plain* mode does not require a header on the encrypted device: this scenario exploits this feature to set up a system on an unpartitioned, encrypted disk that will be indistinguishable from a disk filled with random data, which could allow [deniable encryption](https://en.wikipedia.org/wiki/Deniable_encryption). See also [wikipedia:Disk encryption#Full disk encryption](https://en.wikipedia.org/wiki/Disk_encryption#Full_disk_encryption).

Note that if full disk encryption is not required, the methods using LUKS described in the sections above are better options for both system encryption and encrypted partitions. [LUKS features](../Device_encryption.md#cryptsetup-actions-specific-for-luks) like key management with multiple passphrases/key-files, master key backups or re-encrypting a device in-place are unavailable with *plain* mode.

*Plain* dm-crypt encryption can be more resilient to damage than LUKS, because it does not rely on an encryption master-key which can be a single-point of failure if damaged or forcefully destroyed. However, using *plain* mode also requires more manual configuration of encryption options to achieve the same cryptographic strength. See also [Data-at-rest encryption#Cryptographic metadata](../../Data-at-rest_encryption.md#cryptographic-metadata). Using *plain* mode could also be considered if concerned with the problems explained in [dm-crypt/Specialties#Discard/TRIM support for solid state drives (SSD)](../Specialties.md#discardtrim-support-for-solid-state-drives-ssd).

> **Tip:** If headerless encryption is your goal but you are unsure about the lack of key-derivation with *plain* mode, then two alternatives are:
> - [dm-crypt LUKS mode with a detached header](../Specialties.md#encrypted-system-using-a-detached-luks-header) by using the *cryptsetup* `--header` option. It cannot be used with the standard *encrypt* hook, but the hook may be modified.
> - [tcplay](../../Tcplay.md) which offers headerless encryption but with the PBKDF2 function.

The scenario uses two USB sticks:

- one for the boot device, which also allows storing the options required to open/unlock the plain encrypted device in the boot loader configuration, since typing them on each boot would be error prone;
- another for the encryption key file, assuming it stored as raw bits so that to the eyes of an unaware attacker who might get the usbkey the encryption key will appear as random data instead of being visible as a normal file. See also [Wikipedia:Security through obscurity](https://en.wikipedia.org/wiki/Security_through_obscurity), follow [dm-crypt/Device encryption#Keyfiles](../Device_encryption.md#keyfiles) to prepare the keyfile.

The disk layout is:

```
+----------------------+----------------------+----------------------+ +----------------+ +----------------+
| Logical volume 1     | Logical volume 2     | Logical volume 3     | | Boot device    | | Encryption key |
|                      |                      |                      | |                | | file storage   |
| /                    | [SWAP]               | /home                | | /boot          | | (unpartitioned |
|                      |                      |                      | |                | | in example)    |
| /dev/MyVolGroup/root | /dev/MyVolGroup/swap | /dev/MyVolGroup/home | | /dev/sdb1      | | /dev/sdc       |
|----------------------+----------------------+----------------------| |----------------| |----------------|
| disk drive /dev/sda encrypted using plain mode and LVM             | | USB stick 1    | | USB stick 2    |
+--------------------------------------------------------------------+ +----------------+ +----------------+
```

> **Tip:**
> - It is also possible to use a single USB key physical device:
>   - By putting the key on another partition (/dev/sdb2) of the USB storage device (/dev/sdb).
>   - By copying the keyfile to the initramfs directly. An example keyfile `/etc/cryptsetup-keys.d/root.key` gets copied to the initramfs image by setting `FILES=(/etc/cryptsetup-keys.d/root.key)` in `/etc/mkinitcpio.conf`. The way to instruct the `encrypt` hook to read the keyfile in the initramfs image is using `rootfs:` prefix before the filename, e.g. `cryptkey=rootfs:/etc/cryptsetup-keys.d/root.key`.
> - Another option is using a passphrase with good [entropy](../../Security/passwords.md#choosing-secure-passwords).

## Preparing the disk

It is vital that the mapped device is filled with random data. In particular this applies to the scenario use case we apply here.

See [dm-crypt/Drive preparation](../Drive_preparation.md) and [dm-crypt/Drive preparation#dm-crypt specific methods](../Drive_preparation.md#dm-crypt-specific-methods)

## Preparing the non-boot partitions

See [dm-crypt/Device encryption#Encryption options for plain mode](../Device_encryption.md#encryption-options-for-plain-mode) for details.

Using the device `/dev/sda`, with the aes-xts cipher with a 512 bit key size and using a keyfile we have the following options for this scenario:

```
# cryptsetup open --type plain --cipher=aes-xts-plain64 --offset=0 --key-file=/dev/sdc --key-size=512 --sector-size 4096 /dev/sda cryptlvm
```

Unlike encrypting with LUKS, the above command must be executed *in full* whenever the mapping needs to be re-established, so it is important to remember the cipher, and key file details.

We can now check a mapping entry has been made for `/dev/mapper/cryptlvm`:

```
# fdisk -l
```

> **Tip:**
> - A simpler alternative to using LVM, advocated in the cryptsetup FAQ for cases where LVM is not necessary, is to just create a file system on the entirety of the mapped dm-crypt device.
> - If a logical volume will be formatted with [ext4](../../Ext4.md), leave at least 256 MiB free space in the volume group to allow using [e2scrub(8)](https://man.archlinux.org/man/e2scrub.8). After creating the last volume with `-l 100%FREE`, this can be accomplished by reducing its size with `lvreduce -L -256M MyVolGroup/home`.

Next, we setup [LVM](../../LVM.md) logical volumes on the mapped device. See [Install Arch Linux on LVM](https://wiki.archlinux.org/title/Install_Arch_Linux_on_LVM) for further details:

```
# pvcreate /dev/mapper/cryptlvm
# vgcreate MyVolGroup /dev/mapper/cryptlvm
# lvcreate -L 32G MyVolGroup -n root
# lvcreate -L 4G MyVolGroup -n swap
# lvcreate -l 100%FREE MyVolGroup -n home
```

We format and mount them and activate swap. See [File systems#Create a file system](../../File_systems.md#create-a-file-system) for further details:

```
# mkfs.ext4 /dev/MyVolGroup/root
# mkfs.ext4 /dev/MyVolGroup/home
# mount /dev/MyVolGroup/root /mnt
# mount --mkdir /dev/MyVolGroup/home /mnt/home
# mkswap /dev/MyVolGroup/swap
# swapon /dev/MyVolGroup/swap
```

## Preparing the boot partition

The `/boot` partition can be a typical FAT32 formatted partition on a USB stick, if required. But if manual partitioning is needed, then a small 1 GiB partition is all that is required. Create the partition using a [partitioning tool](../../Partitioning.md#partitioning-tools) of your choice.

Create a [file system](../../File_systems.md) on the newly created partition intended for `/boot`:

> **Warning:** Only format the EFI system partition if you created it during the partitioning step. If there already was an EFI system partition on disk beforehand, reformatting it can destroy the boot loaders of other installed operating systems.

```
# mkfs.fat -F32 /dev/sdb1
# mount --mkdir /dev/sdb1 /mnt/boot
```

## Configuring mkinitcpio

Make sure the [lvm2](https://archlinux.org/packages/?name=lvm2) package is [installed](../../Help/Reading.md#installation-of-packages).

If using the default systemd-based initramfs, first configure the encrypted volume in [crypttab](../System_configuration.md#crypttab) making sure it has `x-initrd.attach` in the fourth (options) field:

`/etc/crypttab`
```
cryptlvm /dev/disk/by-id/disk-ID-of-sda /dev/disk/by-id/disk-ID-of-sdc x-initrd.attach,plain,cipher=aes-xts-plain64,sector-size=4096,offset=0
```

Add the `keyboard`, `sd-encrypt` and `lvm2` hooks to [mkinitcpio.conf](../../Mkinitcpio.md#configuration). If you use a non-US console keymap or a non-default console font, additionally add the `sd-vconsole` hook.

```
HOOKS=(base systemd autodetect microcode modconf kms keyboard sd-vconsole block sd-encrypt lvm2 filesystems fsck)
```

If using a busybox-based initramfs, add the `keyboard`, `encrypt` and `lvm2` hooks. If you use a non-US console keymap or a non-default console font, additionally add the `keymap` and `consolefont` hooks, respectively.

```
HOOKS=(base udev autodetect microcode modconf kms keyboard keymap consolefont block encrypt lvm2 filesystems fsck)
```

[Regenerate the initramfs](../../Mkinitcpio.md#image-creation-and-activation) after saving the changes. See [dm-crypt/System configuration#mkinitcpio](../System_configuration.md#mkinitcpio) for details and other hooks that you may need.

## Configuring the boot loader

If using a busybox-based initramfs (instead of the default systemd-based initramfs) the following [kernel parameters](../../Kernel_parameters.md) need to be set by the boot loader in order to boot the encrypted root partition:

> **Note:** `64` is the number of bytes in 512 bits.

```
cryptdevice=/dev/disk/by-id/disk-ID-of-sda:cryptlvm:sector-size=4096 cryptkey=/dev/disk/by-id/disk-ID-of-sdc:0:64 crypto=:aes-xts-plain64:512:0:
```

The `disk-ID-of-disk` refers to the id of the referenced disk. See [Persistent block device naming](../../Persistent_block_device_naming.md) for details.

See [dm-crypt/System configuration#Kernel parameters](../System_configuration.md#kernel-parameters) for details and other parameters that you may need.

> **Tip:** If using [GRUB](../../GRUB.md), you can install it on the same USB as the `/boot` partition.
>
> For BIOS:
> ```
> # grub-install --target=i386-pc --recheck /dev/sdb
> ```
>
> For UEFI:
> ```
> # grub-install --target=x86_64-efi --efi-directory=/boot --removable
> ```

## Post-installation

You may wish to remove the USB sticks after booting. Since the `/boot` partition is not usually needed, the `noauto` option can be added to the relevant line in `/etc/fstab`:

`/etc/fstab`
```
# /dev/sdb1
UUID=XXXX-XXXX /boot vfat noauto,rw,noatime 0 2
```

However, when an update to anything used in the initramfs, or a kernel, or the boot loader is required; the `/boot` partition must be present and mounted. As the entry in `fstab` already exists, it can be mounted simply with:

```
# mount /boot
```
