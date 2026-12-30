---
title: "Linux allocated devices (4.x+ version): 44 block: Flash Translation Layer (FTL) filesystems"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=44%20block,-Flash"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 44 block: Flash Translation Layer (FTL) filesystems

```
44 block      Flash Translation Layer (FTL) filesystems
                0 = /dev/ftla         FTL on first Memory Technology Device
               16 = /dev/ftlb         FTL on second Memory Technology Device
               32 = /dev/ftlc         FTL on third Memory Technology Device
                  ...
              240 = /dev/ftlp         FTL on 16th Memory Technology Device

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the partition
              limit is 15 rather than 63 per disk (same as SCSI.)
```
