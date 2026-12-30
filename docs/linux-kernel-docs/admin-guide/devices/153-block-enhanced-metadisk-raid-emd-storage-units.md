---
title: "Linux allocated devices (4.x+ version): 153 block: Enhanced Metadisk RAID (EMD) storage units"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=153%20block,-Enhanced"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 153 block: Enhanced Metadisk RAID (EMD) storage units

```
153 block      Enhanced Metadisk RAID (EMD) storage units
                 0 = /dev/emd/0        First unit
                 1 = /dev/emd/0p1      Partition 1 on First unit
                 2 = /dev/emd/0p2      Partition 2 on First unit
                   ...
                15 = /dev/emd/0p15     Partition 15 on First unit

                16 = /dev/emd/1        Second unit
                32 = /dev/emd/2        Third unit
                   ...
               240 = /dev/emd/15       Sixteenth unit

               Partitions are handled in the same way as for IDE
               disks (see major number 3) except that the limit on
               partitions is 15.
```
