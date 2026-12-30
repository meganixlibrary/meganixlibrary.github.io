---
title: "GRUB: Supported file systems"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GRUB#Supported_file_systems"
license: "GFDL-1.3-or-later"
aliases: ["GRUB2", "Grub"]
categories: ["Boot loaders", "GNU"]
revision: 887250
updated: "2026-10-08"
part_of: "GRUB.md"
---

# GRUB: Supported file systems

GRUB bundles its own support for [multiple file systems](https://www.gnu.org/software/grub/manual/grub/html_node/Features.html#Features), notably [FAT32](../FAT.md), [ext4](../Ext4.md), [Btrfs](../Btrfs.md) or [XFS](../XFS.md). See [#Unsupported file systems](troubleshooting.md#unsupported-file-systems) for some caveats.

> **Warning:** File systems can get new features not yet supported by GRUB, making them unsuitable for `/boot` unless disabling incompatible features. This can be typically avoided by using a separate [/boot partition](../Partitioning.md#boot) with a universally supported file system such as [FAT32](../FAT.md).
