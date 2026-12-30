---
title: "Linux allocated devices (4.x+ version): 68 block: SCSI disk devices (64-79)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=68%20block,-SCSI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 68 block: SCSI disk devices (64-79)

```
68 block      SCSI disk devices (64-79)
                0 = /dev/sdbm         65th SCSI disk whole disk
               16 = /dev/sdbn         66th SCSI disk whole disk
               32 = /dev/sdbo         67th SCSI disk whole disk
                  ...
              240 = /dev/sdcb         80th SCSI disk whole disk

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the limit on
              partitions is 15.
```
