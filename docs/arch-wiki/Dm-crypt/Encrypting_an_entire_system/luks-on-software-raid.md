---
title: "dm-crypt/Encrypting an entire system: LUKS on software RAID"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dm-crypt/Encrypting_an_entire_system#LUKS_on_software_RAID"
license: "GFDL-1.3-or-later"
aliases: ["Full disk encryption"]
categories: ["Data-at-rest encryption", "Installation process"]
revision: 886861
updated: "2026-10-04"
part_of: "Dm-crypt/Encrypting_an_entire_system.md"
---

# dm-crypt/Encrypting an entire system: LUKS on software RAID

This example is based on a real-world setup for a workstation class laptop equipped with two SSDs of equal size, and an additional HDD for bulk storage. The end result is LUKS based full disk encryption (including `/boot`) for all drives, with the SSDs in a [RAID0](../../RAID.md) array, and keyfiles used to unlock all encryption after [GRUB](../../GRUB.md) is given a correct passphrase at boot.

This setup utilizes a very simplistic partitioning scheme, with all the available RAID storage being mounted at `/` (no separate `/boot` partition), and the decrypted HDD being mounted at `/data`.

Please note that regular [backups](../../System_backup.md) are very important in this setup. If either of the SSDs fail, the data contained in the RAID array will be practically impossible to recover. You may wish to select a different [RAID level](../../RAID.md#standard-raid-levels) if fault tolerance is important to you.

The encryption is not deniable in this setup.

For the sake of the instructions below, the following block devices are used:

```
/dev/sda = first SSD
/dev/sdb = second SSD
/dev/sdc = HDD
```

```
+---------------------+---------------------------+---------------------------+ +---------------------+---------------------------+---------------------------+ +---------------------------+
| BIOS boot partition | EFI system partition      | LUKS encrypted volume     | | BIOS boot partition | EFI system partition      | LUKS encrypted volume     | | LUKS encrypted volume     |
|                     |                           |                           | |                     |                           |                           | |                           |
|                     | /efi                      | /                         | |                     | /efi                      | /                         | | /data                     |
|                     |                           |                           | |                     |                           |                           | |                           |
|                     |                           | /dev/mapper/root          | |                     |                           | /dev/mapper/root          | |                           |
|                     +---------------------------+---------------------------+ |                     +---------------------------+---------------------------+ |                           |
|                     | RAID1 array (part 1 of 2) | RAID0 array (part 1 of 2) | |                     | RAID1 array (part 2 of 2) | RAID0 array (part 2 of 2) | |                           |
|                     |                           |                           | |                     |                           |                           | |                           |
|                     | /dev/md/ESP               | /dev/md/root              | |                     | /dev/md/ESP               | /dev/md/root              | | /dev/mapper/data          |
|                     +---------------------------+---------------------------+ |                     +---------------------------+---------------------------+ +---------------------------+
| /dev/sda1           | /dev/sda2                 | /dev/sda3                 | | /dev/sdb1           | /dev/sdb2                 | /dev/sdb3                 | | /dev/sdc1                 |
+---------------------+---------------------------+---------------------------+ +---------------------+---------------------------+---------------------------+ +---------------------------+
```

Be sure to substitute them with the appropriate device designations for your setup, as they may be different.

## Preparing the disks

Prior to creating any partitions, you should inform yourself about the importance and methods to securely erase the disk, described in [dm-crypt/Drive preparation](../Drive_preparation.md).

For [BIOS systems](../../GRUB/bios-systems.md) with GPT, create a [BIOS boot partition](../../GRUB/bios-systems.md#guid-partition-table-gpt-specific-instructions) with size of 1 MiB for GRUB to store the second stage of BIOS boot loader. Do not mount the partition.

For [UEFI systems](../../GRUB/uefi-systems.md) create an [EFI system partition](../../EFI_system_partition.md) with an appropriate size, it will later be mounted at `/efi`.

In the remaining space on the drive create a partition (`/dev/sda3` in this example) for "Linux RAID". Choose partition type ID `fd` for MBR or partition type GUID `A19D880F-05FC-4D3B-A006-743F0F84911E` for GPT.

Once partitions have been created on `/dev/sda`, the following commands can be used to clone them to `/dev/sdb`.

```
# sfdisk -d /dev/sda > sda.dump
# sfdisk /dev/sdb < sda.dump
```

The HDD is prepared with a single Linux partition covering the whole drive at `/dev/sdc1`.

## Building the RAID array

Create the RAID array for the SSDs.

> **Note:**
> - All parts of an EFI system partition RAID array must be individually usable, that means that the ESP can only be placed in a RAID1 array.
> - The RAID superblock must be placed at the end of the EFI system partition using `--metadata=1.0`, otherwise the firmware will not be able to access the partition.
> - Be aware the cryptsetup project warns about resizing RAID devices post-setup.[\[3\]](https://gitlab.com/cryptsetup/cryptsetup/-/commit/c5e500ea0ffebb69a98a01d556246260214623ab)

```
# mdadm --create --verbose --level=1 --metadata=1.0 --raid-devices=2 /dev/md/ESP /dev/sda2 /dev/sdb2
```

This example utilizes RAID0 for root, you may wish to substitute a different level based on your preferences or requirements.

```
# mdadm --create --verbose --level=0 --metadata=1.2 --raid-devices=2 /dev/md/root /dev/sda3 /dev/sdb3
```

## Preparing the block devices

As explained in [dm-crypt/Drive preparation](../Drive_preparation.md), the devices are wiped with random data utilizing `/dev/zero` and a crypt device with a random key. Alternatively, you could use `dd` with `/dev/random` or `/dev/urandom`, though it will be much slower.

```
# cryptsetup open --type plain --sector-size 4096 --key-file /dev/urandom /dev/md/root to_be_wiped
# dd if=/dev/zero of=/dev/mapper/to_be_wiped bs=1M status=progress
# cryptsetup close to_be_wiped
```

And repeat above for the HDD (`/dev/sdc1` in this example).

Set up encryption for `/dev/md/root`:

```
# cryptsetup -v luksFormat /dev/md/root
# cryptsetup open /dev/md/root root
```

[Create a file system](../../File_systems.md#create-a-file-system) on unlocked LUKS device. For example, to create an [Ext4](../../Ext4.md) file system, run:

```
# mkfs.ext4 /dev/mapper/root
```

Mount the root volume to `/mnt`:

```
# mount /dev/mapper/root /mnt
```

And repeat for the HDD:

```
# cryptsetup -v luksFormat /dev/sdc1
# cryptsetup open /dev/sdc1 data
# mkfs.ext4 /dev/mapper/data
# mount --mkdir /dev/mapper/data /mnt/data
```

For UEFI systems, format the newly created EFI system partition and mount it:

> **Warning:** Only format the EFI system partition if you created it during the partitioning step. If there already was an EFI system partition on disk beforehand, reformatting it can destroy the boot loaders of other installed operating systems.

```
# mkfs.fat -F32 /dev/md/ESP
# mount --mkdir /dev/md/ESP /mnt/efi
```

## Configuring GRUB

Configure [GRUB](../../GRUB.md) for the LUKS encrypted system by editing `/etc/default/grub` with the following:

```
GRUB_CMDLINE_LINUX="cryptdevice=/dev/md/root:root"
GRUB_ENABLE_CRYPTODISK=y
```

If you have a USB keyboard on a newer system either enable legacy USB support in firmware or add the following to `/etc/default/grub`:

```
GRUB_TERMINAL_INPUT="usb_keyboard"
GRUB_PRELOAD_MODULES="usb usb_keyboard ohci uhci ehci"
```

Otherwise you may not be able to use your keyboard at the LUKS prompt.

See [dm-crypt/System configuration#Kernel parameters](../System_configuration.md#kernel-parameters) and [GRUB#Encrypted /boot](../../GRUB/configuration.md#encrypted-boot) for details.

Complete the GRUB install to both SSDs (in reality, installing only to `/dev/sda` will work).

```
# grub-install --target=i386-pc /dev/sda
# grub-install --target=i386-pc /dev/sdb
# grub-install --target=x86_64-efi --efi-directory=/efi --bootloader-id=GRUB
# grub-mkconfig -o /boot/grub/grub.cfg
```

## Creating the keyfiles

The next steps save you from entering your passphrase twice when you boot the system (once so GRUB can unlock the LUKS device, and second time once the initramfs assumes control of the system). This is done by creating a [keyfile](../Device_encryption.md#keyfiles) for the encryption and adding it to the initramfs image to allow the encrypt hook to unlock the root device. See [dm-crypt/Device encryption#With a keyfile embedded in the initramfs](../Device_encryption.md#with-a-keyfile-embedded-in-the-initramfs) for details.

- Create the [keyfile](../Device_encryption.md#keyfiles) and add the key to `/dev/md/root`.
- Create another keyfile for the HDD (`/dev/sdc1`) so it can also be unlocked at boot. For convenience, leave the passphrase created above in place as this can make recovery easier if you ever need it. Edit `/etc/crypttab` to decrypt the HDD at boot. See [dm-crypt/System configuration#Unlocking with a keyfile](../System_configuration.md#unlocking-with-a-keyfile).

## Configuring the system

Edit [fstab](../../Fstab.md) to mount the root and data block devices and the ESP:

```
/dev/mapper/root  /	  ext4	rw,noatime 	   0 1
/dev/mapper/data  /data   ext4	defaults           0 2
/dev/md/ESP       /efi     vfat	rw,relatime,codepage=437,iocharset=iso8859-1,shortname=mixed,utf8,tz=UTC,errors=remount-ro  	0 2
```

Save the RAID configuration:

```
# mdadm --detail --scan >> /etc/mdadm.conf
```

Edit [mkinitcpio.conf](../../Mkinitcpio.md#configuration) to include your keyfile and add the proper hooks:

```
FILES=(/crypto_keyfile.bin)
HOOKS=(base udev autodetect microcode modconf kms keyboard keymap consolefont block mdadm_udev encrypt filesystems fsck)
```

See [dm-crypt/System configuration#mkinitcpio](../System_configuration.md#mkinitcpio) for details.
