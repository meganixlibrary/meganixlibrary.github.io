---
title: "GRUB"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GRUB"
license: "GFDL-1.3-or-later"
aliases: ["GRUB2", "Grub"]
categories: ["Boot loaders", "GNU"]
revision: 887250
updated: "2026-10-08"
---

# GRUB

**Related articles**

- [/EFI examples](GRUB/EFI_examples.md)
- [/Tips and tricks](GRUB/Tips_and_tricks.md)
- [Arch boot process](Arch_boot_process.md)
- [GRUB Legacy](GRUB_Legacy.md)
- [GUID Partition Table](Partitioning.md#guid-partition-table)
- [Master Boot Record](Partitioning.md#master-boot-record)
- [Multiboot USB drive](Multiboot_USB_drive.md)
- [Unified Extensible Firmware Interface](Unified_Extensible_Firmware_Interface.md)

[GRUB](https://en.wikipedia.org/wiki/GNU_GRUB) (**GR**and **U**nified **B**ootloader) is a [boot loader](Arch_boot_process.md#boot-loader). The current [GRUB](https://www.gnu.org/software/grub/) is also referred to as **GRUB 2**. The original GRUB, or [GRUB Legacy](GRUB_Legacy.md), corresponds to versions 0.9x. This page exclusively describes GRUB 2.

> **Note:** In the entire article `esp` denotes the mount point of the [EFI system partition](EFI_system_partition.md) aka ESP.

## Parts of this page

- [Supported file systems](GRUB/supported-file-systems.md)
- [UEFI systems](GRUB/uefi-systems.md)
- [BIOS systems](GRUB/bios-systems.md)
- [Configuration](GRUB/configuration.md)
- [Using the command shell](GRUB/using-the-command-shell.md)
- [GRUB removal](GRUB/grub-removal.md)
- [Troubleshooting](GRUB/troubleshooting.md)
- [See also](GRUB/see-also.md)
