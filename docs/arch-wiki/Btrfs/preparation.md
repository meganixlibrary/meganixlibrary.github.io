---
title: "Btrfs: Preparation"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Btrfs#Preparation"
license: "GFDL-1.3-or-later"
categories: ["File systems"]
revision: 887521
updated: "2026-10-11"
part_of: "Btrfs.md"
---

# Btrfs: Preparation

For user space utilities, [install](../Help/Reading.md#installation-of-packages) the [btrfs-progs](https://archlinux.org/packages/?name=btrfs-progs) package that is required for basic operations.

If you need to boot from a Btrfs file system (i.e., your kernel and initramfs reside on a Btrfs partition), check if your [boot loader](../Arch_boot_process.md#boot-loader) supports Btrfs.
