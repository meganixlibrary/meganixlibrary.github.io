---
title: "Linux allocated devices (4.x+ version): 179 block: MMC block devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=179%20block,-MMC"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 179 block: MMC block devices

```
179 block       MMC block devices
                 0 = /dev/mmcblk0      First SD/MMC card
                 1 = /dev/mmcblk0p1    First partition on first MMC card
                 8 = /dev/mmcblk1      Second SD/MMC card
                   ...

               The start of next SD/MMC card can be configured with
               CONFIG_MMC_BLOCK_MINORS, or overridden at boot/modprobe
               time using the mmcblk.perdev_minors option. That would
               bump the offset between each card to be the configured
               value instead of the default 8.
```
