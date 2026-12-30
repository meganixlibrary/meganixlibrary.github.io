---
title: "btrfs(5): BOOTLOADER SUPPORT"
source: "btrfs-docs"
url: "https://btrfs.readthedocs.io/en/latest/btrfs-man5.html#bootloader-support"
license: "GPL-2.0-only"
part_of: "btrfs-man5.md"
---

# btrfs(5): BOOTLOADER SUPPORT

GRUB2 (<https://www.gnu.org/software/grub>) has the most advanced support of booting from BTRFS with respect to features.

U-Boot (<https://www.denx.de/wiki/U-Boot/>) has decent support for booting but not all BTRFS features are implemented, check the documentation.

In general, the first 1MiB on each device is unused with the exception of primary superblock that is on the offset 64KiB and spans 4KiB. The rest can be freely used by bootloaders or for other system information. Note that booting from a filesystem on [zoned device](../Zoned-mode.md) is not supported.
