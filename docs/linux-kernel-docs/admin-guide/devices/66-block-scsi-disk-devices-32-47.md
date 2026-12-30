---
title: "Linux allocated devices (4.x+ version): 66 block: SCSI disk devices (32-47)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=66%20block,-SCSI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 66 block: SCSI disk devices (32-47)

```
66 block      SCSI disk devices (32-47)
                0 = /dev/sdag         33th SCSI disk whole disk
               16 = /dev/sdah         34th SCSI disk whole disk
               32 = /dev/sdai         35th SCSI disk whole disk
                  ...
              240 = /dev/sdav         48nd SCSI disk whole disk

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the limit on
              partitions is 15.
```
