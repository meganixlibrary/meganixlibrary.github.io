---
title: "Migrate installation to new hardware"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Migrate_installation_to_new_hardware"
license: "GFDL-1.3-or-later"
categories: ["System recovery"]
revision: 881009
updated: "2026-07-08"
---

# Migrate installation to new hardware

**Related articles**

- [Moving an existing install into (or out of) a virtual machine](Moving_an_existing_install_into_(or_out_of)_a_virtual_machine.md)

This article discusses the steps required for moving an Arch Linux system to new hardware. The goal is to achieve the same Arch Linux installation, in terms of the installed software and configuration that is independent of the hardware.

> **Warning:** Some of the following instructions can be dangerous: you are advised to backup all of your important data on the old system before continuing.

There are two different approaches to migrating an installation:

1. *Bottom to top*: Install a fresh Arch Linux system on the new hardware, afterwards restore the installed packages and configuration files, e.g. as described in [dotfiles](Dotfiles.md).
2. *Top to bottom*: Clone the old harddrive to the new harddrive, or place the old harddrive into the new system; modify configuration files where necessary.

The *top to bottom* approach gives a more exact reproduction of the original system than the *bottom to top* approach.

## Adapt to new hardware

> **Warning:** For both approaches we have to account for differences between the old and new hardware and change the installed drivers and configuration accordingly.

Before you begin, research aspects of the new hardware and make a list of differences. Common differences are

### Hard drive vs. SSD

See the article [SSD](Solid_state_drive.md).

### CPU vendor

If you switch the CPU, to a CPU from another vendor (e.g. Intel to AMD), change the [Microcode](Microcode.md) configuration.

### GPU vendor

If you changed the GPU to a GPU from another vendor (e.g. from [AMD](AMDGPU.md) to [NVIDIA](NVIDIA.md)) change the graphics driver.

### UEFI vs. MBR boot code booting

If you switch to a more recent mainboard with UEFI, it might be preferable or required to switch from "MBR boot code" booting to [UEFI](Unified_Extensible_Firmware_Interface.md) booting. In this case a new [EFI system partition](EFI_system_partition.md) is needed.

## Bottom to top

### On the old system

We define here a minimal configuration that carries over from the old to the new system which differentiates this approach from the Installation guide. Think about the configuration files from `/etc` and dotfiles in `/home` that you want to copy to the new system, as well as user data files. If you will not have access to the old system from the new system then backup up all the files that you want to copy over.

#### List of installed packages

```
$ pacman -Qqen > pkglist.txt
$ pacman -Qqem > pkglist_aur.txt
```

gives you a nice list of explicitly installed packages from the repositories and from the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository). Include it in your backup if you make one.

You may also use the following script to give you a better overview of the binaries and libraries installed unbeknownst to pacman (e. g. installed via Steam, Desura or using their own install methods):

```
find / -regextype posix-extended -regex "/(sys|srv|proc)|.*/\.ccache/.*" -prune -o -type f \
-exec bash -c 'file "{}" | grep -E "(32|64)-bit"' \; | \
awk -F: '{print $1}' | \
while read -r bin; \
do pacman -Qo "$bin" &>/dev/null || echo "$bin"; \
done
```

#### pacman cache

Consider backing up `/var/cache/pacman/pkg/`.

### On the new system

#### Installation guide first half

