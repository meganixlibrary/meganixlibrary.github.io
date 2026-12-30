---
title: "EFI system partition"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/EFI_system_partition"
license: "GFDL-1.3-or-later"
aliases: ["ESP"]
categories: ["Boot process"]
revision: 886191
updated: "2026-09-24"
---

# EFI system partition

**Related articles**

- [Unified Extensible Firmware Interface](Unified_Extensible_Firmware_Interface.md)
- [Boot loader](Arch_boot_process.md#boot-loader)

The [EFI system partition](https://en.wikipedia.org/wiki/EFI_system_partition) (also called ESP) is an OS-independent partition formatted as [FAT](FAT.md) that serves as the storage location for UEFI boot loaders, applications, and drivers executed by the UEFI firmware. It is mandatory for UEFI booting.

## Check for an existing partition

If you are installing Arch Linux on an UEFI-capable computer with an installed operating system, like [Windows](Dual_boot_with_Windows.md) 10 for example, it is very likely that you already have an EFI system partition.

To find out the disk partition scheme and the system partition, use [fdisk](Fdisk.md) as root on the disk you want to boot from:

```
# fdisk -l /dev/sdx
```

The command returns:

- The disk's partition table: it indicates `Disklabel type: gpt` if the partition table is [GPT](Partitioning.md#guid-partition-table) or `Disklabel type: dos` if it is [MBR](Partitioning.md#master-boot-record).
- The list of partitions on the disk: Look for the EFI system partition in the list, it is usually at least 100 MiB in size and has the type `EFI System` or `EFI (FAT-12/16/32)`. To confirm this is the ESP, [mount](File_systems.md#mount-a-file-system) it and check whether it contains a directory named `EFI`, if it does this is definitely the ESP.

> **Tip:** To find out whether it is a FAT12, FAT16 or FAT32 file system, follow [FAT#Detecting FAT type](FAT.md#detecting-fat-type).

> **Warning:** When dual-booting, avoid reformatting the ESP if possible, as it may contain files required to boot other operating systems. If the existing ESP is smaller than the [suggested minimum size](EFI_system_partition.md#create-the-partition), you may need to [replace it with a larger one](EFI_system_partition.md#replace-the-partition-with-a-larger-one).

If you found an acceptable existing EFI system partition, simply proceed to [#Mount the partition](EFI_system_partition.md#mount-the-partition). If you did not find one, you will need to create it, proceed to [#Create the partition](EFI_system_partition.md#create-the-partition).

## Create the partition

The following two sections show how to create an EFI system partition (ESP).

> **Warning:** The EFI system partition must be a physical partition in the main partition table of the disk, not under LVM or software RAID etc.

The partition size should provide adequate space for storing boot loaders and other files required for booting.

It is recommended to make the partition **1 GiB** in size to ensure it has adequate space for multiple kernels or unified kernel images, a boot loader, firmware updates files and any other operating system or OEM files. If still in doubt, **4 GiB** ought to be enough for anybody.

For tools like [Limine boot loader with Snapper integration for Btrfs](Limine.md#snapper-snapshot-integration-for-btrfs) (which supports creating multiple bootable snapshots) and [Archiso on ESP](Systemd-boot.md#archiso-on-esp) (a bootable ISO image for system recovery without external media) consider an even larger size (e.g. 8 GiB).

> **Note:** It is possible to use a smaller partition, but mind the potential compatibility issues:
> - For early and/or buggy UEFI implementations the size of at least 512 MiB might be needed.[\[1\]](https://www.rodsbooks.com/efi-bootloaders/principles.html)
> - If you plan to mount the partition to [/boot](Partitioning.md#boot) and will not install more than one kernel, then 400 MiB will be sufficient.
> - When [dual booting with Windows](Dual_boot_with_Windows.md), the size should be at least 300 MiB for drives with a 4096 logical sector size ([Advanced Format](Advanced_Format.md) 4Kn drives)[\[2\]](https://superuser.com/questions/1310927/what-is-the-absolute-minimum-size-a-uefi-partition-can-be/1310938) or at least 100 MiB otherwise.[\[3\]](https://docs.microsoft.com/en-us/windows-hardware/manufacture/desktop/configure-uefigpt-based-hard-drive-partitions#diskpartitionrules)
> - To ensure the partition can be formatted to FAT32, it should be at least 36 MiB on drives with 512 byte logical sector size and 260 MiB on drives with 4096 logical sector size.[\[4\]](https://superuser.com/a/1717643)
> - If none of these are relevant issues, the partition size can be as small as 2 MiB, in which case it could house nothing more than a boot loader.

### GPT partitioned disks

EFI system partition on a [GUID Partition Table](Partitioning.md#guid-partition-table) is identified by the [partition type GUID](https://en.wikipedia.org/wiki/GUID_Partition_Table#Partition_type_GUIDs) `C12A7328-F81F-11D2-BA4B-00A0C93EC93B`.

**Choose one** of the following methods to create an ESP for a GPT partitioned disk:

- [fdisk](Fdisk.md): Create a partition and use the `t` command to [change its partition type](Fdisk.md#change-partition-type) to `EFI System` using the alias `uefi`.
- [gdisk](GPT_fdisk.md): Create a partition with partition type `EF00`.
- [GNU Parted](Parted.md): Create a partition with `fat32` as the file system type and set the `esp` flag on it.

After creating the partition, it should be formatted with a file system. Proceed to the [#Format the partition](EFI_system_partition.md#format-the-partition) section below.

### MBR partitioned disks

> **Warning:** It is highly recommended to use GPT instead of MBR.
> - Some firmware might not support UEFI/MBR booting due to it not being supported by [Windows Setup](Dual_boot_with_Windows.md).
> - *bootctl* does not support installing [systemd-boot](Systemd-boot.md) to an MBR partitioned disk; see [systemd issue 1125](https://github.com/systemd/systemd/issues/1125).
>
> See also [Partitioning#Choosing between GPT and MBR](Partitioning.md#choosing-between-gpt-and-mbr) for the limits of MBR and the advantages of GPT in general.

EFI system partition on a [Master Boot Record](Partitioning.md#master-boot-record) partition table is identified by the [partition type ID](https://en.wikipedia.org/wiki/Partition_type) `EF`.

**Choose one** of the following methods to create an ESP for a MBR partitioned disk:

- [fdisk](Fdisk.md): Create a primary partition and and use the `t` command to [change its partition type](Fdisk.md#change-partition-type) to `EFI (FAT-12/16/32)`.
- [GNU Parted](Parted.md): Create a primary partition with `fat32` as the file system type and set the `esp` flag on it.

After creating the partition, it should be formatted with a file system. Proceed to the [#Format the partition](EFI_system_partition.md#format-the-partition) section below.

## Format the partition

The UEFI specification mandates support for the FAT12, FAT16, and FAT32 file systems (see [UEFI specification version 2.11, section 13.3.1.1](https://uefi.org/specs/UEFI/2.11/13_Protocols_Media_Access.html#file-system-format-1)), but any conformant vendor can optionally add support for additional file systems; for example, the firmware in Apple [Macs](Mac.md) supports the HFS+ file system.

To prevent potential issues with other operating systems and since the UEFI specification says that UEFI "encompasses the use of FAT32 for a system partition, and FAT12 or FAT16 for removable media"[\[5\]](https://uefi.org/specs/UEFI/2.11/13_Protocols_Media_Access.html#file-system-format), it is recommended to use [FAT32](FAT.md). Use the [mkfs.fat(8)](https://man.archlinux.org/man/mkfs.fat.8) utility from [dosfstools](https://archlinux.org/packages/?name=dosfstools):

```
# mkfs.fat -F 32 /dev/sdxY
```

If you get the message `WARNING: Number of clusters for 32 bit FAT is less than suggested minimum.` and you cannot [create](EFI_system_partition.md#create-the-partition) a larger ESP, reduce cluster size with `mkfs.fat -s 2 -F 32 ...` or `-s 1`; otherwise the partition may be unreadable by UEFI. See [mkfs.fat(8)](https://man.archlinux.org/man/mkfs.fat.8) for supported cluster sizes.

For partitions smaller than 32 MiB using FAT32 may not be possible. In which case, format it to FAT16 or even FAT12. For example, a 2 MiB ESP will only be able to support FAT12:

```
# mkfs.fat -F 12 /dev/sdxY
```

## Mount the partition

The kernels, initramfs files, and, in most cases, the processor's [microcode](Microcode.md), need to be accessible by the [boot loader](Arch_boot_process.md#boot-loader) or UEFI itself to successfully boot the system. Thus if you want to keep the setup simple, your boot loader choice limits the available mount points for EFI system partition.

> **Note:** If the ESP is not mounted to `/boot`, make sure to not rely on the [systemd automount mechanism](Fstab.md#automount-with-systemd) (including that of [systemd-gpt-auto-generator](Systemd.md#gpt-partition-automounting)) during kernel upgrades. Always mount it manually prior to any system or kernel update, otherwise you may not be able to mount it after the update, locking you in the currently running kernel with no ability to update the copy of kernel on the ESP.
>
> Alternatively [preload the required kernel modules on boot](Kernel_module.md#systemd), e.g.:
>
> `/etc/modules-load.d/vfat.conf`
> ```
> vfat
> nls_cp437
> nls_ascii
> ```

### Typical mount points

The three typical scenarios for mounting the EFI system partition are:

- [mount](File_systems.md#mount-a-file-system) the ESP to `/boot`:
  - This facilitates system maintenance and administration, as `/boot` is the default path where [microcode](Microcode.md) packages place the CPU microcode initramfs files and where [mkinitcpio](Mkinitcpio.md) places [kernels](Kernel.md) and [initramfs](Arch_boot_process.md#initramfs) images.
  - This ensures that the above files are accessible to most [boot loaders](Arch_boot_process.md#boot-loader), as not all of them can access files on other volumes.
  - This prevents setting file-specific [permissions](File_permissions_and_attributes.md) and/or [extended attributes](Extended_attributes.md), as FAT sets global permissions at mount time
  - This increases the size requirement for the ESP, as files normally installed in `/boot` will join the ones used for UEFI booting.
  - This exposes the kernel and initramfs images to potentially hazardous manipulation from bootable drives or other operating systems when dual-booting.
  - This makes [encrypting /boot](GRUB/configuration.md#encrypted-boot) impossible, as the boot loader and its files have to be accessible by the firmware.
  - This makes root volume snapshots (using [Btrfs](Btrfs.md), [Bcachefs](Bcachefs.md), [ZFS](ZFS.md), [LVM](LVM.md)) less effective as `/boot` content would not be included. In case of kernel updates, returning to a snapshot with older kernel version would draw the system unbootable and require manually [downgrading the kernel](https://wiki.archlinux.org/title/Downgrading_packages#Downgrading_the_kernel) using external media.
- [mount](File_systems.md#mount-a-file-system) the ESP to `/efi` and additionally mount an "Extended Boot Loader Partition" (XBOOTLDR) to `/boot`. This can be useful when a previously created ESP is too small to hold multiple boot loaders and/or kernels but the ESP cannot be easily resized (such as when installing Linux after Windows to [dual boot](Dual_boot_with_Windows.md)). This method is supported by at least [systemd-boot](Systemd-boot.md#installation-using-xbootldr).
- [mount](File_systems.md#mount-a-file-system) the ESP to `/efi` and leave `/boot` as a directory of the root file system:
  - > **Note:** Only the [GRUB](GRUB.md) and [rEFInd](REFInd.md) boot loaders support this scheme at the moment. Using a [Unified kernel image](Unified_kernel_image.md) (making sure it includes the kernel module for the root file system) is also possible.
  - It ensures a separation of concerns between operating system and UEFI files, which may include other operating system files that are better left alone.
  - It avoids increasing the size requirement of the ESP by not placing the files installed to `/boot` in it: only the EFI binaries (the boot loader (and optionally drivers) and/or the unified kernel image) will be stored on the ESP, which saves storage space.
  - It allows to preserve Linux-specific filesystem permissions for files residing in `/boot`, avoiding FAT limitations.
  - It allows to mount separately the ESP according to the need, *e.g.* only when upgrading the [boot loader](Arch_boot_process.md#boot-loader).
  - If using [system encryption](Dm-crypt/Encrypting_an_entire_system.md) with the appropriate setup, it allows to leave only a few required files unencrypted while `/boot` remains protected: this can be useful for [unified kernel images](Unified_kernel_image.md) or [boot loaders](Arch_boot_process.md#boot-loader) that have file system drivers capable of accessing the kernel(s) and files that are stored elsewhere.

> **Note:**
> - `/efi` is a replacement[\[6\]](https://uapi-group.org/specifications/specs/boot_loader_specification/#mount-points)[\[7\]](https://github.com/systemd/systemd/pull/3757#issuecomment-234290236) for the historical and now discouraged ESP mountpoint `/boot/efi`.
> - The `/efi` directory is not available by default, you will need to first [create](Help/Reading.md#append-add-create-edit) it before mounting the ESP to it.

### Alternative mount points

If you do not use one of the [#Typical mount points](EFI_system_partition.md#typical-mount-points), you will need to copy your boot files to ESP (referred to hereafter as `esp`).

```
# mkdir -p esp/EFI/arch
# cp -a /boot/vmlinuz-linux esp/EFI/arch/
# cp -a /boot/initramfs-linux.img esp/EFI/arch/
# cp -a /boot/initramfs-linux-fallback.img esp/EFI/arch/
```

> **Note:** If you use [external microcode initramfs images](Microcode.md#microcode-in-a-separate-initramfs-file), they will also need to be copied to the boot-entry location.

Furthermore, you will need to keep the files on the ESP up-to-date with later kernel updates. Failure to do so could result in an unbootable system. The following sections discuss several mechanisms for automating it.

#### Using bind mount

Instead of mounting the ESP itself to `/boot`, you can mount a directory of the ESP to `/boot` using a bind [mount](File_systems.md#mount-a-file-system) (see [mount(8)](https://man.archlinux.org/man/mount.8)). This allows [pacman](https://wiki.archlinux.org/title/Pacman) to update the kernel directly while keeping the ESP organized to your liking.

> **Note:** This requires a [kernel](FAT.md#kernel-configuration) and [boot loader](Arch_boot_process.md#boot-loader) compatible with FAT32. This is not an issue for a regular Arch install, but could be problematic for other distributions (namely those that require symlinks in `/boot/`). See the forum post [\[8\]](https://bbs.archlinux.org/viewtopic.php?pid=1331867#p1331867).

Just like in [#Alternative mount points](EFI_system_partition.md#alternative-mount-points), copy all boot files to a directory on your ESP, but mount the ESP **outside** `/boot`. Then bind mount the directory:

```
# mount -o fmask=0177,dmask=0077,noexec,nosuid,nodev --bind esp/EFI/arch /boot
```

After verifying success, edit your [Fstab](Fstab.md) to make the changes persistent:

`/etc/fstab`
```
esp/EFI/arch /boot none defaults,bind,fmask=0177,dmask=0077,noexec,nosuid,nodev  0 0
```

#### Using systemd

[systemd](Systemd.md) features event triggered tasks. In this particular case, the ability to detect a change in path is used to sync the EFISTUB kernel and initramfs files when they are updated in `/boot/`. The file watched for changes is `initramfs-linux-fallback.img` since this is the last file built by mkinitcpio, to make sure all files have been built before starting the copy. The *systemd* path and service files to be created are:

`/etc/systemd/system/efistub-update.path`
```
[Unit]
Description=Copy EFISTUB Kernel to EFI system partition

[Path]
PathChanged=/boot/initramfs-linux-fallback.img

[Install]
WantedBy=multi-user.target
WantedBy=system-update.target
```

`/etc/systemd/system/efistub-update.service`
```
[Unit]
Description=Copy EFISTUB Kernel to EFI system partition

[Service]
Type=oneshot
ExecStart=/usr/bin/cp -af /boot/vmlinuz-linux esp/EFI/arch/
ExecStart=/usr/bin/cp -af /boot/initramfs-linux.img esp/EFI/arch/
ExecStart=/usr/bin/cp -af /boot/initramfs-linux-fallback.img esp/EFI/arch/
```

Then [enable](Help/Reading.md#control-of-systemd-units) and [start](Help/Reading.md#control-of-systemd-units) `efistub-update.path`.

> **Tip:** For [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) with your own keys, you can set up the service to also sign the image using [sbsigntools](https://archlinux.org/packages/?name=sbsigntools):
> ```
> ExecStart=/usr/bin/sbsign --key /path/to/db.key --cert /path/to/db.crt --output esp/EFI/arch/vmlinuz-linux /boot/vmlinuz-linux
> ```

#### Using filesystem events

[Filesystem events](Autostarting.md#on-filesystem-events) can be used to run a script syncing the EFISTUB Kernel after kernel updates. An example with [incron](Incron.md) follows.

`/usr/local/bin/efistub-update`
```
#!/bin/sh
cp -af /boot/vmlinuz-linux esp/EFI/arch/
cp -af /boot/initramfs-linux.img esp/EFI/arch/
cp -af /boot/initramfs-linux-fallback.img esp/EFI/arch/
```

> **Note:** The first parameter `/boot/initramfs-linux-fallback.img` is the file to watch. The second parameter `IN_CLOSE_WRITE` is the action to watch for. The third parameter `/usr/local/bin/efistub-update` is the script to execute.

`/etc/incron.d/efistub-update.conf`
```
/boot/initramfs-linux-fallback.img IN_CLOSE_WRITE /usr/local/bin/efistub-update
```

In order to use this method, [enable](Help/Reading.md#control-of-systemd-units) the `incrond.service`.

#### Using mkinitcpio preset

As the presets in `/etc/mkinitcpio.d/` support shell scripting, the kernel and initramfs can be copied by just editing the presets.

##### Replacing the mkinitcpio hook

Edit the file `/etc/mkinitcpio.d/linux.preset`:

`/etc/mkinitcpio.d/linux.preset`
```
# mkinitcpio preset file for the 'linux' package

# Directory to install the kernel, the initramfs...
ESP_DIR="esp/EFI/arch"

#ALL_config="/etc/mkinitcpio.conf"
ALL_kver="${ESP_DIR}/vmlinuz-linux"

PRESETS=('default' 'fallback')

#default_config="/etc/mkinitcpio.conf"
default_image="${ESP_DIR}/initramfs-linux.img"
default_options=""

#fallback_config="/etc/mkinitcpio.conf"
fallback_image="${ESP_DIR}/initramfs-linux-fallback.img"
fallback_options="-S autodetect"
```

To test that, just run:

```
# rm /boot/initramfs-linux-fallback.img /boot/initramfs-linux.img
# mv /boot/vmlinuz-linux esp/EFI/arch/
# mkinitcpio -p linux
```

##### Another example

`/etc/mkinitcpio.d/linux.preset`
```
ESP_DIR="esp/EFI/arch"
#ALL_config="/etc/mkinitcpio.conf"
ALL_kver="$ESP_DIR/vmlinuz-linux$suffix"
PRESETS=('default')
default_config="/etc/mkinitcpio.conf"
default_image="$ESP_DIR/initramfs-linux$suffix.img"
```

`/etc/mkinitcpio.d/linux-zen.preset`
```
suffix='-zen'
source /etc/mkinitcpio.d/linux.preset
```

#### Using a mkinitcpio post hook

A [mkinitcpio post hook](Mkinitcpio.md#post-hooks) can be used to copy kernels and initramfs images to a desired directory after the initramfs is generated.

[Create](Help/Reading.md#append-add-create-edit) the following file and make it [executable](Help/Reading.md#make-executable):

`/etc/initcpio/post/copy-kernel-and-initramfs`
```
#!/usr/bin/env bash

kernel="$1"
initramfs="$2"
target_dir="esp/EFI/arch"
files_to_copy=()

for file in "$kernel" "$initramfs"; do
	if [[ -n "$file" ]] && ! cmp -s -- "$file" "${target_dir}/${file##*/}"; then
		files_to_copy+=("$file")
	fi
done

(( ! ${#files_to_copy[@]} )) && exit 0

cp -af -- "${files_to_copy[@]}" "${target_dir}/"
```

#### Using pacman hook

A last option relies on the [pacman hooks](https://wiki.archlinux.org/title/Pacman#Hooks) that are run at the end of the transaction.

The first file is a hook that monitors the relevant files, and it is run if they were modified in the former transaction.

`/etc/pacman.d/hooks/999-kernel-efi-copy.hook`
```
[Trigger]
Type = Path
Operation = Install
Operation = Upgrade
Target = usr/lib/modules/*/vmlinuz
Target = usr/lib/initcpio/*
Target = boot/*-ucode.img

[Action]
Description = Copying linux and initramfs to EFI directory...
When = PostTransaction
Exec = /usr/local/bin/kernel-efi-copy.sh
```

The second file is the script itself. Create the file and make it [executable](Help/Reading.md#make-executable):

`/usr/local/bin/kernel-efi-copy.sh`
```
#!/bin/sh
#
# Copy kernel and initramfs images to EFI directory
#

ESP_DIR="esp/EFI/arch"

for file in /boot/vmlinuz*
do
        cp -af "$file" "$ESP_DIR/$(basename "$file").efi"
        [ $? -ne 0 ] && exit 1
done

for file in /boot/initramfs*
do
        cp -af "$file" "$ESP_DIR/"
        [ $? -ne 0 ] && exit 1
done

[ -e /boot/intel-ucode.img ] && cp -af /boot/intel-ucode.img "$ESP_DIR/"
[ -e /boot/amd-ucode.img ] && cp -af /boot/amd-ucode.img "$ESP_DIR/"

exit 0
```

## Tips and tricks

### Replace the partition with a larger one

On a disk with a preexisting operating system, the EFI system partition may be smaller than recommended in [#Create the partition](EFI_system_partition.md#create-the-partition). E.g. Windows Setup creates a measly 100 MiB EFI system partition on non-4Kn drives.

In such cases, it may be a good idea to create a new, larger EFI system partition to prevent running out of space on it.

#### Free up space for a new partition in Windows

In Windows, partitions can be either managed graphically with Disk Management (`diskmgmt.msc`) or from the command line with the `diskpart.exe` utility.

Run `diskmgmt.msc` as Administrator.

1. Right click on the "(C:)" partition (the only one of the default Windows-created partitions which can be resized online) and select *Shrink Volume...*.
2. Enter `4096` as the amount to shrink and click *Shrink*.

There should now be a 4 GiB unallocated space after the "(C:)" partition.

Boot into Arch Linux or the Arch Linux installation medium to proceed to creating a new partition.

#### Delete the old partition and create a new one

First, make sure to backup the contents of the EFI system partition. For example, with *esp* being its mountpoint:

```
# cp -a esp /esp_backup
```

Unmount the EFI system partition:

```
# umount esp
```

> **Note:** On an installed system, you may need to additionally [stop](Help/Reading.md#control-of-systemd-units) `esp.mount` and `esp.automount` units to prevent systemd from automounting it again.

Run *blkid* and take note of the UUID and PARTUUID values. They will later be reused for the new partition.

`# blkid`
```
/dev/sdxY: UUID="XXXX-XXXX" BLOCK_SIZE="512" TYPE="vfat" PARTLABEL="EFI system partition" PARTUUID="YYYYYYYY-YYYY-YYYY-YYYY-YYYYYYYYYYYY"
```

Delete the old partition using [sgdisk](GPT_fdisk.md) from [gptfdisk](https://archlinux.org/packages/?name=gptfdisk):

```
# sgdisk --delete=Y /dev/sdx
```

Create a new partition in the largest unallocated space while reusing the old PARTUUID and PARTLABEL:

```
# sgdisk --align-end --largest-new=0 --typecode=0:ef00 --change-name=0:'EFI system partition' --partition-guid=0:YYYYYYYY-YYYY-YYYY-YYYY-YYYYYYYYYYYY /dev/sdx
```

Tell the kernel to reread the partition table using [partprobe(8)](https://man.archlinux.org/man/partprobe.8) from [parted](https://archlinux.org/packages/?name=parted):

```
# partprobe /dev/sdx
```

Confirm the new, 4 GiB in size, EFI system partition is created by listing the partitions with *fdisk*:

`# fdisk -l /dev/sdx`
```
...
Device         Start       End   Sectors  Size Type
/dev/sdx1  158099456 166488063   8388608    4G EFI System
/dev/sdx2     206848    239615     32768   16M Microsoft reserved
/dev/sdx3     239616 158099455 157859840 75.3G Microsoft basic data
/dev/sdx4  166488064 167768063   1280000  625M Windows recovery environment
/dev/sdx5  167768064 176156671   8388608    4G Linux swap
/dev/sdx6  176156672 243265535  67108864   32G Linux root (x86-64)

Partition table entries are not in disk order.
```

Partition numbers are not resorted when deleting and creating partitions, so the EFI system partition number on the disk will likely be the same as before.

Format the partition to FAT32 reusing the old UUID (while removing the dash from it):

```
# mkfs.fat -F 32 -i XXXXXXXX /dev/sdxY
```

Finally, mount the new partition and restore its contents from backup:

```
# mount /dev/sdxY esp
# cp -a /esp_backup/. esp/
```

If you previously stopped `esp.automount`, [start](Help/Reading.md#control-of-systemd-units) it again.

#### Sacrifice an adjacent swap partition to enlarge the ESP

If there is a swap partition right after the EFI system partition, you can sacrifice it to give space for enlarging the EFI system partition. E.g. with a layout similar to:

`# fdisk -l /dev/sdx`
```
...
Device       Start       End   Sectors  Size Type
/dev/sdx1     2048    616447    614400  300M EFI System
/dev/sdx2   616448   9005055   8388608    4G Linux swap
/dev/sdx3  9005056 125827071 116822016 55.7G Linux root (x86-64)
```

First, [deactivate the swap partition](Swap.md#disabling-swap) and remove it from [fstab](Fstab.md).

Use [fdisk](Fdisk.md) to delete the swap partition and enlarge the EFI system partition.

1. Run:
   ```
   # fdisk /dev/sdx
   ```
2. Use the `d` command to delete the swap partition (partition number `2` in the example layout above).
3. Use the `e` command to enlarge the EFI system partition (partition number `1` in the example layout above). Use the suggested default value for the new size and press `Enter`.
4. Write changes to disk and exit via the `w` command.

After the partition is resized, you need to resize the file system in it. Since [fatresize(1)](https://man.archlinux.org/man/fatresize.1) [does not work](https://github.com/ya-mouse/fatresize/issues/18) and libparted [cannot resize FAT volumes of certain sizes](https://superuser.com/a/1717415), the only option is to backup the files from the existing file system and create a new one that takes up all space of the partition.

Take note of the file system [UUID](Persistent_block_device_naming.md#by-uuid) to allow reusing it for the new file system:

`$ lsblk -dno UUID /dev/sdxY`
```
XXXX-XXXX
```

Backup the contents of the EFI system partition. For example, with *esp* being its mountpoint:

```
# cp -a esp /esp_backup
```

Unmount the EFI system partition:

```
# umount esp
```

> **Note:** On an installed system, you may need to additionally [stop](Help/Reading.md#control-of-systemd-units) `esp.mount` and `esp.automount` units to prevent systemd from automounting it again.

Wipe the file system signature from the partition to avoid any artifacts from the old file system:

```
# wipefs -af /dev/sdxY
```

Format the partition to FAT32 reusing the old UUID (while removing the dash from it):

```
# mkfs.fat -F 32 -i XXXXXXXX /dev/sdxY
```

Finally, mount the new partition and restore its contents from backup:

```
# mount /dev/sdxY esp
# cp -a /esp_backup/. esp/
```

If you previously stopped `esp.automount`, [start](Help/Reading.md#control-of-systemd-units) it again.

Now that the swap partition is gone, set up swap on a [swap file](Swap.md#swap-file).

## Troubleshooting

### ESP on software RAID1

It is possible to make the ESP part of a RAID1 array, but doing so brings the risk of data corruption, and further considerations need to be taken when creating the ESP. See [\[9\]](https://bbs.archlinux.org/viewtopic.php?pid=1398710#p1398710) and [\[10\]](https://bbs.archlinux.org/viewtopic.php?pid=1390741#p1390741) for details and [UEFI booting and RAID1](https://outflux.net/blog/archives/2018/04/19/uefi-booting-and-raid1/) for an in-depth guide with a solution.

The key part is to use `--metadata 1.0` in order to keep the RAID metadata at the end of the partition, otherwise the firmware will not be able to access it:

```
# mdadm --create --verbose --level=1 --metadata=1.0 --raid-devices=2 /dev/md/ESP /dev/sdaX /dev/sdbY
```

Alternatively, as the ESP is not often updated, a secondary ESP can be managed by copying the primary ESP to the secondary one on a different disk during relevant updates. A boot entry for the secondary ESP can then be added manually using [efibootmgr](Unified_Extensible_Firmware_Interface.md#efibootmgr). See [Debian:UEFI#RAID for the EFI System Partition](https://wiki.debian.org/UEFI#RAID_for_the_EFI_System_Partition) for an implementation example. Note that while this avoids some risks of the RAID approach, it only works when using a single OS.

### Firmware does not see the EFI directory

If you give the FAT file system a [volume name (i.e. file system label)](Persistent_block_device_naming.md#by-label), be sure to name it something other than `EFI`. That can trigger a bug in some firmwares (due to the volume name matching the EFI directory name) that will cause the firmware to act like the EFI directory does not exist.

### Hibernation and multi boot systems

If you are running a multi boot system (including but not limited to [dual booting with Windows](Dual_boot_with_Windows.md)) and want to be able to boot into your other system while your main Arch Linux is hibernated, you must take extra caution not to mount the ESP in both systems, as this will likely cause data corruption and I/O errors on usage.

There are three possible mitigation strategies:

1. Use a separate EFI system partition per system. Most UEFIs support this as long as the ESPs reside on physically different disks, but hardware support and usability may vary.
2. Use [systemd's automount mechanism](Fstab.md#automount-with-systemd) to only mount the ESP when needed. Make sure to also specify an idle timeout (`x-systemd.idle-timeout=` option), otherwise systemd would not unmount the ESP after usage. However, note two limitations: First, unless you mount the ESP to `/boot`, you must not rely on the automount during kernel upgrades (see [note above](EFI_system_partition.md#mount-the-partition)). Second, you must make sure not to hibernate the system before systemd has auto-unmounted the ESP after usage (see [automatic unmount](Fstab.md#automatic-unmount)).
3. Mount the ESP at `/efi`, and unmount it before and remount it after hibernating the system. See [instructions below](EFI_system_partition.md#unmount-and-remount-esp-on-hibernation).

By successfully applying one of the mitigation strategies above you may hibernate this system, but not the other systems unless you apply one of the mitigation strategies to them as well. For example, applying one of the solutions to your main Arch Linux allows you to hibernate Arch Linux and boot into another e.g. Ubuntu Linux, but not to hibernate that Ubuntu Linux and boot into your main Arch Linux. Allowing this with Windows requires separate EFI system partitions.

Strictly speaking, this issue of mounting the same filesystem multiple times at once is neither limited to the EFI system partition, nor to hibernating the system. However, it is particularly relevant for the ESP, because the ESP is expected to be shared across multiple systems. The mitigation strategies can be adapted for other use cases as well.

#### Unmount and remount ESP on hibernation

If you choose option 3 above, you can create and [enable](Help/Reading.md#control-of-systemd-units) the following systemd system service that unmounts the ESP before hibernating the system and remounts it after resuming:

`/etc/systemd/system/efi-remount-on-hibernate.service`
```
[Unit]
Description=Unmount and remount EFI system partition on hibernation
Before=hibernate.target hybrid-sleep.target suspend-then-hibernate.target
StopWhenUnneeded=yes

[Service]
Type=oneshot
RemainAfterExit=yes
ExecCondition=/usr/bin/systemctl is-active --quiet efi.mount
ExecStart=/usr/bin/systemctl stop efi.mount
ExecStop=/usr/bin/systemctl start efi.mount

[Install]
WantedBy=hibernate.target hybrid-sleep.target suspend-then-hibernate.target
```

However, since `efi.mount` is pulled in as a requirement for `local-fs.target` by default, stopping `efi.mount` also permanently brings down `local-fs.target`. This might have all sorts of negative side-effects, including ordering issues when shutting down the system, which might trigger systemd to auto-mask `efi.mount` as defective. This can be mitigated by telling systemd that `efi.mount` is not required by `local-fs.target`, but just wanted by it. To ensure this you must add the following mount options to `/efi` in `/etc/fstab`:

```
x-systemd.wanted-by=local-fs.target,x-systemd.after=local-fs-pre.target,x-systemd.before=local-fs.target
```

## See also

- [The EFI system partition and the default boot behavior](https://blog.uncooperative.org/uefi/linux/shim/efi%20system%20partition/2014/02/06/the-efi-system-partition.html)
- [Multi Boot Linux With One Boot Partition | John Ramsden](https://ramsdenj.com/posts/2016-04-15-multi-boot-linux-with-one-boot-partition/)
