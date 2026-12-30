---
title: "Linux allocated devices (4.x+ version): 134 block: SCSI disk devices (224-239)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=134%20block,-SCSI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 134 block: SCSI disk devices (224-239)

```
134 block       SCSI disk devices (224-239)
                  0 = /dev/sdhq         225th SCSI disk whole disk
                 16 = /dev/sdhr         226th SCSI disk whole disk
                 32 = /dev/sdhs         227th SCSI disk whole disk
                   ...
                240 = /dev/sdif         240th SCSI disk whole disk

               Partitions are handled in the same way as for IDE
               disks (see major number 3) except that the limit on
               partitions is 15.
```
