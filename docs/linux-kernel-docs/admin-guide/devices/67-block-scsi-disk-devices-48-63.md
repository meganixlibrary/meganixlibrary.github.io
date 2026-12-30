---
title: "Linux allocated devices (4.x+ version): 67 block: SCSI disk devices (48-63)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=67%20block,-SCSI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 67 block: SCSI disk devices (48-63)

```
67 block      SCSI disk devices (48-63)
                0 = /dev/sdaw         49th SCSI disk whole disk
               16 = /dev/sdax         50th SCSI disk whole disk
               32 = /dev/sday         51st SCSI disk whole disk
                  ...
              240 = /dev/sdbl         64th SCSI disk whole disk

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the limit on
              partitions is 15.
```
