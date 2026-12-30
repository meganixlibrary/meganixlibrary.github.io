---
title: "Partitioning"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Partitioning"
license: "GFDL-1.3-or-later"
aliases: ["Disk partition", "Partition", "Partitions", "Repartition"]
categories: ["File systems", "Boot process", "System recovery"]
revision: 883019
updated: "2026-08-09"
---

# Partitioning

**Related articles**

- [File systems](File_systems.md)
- [fdisk](Fdisk.md)
- [gdisk](GPT_fdisk.md)
- [parted](Parted.md)
- [fstab](Fstab.md)
- [LVM](LVM.md)
- [Swap](Swap.md)
- [Arch boot process](Arch_boot_process.md)
- [Unified Extensible Firmware Interface](Unified_Extensible_Firmware_Interface.md)
- [systemd-repart](Systemd-repart.md)

From [Wikipedia](https://en.wikipedia.org/wiki/Disk_partitioning):

Disk partitioning or disk slicing is the creation of one or more regions on [secondary storage](https://en.wikipedia.org/wiki/Computer_data_storage#Secondary), so that each region can be managed separately.

An entire disk may be allocated to a single partition, or multiple ones for cases such as dual-booting, maintaining a [swap](Swap.md) partition, or to logically separate data such as audio and video files. The partitioning scheme is stored in a [partition table](Partitioning.md#partition-table) such as Master Boot Record (MBR) or GUID Partition Table (GPT).

Partition tables are created and modified using one of [many partitioning tools](https://en.wikipedia.org/wiki/List_of_disk_partitioning_software). The tools available for Arch Linux are listed in the [#Partitioning tools](Partitioning.md#partitioning-tools) section.

Partitions usually contain a [file system](File_systems.md) directly which is accomplished by creating a file system on (a.k.a. [formatting](File_systems.md#create-a-file-system)) the partition. Alternatively, partitions can contain [LVM](LVM.md), [block device encryption](Data-at-rest_encryption.md#block-device-encryption) or [RAID](RAID.md), which ultimately provide device files on which a file system can be placed (or the devices can be stacked further).

Any [block device](Device_file.md#block-devices) (e.g. disk, partition, LUKS device, LVM logical volume or RAID array) that directly contains a mountable file system is called a [volume](https://en.wikipedia.org/wiki/Volume_%28computing%29).

## Partition table

There are two main types of partition table available. These are described below in the [#Master Boot Record](Partitioning.md#master-boot-record) (MBR) and [#GUID Partition Table](Partitioning.md#guid-partition-table) (GPT) sections along with a discussion on how to choose between the two. A third, less common alternative is using a partitionless disk, which is also discussed.

Use a [partitioning tool](Partitioning.md#partitioning-tools) to view the partition table of a [block device](Device_file.md#block-devices).

> **Tip:** Run `parted /dev/sdX print` or `fdisk -l /dev/sdX`, where `/dev/sdX` is the [block device](Device_file.md#block-devices) such as `/dev/sda` for a SATA disk, `/dev/nvme0n1` for a [NVMe](Solid_state_drive/NVMe.md) disk or `/dev/mmcblk0` for an eMMC disk. See [Device file#Block device names](Device_file.md#block-device-names) for more information on block device naming.

### Master Boot Record

The [Master Boot Record](https://en.wikipedia.org/wiki/Master_boot_record) (MBR) is the first 512 bytes of a storage device. It contains an operating system [boot loader](Arch_boot_process.md#boot-loader) and the storage device's partition table. It plays an important role in the [boot process](Arch_boot_process.md) under [BIOS](https://en.wikipedia.org/wiki/BIOS) systems. See [Wikipedia:Master boot record#Disk partitioning](https://en.wikipedia.org/wiki/Master_boot_record#Disk_partitioning) for the MBR structure.

> **Note:**
> - The MBR is not located in a partition; it is located at the first sector of the device (physical offset 0), preceding the first partition.
> - The boot sector present on a partitionless device or within an individual partition is called a [volume boot record (VBR)](https://en.wikipedia.org/wiki/Volume_boot_record) instead.

#### Master Boot Record (bootstrap code)

The first 440 bytes of MBR are the **bootstrap code area**. On BIOS systems it usually contains the first stage of the boot loader. The bootstrap code can be backed up, restored from backup or erased [using dd](Dd.md#backup-and-restore-mbr).

#### Master Boot Record (partition table)

In the MBR partition table (also known as DOS or MS-DOS partition table) there are 3 types of partitions:

- Primary
- Extended
  - Logical

**Primary** partitions can be bootable and are limited to four partitions per disk or RAID volume. If the MBR partition table requires more than four partitions, then one of the primary partitions needs to be replaced by an **extended** partition containing **logical** partitions within it.

Extended partitions can be thought of as containers for logical partitions. A hard disk can contain no more than one extended partition. The extended partition is also counted as a primary partition so if the disk has an extended partition, only three additional primary partitions are possible (i.e. three primary partitions and one extended partition). The number of logical partitions residing in an extended partition is unlimited. A system that dual boots with Windows will require for Windows to reside in a primary partition.

The customary numbering scheme is to create primary partitions *sda1* through *sda3* followed by an extended partition *sda4*. The logical partitions on *sda4* are numbered *sda5*, *sda6*, etc.

> **Tip:** When partitioning an MBR disk consider leaving at least 33 512-byte sectors (16.5 KiB) of free unpartitioned space at the end of the disk in case you ever decide to [convert it to GPT](GPT_fdisk.md#convert-between-mbr-and-gpt). The space will be required for the backup GPT header.

### GUID Partition Table

[GUID Partition Table](https://en.wikipedia.org/wiki/GUID_Partition_Table) (GPT) is a partitioning scheme that is part of the [Unified Extensible Firmware Interface](Unified_Extensible_Firmware_Interface.md) specification; it uses [globally unique identifiers](https://en.wikipedia.org/wiki/Globally_unique_identifier) (GUIDs), or UUIDs in the Linux world, to define partitions and [partition types](https://en.wikipedia.org/wiki/GUID_Partition_Table#Partition_type_GUIDs). It is designed to succeed the [Master Boot Record](Partitioning.md#master-boot-record) partitioning scheme method.

At the start of a GUID Partition Table disk there is a [protective Master Boot Record](https://en.wikipedia.org/wiki/GUID_Partition_Table#Protective_MBR_.28LBA_0.29) (PMBR) to protect against GPT-unaware software. This protective MBR just like an ordinary MBR has a [bootstrap code area](Partitioning.md#master-boot-record-bootstrap-code) which can be used for BIOS/GPT booting with boot loaders that support it.

### Choosing between GPT and MBR

GUID Partition Table (GPT) is an alternative, contemporary, partitioning style; it is intended to replace the old Master Boot Record (MBR) system. GPT has several advantages over MBR which has quirks dating back to MS-DOS times. With the recent developments to the formatting tools, it is equally easy to get good dependability and performance for GPT or MBR.

> **Note:** For GRUB or Limine to boot from a GPT-partitioned disk on a BIOS-based system, a [BIOS boot partition](GRUB/bios-systems.md#guid-partition-table-gpt-specific-instructions) is required.

Some points to consider when choosing:

- To dual-boot with Windows (both 32-bit and 64-bit) using Legacy BIOS, the MBR scheme is required.
- To dual-boot Windows 64-bit using [UEFI](Unified_Extensible_Firmware_Interface.md) mode instead of BIOS, the GPT scheme is required.
- If you are installing on older hardware, especially on old laptops, consider choosing MBR because its BIOS might not support GPT (but [see below](Partitioning.md#tricking-old-bios-into-booting-from-gpt) how to fix it).
- If you are partitioning a disk that is larger than 2 TiB (≈2.2 TB), you need to use GPT.
- It is recommended to always use GPT for [UEFI](Unified_Extensible_Firmware_Interface.md) boot, as some UEFI implementations do not support booting to the MBR while in UEFI mode.
- If none of the above apply, choose freely between GPT and MBR. Since GPT is more modern, it is recommended in this case.

Some advantages of GPT over MBR are:

- Provides a unique disk GUID and unique partition GUID ([PARTUUID](Persistent_block_device_naming.md#by-partuuid)) for each partition – a good filesystem-independent way of referencing partitions and disks. GUIDs are a prerequisite for the [Discoverable Partitions Specification](https://uapi-group.org/specifications/specs/discoverable_partitions_specification/) that can be utilized in a systemd-enabled initramfs.
- Provides a filesystem-independent partition name ([PARTLABEL](Persistent_block_device_naming.md#by-partlabel)).
- Arbitrary number of partitions - depends on space allocated for the partition table - No need for extended and logical partitions. By default the GPT table contains space for defining 128 partitions. However if you want to define more partitions, you can allocate more space to the partition table (currently only *gdisk* is known to support this feature).
- Uses 64-bit LBA for storing Sector numbers - maximum addressable disk size is 2 ZiB. MBR is limited to addressing 2 TiB of space per drive.[\[1\]](https://superuser.com/a/1028994)
- Stores a backup header and partition table at the end of the disk that aids in [recovery](GPT_fdisk.md#recover-gpt-header) in case the primary ones are damaged.
- CRC32 checksums to detect errors and corruption of the header and partition table.

The section on [#Partitioning tools](Partitioning.md#partitioning-tools) contains a table indicating which tools are available for creating and modifying GPT and MBR tables.

> **Tip:** It is possible to convert between MBR and GPT. See [gdisk#Convert between MBR and GPT](GPT_fdisk.md#convert-between-mbr-and-gpt).

### Partitionless disk

> **This article or section needs expansion.** **Reason:** Explain when one might want to use a partitionless disk (e.g. in VMs) and when not and why. (Discuss in [Talk:Partitioning](https://wiki.archlinux.org/title/Talk:Partitioning))

Partitionless disk a.k.a. [superfloppy](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/windows-and-gpt-faq#superfloppy) refers to a storage device without a partition table, having one file system occupying the whole storage device. The boot sector present on a partitionless device is called a [volume boot record (VBR)](https://en.wikipedia.org/wiki/Volume_boot_record).

#### Btrfs partitioning

[Btrfs](Btrfs.md) can occupy an entire data storage device and replace the [MBR](Partitioning.md#master-boot-record) or [GPT](Partitioning.md#guid-partition-table) partitioning schemes. See the [Btrfs#Partitionless Btrfs disk](Btrfs/tips-and-tricks.md#partitionless-btrfs-disk) instructions for details.

## Partition scheme

> **This article or section needs expansion.** **Reason:** Introduce [LVM](LVM.md), [mdadm](RAID.md), [dm-crypt](Dm-crypt.md), etc. They could be placed in a new subsection together with the information about Btrfs subvolumes. (Discuss in [Talk:Partitioning](https://wiki.archlinux.org/title/Talk:Partitioning))

There are no strict rules for partitioning a hard drive, although one may follow the general guidance given below. A disk partitioning scheme is determined by various issues such as desired flexibility, speed, security, as well as the limitations imposed by available disk space. It is essentially personal preference. If you would like to dual boot Arch Linux and a Windows operating system please see [Dual boot with Windows](Dual_boot_with_Windows.md).

> **Note:**
> - [UEFI](Unified_Extensible_Firmware_Interface.md) systems typically need an [EFI system partition](EFI_system_partition.md).
> - BIOS systems that are partitioned with [GPT](Partitioning.md#guid-partition-table) require a [BIOS boot partition](GRUB/bios-systems.md#guid-partition-table-gpt-specific-instructions) if [GRUB](GRUB.md) or [Limine](Limine.md) is used as the boot loader.

> **Tip:** If using [Btrfs](Btrfs.md), subvolumes can be used to imitate partitions. See the [Btrfs#Mounting subvolumes](Btrfs/configuring-the-file-system.md#mounting-subvolumes) section.

### Single root partition

This scheme is the simplest, most flexible and should be enough for most use cases given the increase in storage size of consumer grade devices. A [swap file](Swap.md#swap-file) can be created and easily resized as needed. It usually makes sense to start by considering a single `/` partition and then separate out others based on specific use cases like RAID, encryption, a shared media partition, etc… See [#Discrete partitions](Partitioning.md#discrete-partitions) for a description of some common to uncommon dedicated partitions.

The suggested minimum size is 23–32 GiB for a single root partition. More space may be needed for user files and when using a swap file. A bare minimal installation requires about 2 GiB. As examples, a simple server can fit under 4 GiB while a full [KDE Plasma](KDE/installation.md#plasma) installation uses 10 GiB. Both examples require frequent [purges of the package cache](https://wiki.archlinux.org/title/Pacman#Cleaning_the_package_cache).

> **Warning:** A separate physical (in the main partition table of the disk, not under LVM, software RAID or in a file system subvolume etc.) [/boot partition](Partitioning.md#boot) is needed unless your [boot loader](Arch_boot_process.md#boot-loader) is capable of accessing the `/boot` directory that resides in `/`. That means the boot loader must have support for everything starting from the block devices, stacked block devices (LVM, RAID, dm-crypt, LUKS, etc.) and ending with the file system on which the kernel(s) and initramfs image(s) reside.

A GPT partition should have the "Linux root (x86-64)" type GUID `4F68BCE3-E8CD-4DB1-96E7-FBCAF984B709` (`8304` type for [gdisk](GPT_fdisk.md)). An MBR partition should have the default "Linux" type ID `83`.

### Discrete partitions

Separating out a path as a partition allows for the choice of a different filesystem and mount options. In some cases like a media partition, they can also be shared between operating systems.

Below are some example layouts that can be used when partitioning, and the following subsections detail a few of the directories which can be placed on their own separate partition and then [mounted](File_systems.md#mount-a-file-system) at mount points under `/`. See [file-hierarchy(7)](https://man.archlinux.org/man/file-hierarchy.7) for a full description of the contents of these directories.

#### /

The [root directory](https://en.wikipedia.org/wiki/Root_directory) is the top of the hierarchy, the point where the primary filesystem is mounted and from which all other filesystems stem. All files and directories appear under the root directory `/`, even if they are stored on different physical devices. The contents of the root filesystem must be adequate to boot, restore, recover, and/or repair the system. Therefore, certain directories under `/` are not candidates for separate partitions.

The `/` partition or root partition is necessary and it is the most important. The other partitions can be replaced by it.

> **Warning:** Directories essential for booting (except for `/boot`) **must** be on the same partition as `/` or mounted in early userspace by the [initramfs](Arch_boot_process.md#initramfs). These essential directories are: `/etc` and `/usr` [\[2\]](https://systemd.io/SEPARATE_USR_IS_BROKEN/).

`/` traditionally contains the `/usr` directory, which can grow significantly depending upon how much software is installed. 15–20 GiB should be sufficient for most users with modern hard disks. If you plan to store a swap file here and do not plan on using a separate [/var](Partitioning.md#var), you might need a larger partition size (i.e. adding the size of your RAM to be able to hibernate and an additional 8–12 GiB for `/var`).

A GPT partition should have the "Linux root (x86-64)" type GUID `4F68BCE3-E8CD-4DB1-96E7-FBCAF984B709` (`8304` for [gdisk](GPT_fdisk.md)). An MBR partition should have the default "Linux" type ID `83`.

#### /boot

The `/boot` directory contains the [vmlinuz](Kernel.md) and [initramfs](Arch_boot_process.md#initramfs) images as well as the boot loader configuration file and boot loader stages. It also stores data that is used before the kernel begins executing user-space programs. `/boot` is not required for normal system operation, but only during boot and kernel upgrades (when regenerating the initial ramdisk).

> **Warning:**
> - Your [boot loader](Arch_boot_process.md#boot-loader) must be capable of accessing the `/boot` partition. That means the boot loader must have support for everything starting from the block devices, stacked block devices (LVM, RAID, dm-crypt, LUKS, etc.) and ending with the file system on which the kernel(s) and initramfs image(s) reside.
> - File systems can get new features not yet supported by [boot loaders](Arch_boot_process.md#boot-loader) (e.g. [archlinux/packaging/packages/grub#7](https://gitlab.archlinux.org/archlinux/packaging/packages/grub/-/issues/7), [FS#79857](https://bugs.archlinux.org/task/79857), [FS#59047](https://bugs.archlinux.org/task/59047), [FS#58137](https://bugs.archlinux.org/task/58137), [FS#51879](https://bugs.archlinux.org/task/51879), [FS#46856](https://bugs.archlinux.org/task/46856), [FS#38750](https://bugs.archlinux.org/task/38750), [FS#21733](https://bugs.archlinux.org/task/21733) and [fscrypt](Fscrypt.md) encrypted directories), making them unsuitable for a `/boot` partition unless disabling incompatible features. This can be typically avoided by using [FAT32](FAT.md) since it is supported by practically everything and it will not be getting any new features.
>
> See [Arch boot process#Boot loader](Arch_boot_process.md#boot-loader) for more information on boot loader requirements and capabilities.

> **Note:** On UEFI systems it is possible to mount the [EFI system partition](EFI_system_partition.md) to `/boot` avoiding the need to create another separate partition. See [EFI system partition#Mount the partition](EFI_system_partition.md#mount-the-partition) for more information.

> **The factual accuracy of this article or section is disputed.** **Reason:** Encrypting the system partition does not universally avoid the need for a `/boot` partition. The previous warning also says "[boot loader](Arch_boot_process.md#boot-loader) must be capable of accessing the `/boot` partition." (Discuss in [Talk:Partitioning](https://wiki.archlinux.org/title/Talk:Partitioning))

> **Note:** A separate /boot partition is not needed when [encrypting the system partition](Dm-crypt/Encrypting_an_entire_system.md) or using [Unified kernel image](Unified_kernel_image.md).

When using an EFI system partition as `/boot`, the requirements are as described in the [EFI system partition](EFI_system_partition.md) article—the correct partition type must be set.

In other cases, it is recommended to set the partition type to [Extended Boot Loader (XBOOTLDR) Partition](https://uapi-group.org/specifications/specs/boot_loader_specification/#the-partitions) which is GPT partition type GUID `BC13C2FF-59E6-4262-A352-B275FD6F7172` (`ea00` type for [gdisk](GPT_fdisk.md), `xbootldr` type for [fdisk](Fdisk.md)) or MBR partition type ID `ea`.

In both cases the suggested size for the partition is 1 GiB, which should give enough space to house multiple kernels. If still in doubt, 4 GiB ought to be enough for anybody.

#### /home

The `/home` directory contains user-specific configuration files, caches, application data and media files.

Separating out `/home` allows `/` to be re-partitioned separately, but note that you can still reinstall Arch with `/home` untouched even if it is not separate—the other top-level directories just need to be removed, and then pacstrap can be run.

You should not share home directories between users on different distributions, because they use incompatible software versions and patches. Instead, consider sharing a media partition or at least using different home directories on the same `/home` partition. The size of this partition varies.

A GPT partition should have the "Linux home" type GUID `933AC7E1-2EB4-4F13-B844-0E14E2AEF915` (`8302` type for [gdisk](GPT_fdisk.md), `home` type for [fdisk](Fdisk.md)). An MBR partition should have the default "Linux" type ID `83`.

#### Swap

A [swap](Swap.md) is a file or partition that provides disk space used as virtual memory. Swap files and swap partitions are equally performant, but swap files are much easier to resize as needed. A swap partition can *potentially* be shared between operating systems, but not if hibernation is used.

Since computers have gained memory capacities superior to a gibibit, the previous "twice the amount of physical RAM" rule has become outdated. A sane [default size](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/managing_storage_devices/getting-started-with-swap_managing-storage-devices#recommended-system-swap-space_getting-started-with-swap) is 4 GiB.

To use hibernation (a.k.a. suspend to disk) it is advised to create the swap partition at the size of RAM. Although the kernel will try to compress the suspend-to-disk image to fit the swap space there is no guarantee it will succeed if the used swap space is significantly smaller than RAM. See [Power management/Suspend and hibernate#Hibernation](Power_management/Suspend_and_hibernate.md#hibernation) for more information.

A GPT partition should have the "Linux swap" type with GUID `0657FD6D-A4AB-43C4-84E5-0933C84B4F4F` (`8200` type for [gdisk](GPT_fdisk.md), `swap` type for [fdisk](Fdisk.md)). An MBR partition should have the "Linux swap" type ID `82`.

#### /data

One can consider mounting a "data" partition to cover various files to be shared by all users. Using the `/home` partition for this purpose is fine as well. The size of this partition varies.

A GPT partition should have the default "Linux filesystem" type GUID `0FC63DAF-8483-4772-8E79-3D69D8477DE4`. An MBR partition should have the default "Linux" type ID `83`.

#### /var

The `/var` directory stores variable data such as spool directories and files, administrative and logging data, [pacman](https://wiki.archlinux.org/title/Pacman)'s cache, etc. It is used, for example, for caching and logging, and hence frequently read or written. Keeping it in a separate partition avoids running out of disk space due to flunky logs, etc.

It exists to make it possible to mount `/usr` as read-only. Everything that historically went into `/usr` that is written to during system operation (as opposed to installation and software maintenance) must reside under `/var`.

> **Note:**
> - `/var` contains many small files. The choice of file system type should consider this fact if a separate partition is used.
> - Since `/var` is frequently read or written, it is recommended that you [consider the location of this partition on a spinning disk](Improving_performance.md#layout-on-hdds).

`/var` will contain, among other data, the [pacman](https://wiki.archlinux.org/title/Pacman) cache. Retaining these packages is helpful in case a package upgrade causes instability, requiring a [downgrade](https://wiki.archlinux.org/title/Downgrading_packages) to an older, archived package. The pacman cache will grow as the system is expanded and updated, but it can be safely [cleared](https://wiki.archlinux.org/title/Pacman#Cleaning_the_package_cache) if space becomes an issue.

8–12 GiB on a desktop system should be sufficient for `/var`, depending on how much software will be installed. For users of [NVIDIA, Wayland and GDM](GDM.md#wayland-and-the-proprietary-nvidia-driver), consider adding to this partition size as to [have enough free space to fit your whole video memory](NVIDIA/Tips_and_tricks.md#preserve-video-memory-after-suspend).

A GPT partition should have the "Linux variable data" a.k.a. "Linux /var" type GUID `4D21B016-B534-45C2-A9FB-5C16E091FD2D` (`8310` type for [gdisk](GPT_fdisk.md)). An MBR partition should have the default "Linux" type ID `83`.

### Example layouts

> **This article or section needs expansion.** **Reason:** Improve current examples. (Discuss in [Talk:Partitioning#Table draft 2](https://wiki.archlinux.org/title/Talk:Partitioning#Table_draft_2))

The following examples use `/dev/sda` as the example disk with `/dev/sda1` as the first partition. The block device naming scheme will differ if you are partitioning an [NVMe](Solid_state_drive/NVMe.md) disk (e.g. `/dev/nvme0n1` with partitions starting from `/dev/nvme0n1p1`) or an SD card or eMMC disk (e.g. `/dev/mmcblk0` with partitions starting from `/dev/mmcblk0p1`). See [Device file#Block device names](Device_file.md#block-device-names) for more information.

> **Note:**
> - UEFI booting does not involve any "boot" flag, booting relies solely on the boot entries in NVRAM. [Parted](Parted.md) and its front-ends use a "boot" flag on GPT to indicate that a partition is an EFI system partition.
> - There is no requirement to have all required/wanted partitions on the same disk or to use the same type of partition table for all disks.

#### UEFI/GPT layout example

| Mount point on the installed system | Partition | [Partition type GUID](https://en.wikipedia.org/wiki/GUID_Partition_Table#Partition_type_GUIDs) | Suggested size |
|---|---|---|---|
| `/boot` or `/efi`¹ | `/dev/sda1` | `C12A7328-F81F-11D2-BA4B-00A0C93EC93B`: [EFI system partition](EFI_system_partition.md) | 1 GiB |
| `[SWAP]` | `/dev/sda2` | `0657FD6D-A4AB-43C4-84E5-0933C84B4F4F`: Linux [swap](Swap.md) | At least 4 GiB or the size of RAM to use [hibernation](Power_management/Suspend_and_hibernate.md#hibernation) |
| `/` | `/dev/sda3` | `4F68BCE3-E8CD-4DB1-96E7-FBCAF984B709`: Linux x86-64 root (/) | Remainder of the device. At least 23–32 GiB. |

#### BIOS/MBR layout example

| Mount point on the installed system | Partition | [Partition type ID](https://en.wikipedia.org/wiki/Partition_type) | [Boot flag](https://en.wikipedia.org/wiki/Boot_flag) | Suggested size |
|---|---|---|---|---|
| `[SWAP]` | `/dev/sda1` | `82`: Linux [swap](Swap.md) | No | At least 4 GiB or the size of RAM to use [hibernation](Power_management/Suspend_and_hibernate.md#hibernation) |
| `/` | `/dev/sda2` | `83`: Linux | Yes | Remainder of the device. At least 23–32 GiB. |
| N/A | *Unallocated space*² | N/A | N/A | At least 16.5 KiB at the end of the disk |

#### BIOS/GPT layout example

| Mount point on the installed system | Partition | [Partition type GUID](https://en.wikipedia.org/wiki/GUID_Partition_Table#Partition_type_GUIDs) | Suggested size |
|---|---|---|---|
| None | `/dev/sda1` | `21686148-6449-6E6F-744E-656564454649`: [BIOS boot partition](GRUB/bios-systems.md#guid-partition-table-gpt-specific-instructions)³ | 1 MiB |
| `[SWAP]` | `/dev/sda2` | `0657FD6D-A4AB-43C4-84E5-0933C84B4F4F`: Linux [swap](Swap.md) | At least 4 GiB or the size of RAM to use [hibernation](Power_management/Suspend_and_hibernate.md#hibernation) |
| `/` | `/dev/sda3` | `4F68BCE3-E8CD-4DB1-96E7-FBCAF984B709`: Linux x86-64 root (/) | Remainder of the device. At least 23–32 GiB. |

1. The ESP can be mounted to `/efi` if the used boot loader is capable of accessing the file system (and everything above it) on which the kernel and initramfs images are located. See [EFI system partition#Typical mount points](EFI_system_partition.md#typical-mount-points) and the warning in [Arch boot process#Boot loader](Arch_boot_process.md#boot-loader) for details.
2. An unpartitioned space of at least 33 512-byte sectors (16.5 KiB) at the end of the disk to allow [converting to GPT](GPT_fdisk.md#convert-between-mbr-and-gpt) in the future. The space will be required for the backup GPT header. The recommendation to preserve an unpartitioned space applies to all MBR partitioned disks.
3. A BIOS boot partition is only required when using [GRUB](GRUB.md) or [Limine](Limine.md) for BIOS booting from a GPT disk, it is not needed when using other boot loaders. The partition has nothing to do with `/boot`, and it must not be formatted with a file system or mounted.

## Tools

### Partitioning tools

The following programs are used to create and/or manipulate device partition tables and partitions. See the linked articles for the exact commands to be used.

This table will help you to choose utility for your needs:

| Name | Package | MBR | GPT | CLI | TUI | Scripting utility |
|---|---|---|---|---|---|---|
| [fdisk](Fdisk.md) | [util-linux](https://archlinux.org/packages/?name=util-linux) | Yes | Yes | [fdisk(8)](https://man.archlinux.org/man/fdisk.8) | [cfdisk(8)](https://man.archlinux.org/man/cfdisk.8) | [sfdisk(8)](https://man.archlinux.org/man/sfdisk.8) |
| [GPT fdisk](GPT_fdisk.md) | [gptfdisk](https://archlinux.org/packages/?name=gptfdisk) | No | Yes | [gdisk(8)](https://man.archlinux.org/man/gdisk.8) | [cgdisk(8)](https://man.archlinux.org/man/cgdisk.8) | [sgdisk(8)](https://man.archlinux.org/man/sgdisk.8) |
| [Parted](Parted.md) | [parted](https://archlinux.org/packages/?name=parted) | Yes | Yes | [parted(8)](https://man.archlinux.org/man/parted.8) | No | [parted(8)](https://man.archlinux.org/man/parted.8) |

#### GUI frontends

- **blivet-gui** — Graphical tool for storage configuration. It uses *parted* as backend via [python-blivet](https://aur.archlinux.org/packages/python-blivet/) (AUR) and [libblockdev](https://archlinux.org/packages/?name=libblockdev).
  <https://github.com/storaged-project/blivet-gui> || [blivet-gui](https://aur.archlinux.org/packages/blivet-gui/) (AUR)

- **[GNOME Disks](https://en.wikipedia.org/wiki/GNOME_Disks)** — A GNOME utility for dealing with storage devices. It uses *parted* as backend via [udisks2](https://archlinux.org/packages/?name=udisks2) and [libblockdev](https://archlinux.org/packages/?name=libblockdev). Part of [gnome](https://archlinux.org/groups/x86_64/gnome/).
  <https://apps.gnome.org/DiskUtility/> || [gnome-disk-utility](https://archlinux.org/packages/?name=gnome-disk-utility)

- **GParted** — Partition editor for graphically managing your disk partitions. It can be used to resize, copy and move partitions without data loss. It uses *parted* as backend.
  <https://gparted.org/> || [gparted](https://archlinux.org/packages/?name=gparted)

- **KDE Partition Manager** — Utility to help you manage the disks, partitions, and file systems on your computer. It uses *sfdisk* as backend via [kpmcore](https://archlinux.org/packages/?name=kpmcore). Part of [kde-system](https://archlinux.org/groups/x86_64/kde-system/).
  <https://apps.kde.org/partitionmanager/> || [partitionmanager](https://archlinux.org/packages/?name=partitionmanager)

### Backup

- [fdisk](Fdisk.md) can create a backup of the partitions table. See [fdisk#Backup and restore partition table](Fdisk.md#backup-and-restore-partition-table).
- [GPT fdisk](GPT_fdisk.md) can create a binary backup consisting of the protective MBR, the main GPT header, the backup GPT header, and one copy of the partition table. See [GPT fdisk#Backup and restore partition table](GPT_fdisk.md#backup-and-restore-partition-table).

### Recovery

- **[gpart](https://en.wikipedia.org/wiki/gpart)** — A utility that guesses the contents of a destroyed MBR partition table. Its usage is explained in the [gpart(8)](https://man.archlinux.org/man/gpart.8) man page.
  <https://github.com/baruch/gpart> || [gpart](https://archlinux.org/packages/?name=gpart)

- **[GPT fdisk](GPT_fdisk.md#recover-gpt-header)** — A partitioning tool that can restore the primary GPT header (located at the start of the disk) from the secondary GPT header (located at the end of the disk) or vice versa.
  <https://www.rodsbooks.com/gdisk/> || [gptfdisk](https://archlinux.org/packages/?name=gptfdisk)

- **[TestDisk](File_recovery.md#testdisk-and-photorec)** — A utility that supports recovering lost partitions on both MBR and GPT.
  <https://www.cgsecurity.org/index.html?testdisk.html> || [testdisk](https://archlinux.org/packages/?name=testdisk)

## Partition alignment

The rule of thumb is to align a partition's start and size to mebibytes. See [Advanced Format#Partition alignment](Advanced_Format.md#partition-alignment).

> **Warning:** Misaligned partitions will prevent being able to use 4096 byte sectors with [dm-crypt/LUKS](Dm-crypt.md).

## GPT kernel support

The `CONFIG_EFI_PARTITION` option in the kernel config enables GPT support in the kernel (despite the name, EFI PARTITION which looks close to [EFI system partition](EFI_system_partition.md)). This option must be built in the kernel and not compiled as a loadable module. This option is required even if GPT disks are used only for data storage and not for booting. This option is enabled by default in all Arch's [officially supported kernels](Kernel.md#officially-supported-kernels). In case of a custom kernel, enable this option by doing `CONFIG_EFI_PARTITION=y`.

## Troubleshooting

### Tricking old BIOS into booting from GPT

Some old BIOSes (from before year 2010) attempt to parse the boot sector and refuse to boot it if it does not contain a bootable MBR partition. This is a problem if one wants to use GPT on this disk, because, from the BIOS viewpoint, it contains only one, non-bootable, MBR partition of type `ee` (i.e., the protective MBR partition). One can mark the protective MBR entry as bootable using `fdisk -t mbr /dev/sda`, and it will work on some BIOSes. However, the UEFI specification prohibits the protective MBR partition entry from being bootable, and UEFI-based boards do care about this, even in the legacy boot mode. So, this matters if one wants to create a GPT-based USB flash drive that is supposed to boot both on modern UEFI-based boards and also on old BIOSes that insist on finding a bootable MBR partition. It is not possible to solve this problem using traditional tools such as [fdisk](Fdisk.md) or [gdisk](GPT_fdisk.md), but it is possible to create a fake MBR partition entry suitable for both kinds of BIOSes manually as a sequence of bytes.

The command below will overwrite the second MBR partition slot and add a bootable partition there of type 0 (i.e. unused), covering only the first sector of the device. It will not interfere with the GPT or with the first MBR partition entry which normally contains a protective MBR partition.

```
# printf '\200\0\0\0\0\0\0\0\0\0\0\0\001\0\0\0' | dd of=/dev/sda bs=1 seek=462
```

The end result will look like this:

`# fdisk -t mbr -l /dev/sda`
```
Disk /dev/sda: 232.9 GiB, 250059350016 bytes, 488397168 sectors
Disk model: ST3250820AS     
Units: sectors of 1 * 512 = 512 bytes
Sector size (logical/physical): 512 bytes / 512 bytes
I/O size (minimum/optimal): 512 bytes / 512 bytes
Disklabel type: dos
Disk identifier: 0x00000000

Device     Boot Start       End   Sectors   Size Id Type
/dev/sda1           1 488397167 488397167 232.9G ee GPT
/dev/sda2  *        0         0         1   512B  0 Empty

Partition table entries are not in disk order.
```

### Drives are not visible when firmware RAID is enabled

If a SATA or NVMe drive is visible in firmware setup, but not to Linux (e.g. `fdisk -l` does not list it), it is possible that the controller is in firmware RAID mode.

For NVMe, the [journal](Systemd/Journal.md) should show something like:

```
kernel: ahci 0000:00:17.0: Found 1 remapped NVMe devices.
kernel: ahci 0000:00:17.0: Switch your BIOS from RAID to AHCI mode to use them.
```

The solution is to enter firmware setup and disable NVMe RAID mode and change the [SATA controller operation mode](https://en.wikipedia.org/wiki/Advanced_Host_Controller_Interface#Operating_modes) from *RAID* to *AHCI*. Mind that the setting may have a different name (e.g. "Intel Rapid Storage Technology", "Intel RST", "Intel VMD controller" or "VMD") and it could also be per-controller or per-port.

> **Warning:** When [dual booting with Windows](Dual_boot_with_Windows.md), preparations need to be made before changing the controller mode. See [How to Enable AHCI in Windows 8 and Windows 10 after Installation](https://www.tenforums.com/tutorials/22631-enable-ahci-windows-8-windows-10-after-installation.html).

> **Note:** Some firmware do not have a dedicated NVMe RAID mode setting and, despite the terms not making any sense, use the SATA controller operation mode setting for the NVMe controller too. These firmware simply interpret "SATA operation mode" being set to "AHCI" on NVMe controllers to mean "use native operating mode without firmware RAID".[\[3\]](https://forums.anandtech.com/threads/nvme-drive-booting-in-ahci-mode.2500796/post-39852218)[\[4\]](https://lore.kernel.org/linux-pci/20190620061038.GA20564@lst.de/T/)[\[5\]](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=aecec8b60422118b52e3347430ba9382e57d6d76)

## See also

- [Wikipedia:Disk partitioning](https://en.wikipedia.org/wiki/Disk_partitioning)
- [Wikipedia:Binary prefix](https://en.wikipedia.org/wiki/Binary_prefix)
- [Understanding Disk Drive Terminology](https://thestarman.pcministry.com/asm/mbr/DiskTerms.htm)
- Rod Smith's page on [What's a GPT?](https://www.rodsbooks.com/gdisk/whatsgpt.html) and [Booting OSes from GPT](https://rodsbooks.com/gdisk/booting.html)
- [Make the most of large drives with GPT and Linux - IBM Developer](https://developer.ibm.com/tutorials/l-gpt/)
- [Microsoft's Windows and GPT FAQ](https://docs.microsoft.com/en-us/windows-hardware/manufacture/desktop/windows-and-gpt-faq)
- [Partition Alignment](https://www.thomas-krenn.com/en/wiki/Partition_Alignment) (with examples)
