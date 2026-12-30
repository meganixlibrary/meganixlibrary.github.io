---
title: "Linux allocated devices (4.x+ version): 114 block: IDE BIOS powered software RAID interfaces such as the"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=114%20block,-IDE"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 114 block: IDE BIOS powered software RAID interfaces such as the

```
114 block       IDE BIOS powered software RAID interfaces such as the
               Promise Fastrak

                  0 = /dev/ataraid/d0
                  1 = /dev/ataraid/d0p1
                  2 = /dev/ataraid/d0p2
                 ...
                 16 = /dev/ataraid/d1
                 17 = /dev/ataraid/d1p1
                 18 = /dev/ataraid/d1p2
                 ...
                255 = /dev/ataraid/d15p15

               Partitions are handled in the same way as for IDE
               disks (see major number 3) except that the limit on
               partitions is 15.
```
