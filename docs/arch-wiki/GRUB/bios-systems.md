---
title: "GRUB: BIOS systems"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GRUB#BIOS_systems"
license: "GFDL-1.3-or-later"
aliases: ["GRUB2", "Grub"]
categories: ["Boot loaders", "GNU"]
revision: 887250
updated: "2026-10-08"
part_of: "GRUB.md"
---

# GRUB: BIOS systems

## GUID Partition Table (GPT) specific instructions

On a BIOS/[GPT](../Partitioning.md#guid-partition-table) configuration, a [BIOS boot partition](https://www.gnu.org/software/grub/manual/grub/html_node/BIOS-installation.html#BIOS-installation) is required. GRUB embeds its `core.img` into this partition.

> **Note:**
> - Before attempting this method keep in mind that not all systems will be able to support this partitioning scheme. Read more on [Partitioning#GUID Partition Table](../Partitioning.md#guid-partition-table).
> - The BIOS boot partition is only needed by GRUB on a BIOS/GPT setup. On a BIOS/MBR setup, GRUB uses the post-MBR gap for the embedding the `core.img`. On GPT, however, there is no guaranteed unused space before the first partition.
> - For [UEFI](../Unified_Extensible_Firmware_Interface.md) systems this extra partition is not required, since no embedding of boot sectors takes place in that case. However, UEFI systems still require an [EFI system partition](../EFI_system_partition.md).

Create a mebibyte partition (`+1M` with *fdisk* or *gdisk*) on the disk with no file system and with partition type GUID `21686148-6449-6E6F-744E-656564454649`.

- [fdisk](../Fdisk.md): Create a partition and use the `t` command to [change its partition type](../Fdisk.md#change-partition-type) to `BIOS boot`.
- [gdisk](../GPT_fdisk.md): Create a partition with partition type `ef02`.
- [GNU Parted](../Parted.md): Create a partition and set the `bios_grub` flag on it.

This partition can be in any position order but has to be on the first 2 TiB of the disk. This partition needs to be created before GRUB installation. When the partition is ready, install the boot loader as per the instructions below.

The space before the first partition can also be used as the BIOS boot partition though it will be out of GPT alignment specification. Since the partition will not be regularly accessed performance issues can be disregarded, though some disk utilities will display a warning about it. In *fdisk* or *gdisk* create a new partition starting at sector 34 and spanning to 2047 and set the type. To have the viewable partitions begin at the base consider adding this partition last.

## Master Boot Record (MBR) specific instructions

Usually the post-MBR gap (after the 512 byte [MBR](../Partitioning.md#master-boot-record) region and before the start of the first partition) in many MBR partitioned systems is 31 KiB when DOS compatibility cylinder alignment issues are satisfied in the partition table. However a post-MBR gap of about 1 to 2 MiB is recommended to provide sufficient room for embedding GRUB's `core.img` ([FS#24103](https://bugs.archlinux.org/task/24103)). It is advisable to use a partitioning tool that supports 1 MiB [partition alignment](../Partitioning.md#partition-alignment) to obtain this space as well as to satisfy other non-512-byte-sector issues (which are unrelated to embedding of `core.img`).

## Installation

[Install](../Help/Reading.md#installation-of-packages) the [grub](https://archlinux.org/packages/?name=grub) package. (It will replace [grub-legacy](https://aur.archlinux.org/packages/grub-legacy/) (AUR) if that is already installed.) Then do:

```
# grub-install --target=i386-pc /dev/sdX
```

where `i386-pc` is deliberately used regardless of your actual architecture, and `/dev/sdX` is the **disk** (**not a partition**) where GRUB is to be installed. For example `/dev/sda` or `/dev/nvme0n1`, or `/dev/mmcblk0`. See [Device file#Block device names](../Device_file.md#block-device-names) for a description of the block device naming scheme.

Now you must [generate the main configuration file](configuration.md#generate-the-main-configuration-file).

If you use [LVM](../LVM.md) for your `/boot`, you can install GRUB on multiple physical disks.

> **Tip:** See [/Tips and tricks#Alternative installation methods](Tips_and_tricks.md#alternative-installation-methods) for other ways to install GRUB, such as to a USB stick.

See [grub-install(8)](https://man.archlinux.org/man/grub-install.8) and [GRUB Manual](https://www.gnu.org/software/grub/manual/grub/html_node/BIOS-installation.html#BIOS-installation) for more details on the `grub-install` command.