For basics about installing a new system, refer to the [Installation guide](https://wiki.archlinux.org/title/Installation_guide). Follow the first half of the installation guide up to but excluding the pacstrap command.

#### Copy pacman cache

Copy the pacman cache found at `/var/cache/pacman/pkg/` from the old to the new system, or from the backup to the new system.

#### Installation guide second half

Continue with the installation guide from, and including the pacstrap command, up to the end, but do not reboot. Do not skip the pacstrap command as it does additional work besides the installation of packages.

#### Install previously installed software

Edit pkglist.txt (and pkglist_aur.txt) and remove drivers that are not needed on the new system. Then install any other previously installed software with

```
# pacman -S --needed - < pkglist.txt
```

## Top to bottom

There are two options for the Top to Bottom approach, you can either keep the drive where the system is already installed, and modify its contents, or you can copy the system to a new drive. If you keep the drive, and modify it, then place it back into the old system, the modifications will likely prevent the old system from booting.

### Clean up the old system

It is also worth to clean up your system before cloning it, as described in [System maintenance#Clean the filesystem](System_maintenance.md#clean-the-filesystem). Make sure that the old system is still working as expected after the cleanup before moving on.

### Copy the system to a new drive

> **Note:** If you are planning to keep the hard drive where the system is already installed, you can skip this section.

There are two fundamental methods for copying the system to a new drive, disk cloning and file copying.

#### Disk cloning

For [disk cloning](Disk_cloning.md), it is required to use a live linux system rather than the old Arch Linux system. For example, you could use the Arch Linux [USB flash installation media](USB_flash_installation_medium.md). The partition layout and file systems of the old system will be reproduced and therefore, if you migrated to a bigger drive and want to use all available space, e.g. for the root partition, you must resize the partition.

#### File copying

- Create new [partitions](Partitioning.md) and [file systems](File_systems.md) on the new drive. You can use the opportunity to choose a different partition layout and/or file systems than before.
- For each file system, copy the files from the old to the new drive, using [rsync](Rsync.md) or other tools that preserve permissions, attributes, etc., see [rsync#Full system backup](Rsync.md#full-system-backup), [rsync#File system cloning](Rsync.md#file-system-cloning) for further details. This process should be completed before entering arch-chroot.

#### Transport options

There are many different methods for how to transport the data between the two drives:

- Connect origin and destination HDDs to the same computer, either the old or the new one. Data link: old HDD -> computer -> new HDD.
- Make use of temporary storage devices like external HDDs, or cloud backups. Data link: old HDD -> old computer -> storage -> new computer -> new HDD. For an overview see the article [System backup](System_backup.md).
- Transfer data over network, for example with [rsync](Rsync.md). Data link: old HDD -> old computer -> network -> new computer -> new HDD.

For the first two options, consider that you might need adapters to connect the HDDs (PATA->SATA, USB-HDD-Cases, etc.), and choose a connection that is sufficiently fast.

The last two options require you to use a live linux system on the new computer, as it is not possible to boot from the new hard drive at this point.

### Update fstab

> **Warning:**
> - Before doing this step please make sure that you do not wish to use this drive in the old system, as changing the [fstab](Fstab.md) file will likely prevent the system from booting in the old configuration.
> - If you used [disk cloning](Disk_cloning.md) and are using the recently cloned drive in the same machine as the drive it was cloned from, the partition table UUID, partition UUIDs and file system UUIDs will cause conflict between the drives. Make sure to change all of these on the cloned drive to new random values. For GPT and its partitions, use [sgdisk](GPT_fdisk.md#backup-and-restore-partition-table), for the file systems use the [appropriate userspace utility](File_systems.md#types-of-file-systems).

If you are using an Arch Linux Installation Image, mount the new root partition to `/mnt`, and any other partitions required like you would in a normal install (see [Installation guide#Mount the file systems](https://wiki.archlinux.org/title/Installation_guide#Mount_the_file_systems)).

Insert an arbitrary comment such as `#end of old fstab` at the end of your `/mnt/etc/fstab`. Generate a new fstab file as indicated on [Installation guide#Fstab](https://wiki.archlinux.org/title/Installation_guide#Fstab), appending it to the current fstab file. In general, always review the fstab file created by genfstab. In this case, check the older fstab entries before the comment, if they are outdated or duplicates then delete them, and if the old entries remain useful then keep them. For example, mount entries for network drives can be kept. In general it is recommended to use [Persistent block device naming](Persistent_block_device_naming.md).

### Reinstall the boot loader

You might need to reinstall and/or reconfigure the [boot loader](Arch_boot_process.md#boot-loader) for the following reasons:

- Different disks, partition layout, or file system
- Adding [UEFI](Unified_Extensible_Firmware_Interface.md) boot entries into the new mainboard NVRAM
- Migration from "MBR boot code" booting to UEFI booting
- Migration from USB to SATA/NVMe
- Updating the kernel commandline
  - In case of a different GPU, update the framebuffer mode
  - Update the [Microcode](Microcode.md) initramfs image

If you are using a Arch Linux live environment, then before reinstalling the boot loader, [change root](Chroot.md) into the new system:

```
# arch-chroot -S /mnt
```

Refer to the article on your [boot loader](Arch_boot_process.md#boot-loader) for instructions on how to (re)install it.

### Regenerate kernel image

It is recommended to [regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation) image, although initially the fallback initramfs image may work.

### Reconfigure audio

- [alsamixer(1)](https://man.archlinux.org/man/alsamixer.1) volume
  - save settings

### Reconfigure network

If the old installation and the migrated installation shall coexist in the same network, set a new hostname with [hostnamectl](Network_configuration.md#set-the-hostname).

Also consider configuration changes that are required after a change in hostname:

- `/etc/hosts`
- other applications using hostname: synergy, nut (network ups tools)
- `grep -Ri 'hostname' /etc` (as the root user) should give some hints on the files to be updated

The network interface names may change and if they were hardcoded in your [network manager](Network_configuration.md#network-managers) configuration, its configuration will need updating. Find out the new network interface names with:

```
# journalctl -k --grep='renamed from eth'
```

## See also

- [Howto clone a linux system](http://positon.org/clone-a-linux-system-install-to-another-computer)
- [\[1\]](https://bbs.archlinux.org/viewtopic.php?id=71038)
- [\[2\]](https://bbs.archlinux.org/viewtopic.php?pid=543214)
