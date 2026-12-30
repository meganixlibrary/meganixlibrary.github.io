---
title: "Linux allocated devices (4.x+ version): 70 block: SCSI disk devices (96-111)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=70%20block,-SCSI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 70 block: SCSI disk devices (96-111)

```
70 block      SCSI disk devices (96-111)
                0 = /dev/sdcs         97th SCSI disk whole disk
               16 = /dev/sdct         98th SCSI disk whole disk
               32 = /dev/sdcu         99th SCSI disk whole disk
                  ...
              240 = /dev/sddh         112nd SCSI disk whole disk

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the limit on
              partitions is 15.
```
