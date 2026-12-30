---
title: "dm-crypt/Encrypting an entire system: Encrypted boot partition (GRUB)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dm-crypt/Encrypting_an_entire_system#Encrypted_boot_partition_(GRUB)"
license: "GFDL-1.3-or-later"
aliases: ["Full disk encryption"]
categories: ["Data-at-rest encryption", "Installation process"]
revision: 886861
updated: "2026-10-04"
part_of: "Dm-crypt/Encrypting_an_entire_system.md"
---

# dm-crypt/Encrypting an entire system: Encrypted boot partition (GRUB)

This setup utilizes the same partition layout and configuration as the previous [#LVM on LUKS](lvm-on-luks.md) section, with the difference that the [GRUB](../../GRUB.md) boot loader is used since it is capable of booting from an LVM logical volume and a LUKS-encrypted `/boot`. See also [GRUB#Encrypted /boot](../../GRUB/configuration.md#encrypted-boot).

The disk layout in this example is:

```
+---------------------+----------------------+----------------------+----------------------+----------------------+
| BIOS boot partition | EFI system partition | Logical volume 1     | Logical volume 2     | Logical volume 3     |
|                     |                      |                      |                      |                      |
|                     | /efi                 | /                    | [SWAP]               | /home                |
|                     |                      |                      |                      |                      |
|                     |                      | /dev/MyVolGroup/root | /dev/MyVolGroup/swap | /dev/MyVolGroup/home |
| /dev/sda1           | /dev/sda2            |----------------------+----------------------+----------------------+
| unencrypted         | unencrypted          | /dev/sda3 encrypted using LVM on LUKS                              |
+---------------------+----------------------+--------------------------------------------------------------------+
```

> **Tip:**
> - All scenarios are intended as examples. It is, of course, possible to apply both of the two above distinct installation steps with the other scenarios as well. See also the variants linked in [#LVM on LUKS](lvm-on-luks.md).
> - You can use `cryptboot` script from [cryptboot](https://aur.archlinux.org/packages/cryptboot/) (AUR) package for simplified encrypted boot management (mounting, unmounting, upgrading packages) and as a defense against [Evil Maid](https://www.schneier.com/blog/archives/2009/10/evil_maid_attac.html) attacks with [UEFI Secure Boot](../../Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#using-your-own-keys). For more information and limitations see [cryptboot project](https://github.com/kmille/cryptboot) page.

## Preparing the disk

Prior to creating any partitions, you should inform yourself about the importance and methods to securely erase the disk, described in [dm-crypt/Drive preparation](../Drive_preparation.md).

For [UEFI systems](../../GRUB/uefi-systems.md) create an [EFI system partition](../../EFI_system_partition.md) with an appropriate size, it will later be mounted at `/efi`.

For [BIOS/GPT setups](../../GRUB/bios-systems.md#guid-partition-table-gpt-specific-instructions) create a [BIOS boot partition](../../GRUB/bios-systems.md#guid-partition-table-gpt-specific-instructions) with size of 1 MiB for GRUB to store the second stage of BIOS boot loader. Do not mount the partition. For BIOS/MBR setups this is not necessary.

Create a partition of type `8309`, which will later contain the encrypted container for the LVM.

Create the LUKS encrypted container:

```
# cryptsetup luksFormat /dev/sda3
```

For more information about the available cryptsetup options see the [LUKS encryption options](../Device_encryption.md#encryption-options-for-luks-mode) prior to above command.

Your partition layout should look similar to this:

`# gdisk -l /dev/sda`
```
...
Number  Start (sector)    End (sector)  Size       Code  Name
   1            2048            4095   1024.0 KiB  EF02  BIOS boot partition
   2            4096         2101247   1024.0 MiB  EF00  EFI system partition
   3         2101248        69210111   32.0 GiB    8309  Linux LUKS
```

Open the container:

```
# cryptsetup open /dev/sda3 cryptlvm
```

The decrypted container is now available at `/dev/mapper/cryptlvm`.

## Preparing the logical volumes

The LVM logical volumes of this example follow the exact layout as the [#LVM on LUKS](lvm-on-luks.md) scenario. Therefore, please follow [#Preparing the logical volumes](lvm-on-luks.md#preparing-the-logical-volumes) above and adjust as required.

For UEFI systems, create a mountpoint for the [EFI system partition](../../EFI_system_partition.md) at `/efi` for compatibility with `grub-install` and mount it:

```
# mount --mkdir /dev/sda2 /mnt/efi
```

At this point, you should have the following partitions and logical volumes inside of `/mnt`:

`$ lsblk`
```
NAME                  MAJ:MIN RM   SIZE RO TYPE  MOUNTPOINT
sda                   8:0      0   200G  0 disk
├─sda1                8:1      0     1M  0 part
├─sda2                8:2      0   550M  0 part  /mnt/efi
└─sda3                8:3      0   100G  0 part
  └─cryptlvm          254:0    0   100G  0 crypt
    ├─MyVolGroup-swap 254:1    0     4G  0 lvm   [SWAP]
    ├─MyVolGroup-root 254:2    0    32G  0 lvm   /mnt
    └─MyVolGroup-home 254:3    0    60G  0 lvm   /mnt/home
```

Now at this point resume the common [Installation guide#Installation](https://wiki.archlinux.org/title/Installation_guide#Installation) steps. Return to this page to customize the [Initramfs](https://wiki.archlinux.org/title/Installation_guide#Initramfs) and [Boot loader](https://wiki.archlinux.org/title/Installation_guide#Boot_loader) steps.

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

## Configuring GRUB

Configure GRUB to allow booting from `/boot` on a LUKS encrypted partition:

`/etc/default/grub`
```
GRUB_ENABLE_CRYPTODISK=y
```

Set the kernel parameters, so that the initramfs can unlock the encrypted root partition. Using the `sd-encrypt` hook:

`/etc/default/grub`
```
GRUB_CMDLINE_LINUX="... rd.luks.name=device-UUID=cryptlvm ..."
```

If using the `encrypt` hook, the following need to be set instead:

`/etc/default/grub`
```
GRUB_CMDLINE_LINUX="... cryptdevice=UUID=device-UUID:cryptlvm ..."
```

See [dm-crypt/System configuration#Kernel parameters](../System_configuration.md#kernel-parameters) and [GRUB#Encrypted /boot](../../GRUB/configuration.md#encrypted-boot) for details. The `device-UUID` refers to the UUID of the LUKS superblock, in this example it is the UUID of `/dev/sda3` (the partition which holds the lvm containing the root file system) e.g. `a144e931-7580-40bf-ae8c-6beff4c1ac45`. See [Persistent block device naming](../../Persistent_block_device_naming.md) for details.

> **Tip:** For systemd-based initramfs, instead of using `rd.luks` kernel parameters, encrypted devices can be specified in [crypttab](../System_configuration.md#crypttab) with the `x-initrd.attach` option. See [dm-crypt/System configuration#Using systemd-cryptsetup-generator](../System_configuration.md#using-systemd-cryptsetup-generator).

[install GRUB](../../GRUB.md) to the mounted ESP for UEFI booting:

```
# grub-install --target=x86_64-efi --efi-directory=/efi --bootloader-id=GRUB --recheck
```

[install GRUB](../../GRUB/uefi-systems.md#installation) to the disk for BIOS booting:

```
# grub-install --target=i386-pc --recheck /dev/sda
```

Generate GRUB's [configuration](../../GRUB/configuration.md#generate-the-main-configuration-file) file:

```
# grub-mkconfig -o /boot/grub/grub.cfg
```

If all commands finished without errors, GRUB should prompt for the passphrase to unlock the `/dev/sda3` partition after the next reboot.

## Avoiding having to enter the passphrase twice

> **This article or section is a candidate for merging with [Dm-crypt/Device encryption#With a keyfile embedded in the initramfs](../Device_encryption.md#with-a-keyfile-embedded-in-the-initramfs).** **Notes:** Too much duplicated content, too much detail here for this overview page. (Discuss in [Talk:Dm-crypt/Encrypting an entire system#Security Issue with Grub Keyfile](https://wiki.archlinux.org/title/Talk:Dm-crypt/Encrypting_an_entire_system#Security_Issue_with_Grub_Keyfile))

While GRUB asks for a passphrase to unlock the LUKS encrypted partition after above instructions, the partition unlock is not passed on to the initramfs. Hence, you have to enter the passphrase twice at boot: once for GRUB and once for the initramfs.

This section deals with extra configuration to let the system boot by only entering the passphrase once, in GRUB. This is accomplished by [with a keyfile embedded in the initramfs](../Device_encryption.md#with-a-keyfile-embedded-in-the-initramfs).

First create a keyfile and add it as LUKS key:

```
# dd bs=512 count=4 if=/dev/random iflag=fullblock | install -m 0600 /dev/stdin /etc/cryptsetup-keys.d/cryptlvm.key
# cryptsetup -v luksAddKey /dev/sda3 /etc/cryptsetup-keys.d/cryptlvm.key
```

Add the keyfile to the initramfs image:

`/etc/mkinitcpio.conf`
```
FILES=(/etc/cryptsetup-keys.d/cryptlvm.key)
```

[Regenerate the initramfs](../../Mkinitcpio.md#image-creation-and-activation).

When using the default [sd-encrypt](../System_configuration.md#using-systemd-cryptsetup-generator) hook, `/etc/cryptsetup-keys.d/name.key` will be used by default, so no additional kernel parameters need to be set.

When using the `encrypt` hook, set the following kernel parameters to unlock the LUKS partition with the keyfile:

```
GRUB_CMDLINE_LINUX="... cryptkey=rootfs:/etc/cryptsetup-keys.d/cryptlvm.key"
```

If for some reason the keyfile fails to unlock the boot partition, systemd will fallback to ask for a passphrase to unlock and, in case that is correct, continue booting.

> **Tip:** If you want to encrypt the `/boot` partition to protect against offline tampering threats, the [mkinitcpio-chkcryptoboot](../Specialties.md#mkinitcpio-chkcryptoboot) hook has been contributed to help.

## Using a USB drive to unlock /boot

To avoid having to memorise a complicated password, or using a simple one which may be guessed, a keyfile stored on an external USB drive can be used to unlock the LUKS volume. For this to be secure, this USB drive must be stored securely away from the computer when not in use.

First, generate a keyfile in the same way as in [#Avoiding having to enter the passphrase twice](encrypted-boot-partition-grub.md#avoiding-having-to-enter-the-passphrase-twice). Do not use the same keyfile as if the USB drive is lost or compromised you will need to replace the keyfile embedded in initramfs.

Copy this keyfile to your USB drive and create a new GRUB configuration file:

`/boot/grub/grub-pre.cfg`
```
set crypto_uuid=UUID-of-the-luks-volume
set key_disk=UUID-of-the-volume-with-the-key
cryptomount -u $crypto_uuid -k ($key_disk)/the-location-of-the-key-on-your-usb
set root=UUID-of-the-unlocked-volume-as-in-grub.cfg
set prefix=($root)/boot/grub
insmod normal
normal
```

Create a GRUB image and install it (not all of these modules will be needed depending on your file system):

```
# grub-mkimage -p /boot/grub -O x86_64-efi -c /boot/grub/grub-pre.cfg -o /tmp/grubx64.efi  part_gpt  part_msdos cryptodisk  luks  gcry_rijndael gcry_sha512 lvm ext2 ntfs fat exfat
# install -v /tmp/grubx64.efi /efi/EFI/GRUB/grubx64.efi
```
