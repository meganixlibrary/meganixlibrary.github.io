---
title: "Linux allocated devices (4.x+ version): 65 block: SCSI disk devices (16-31)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=65%20block,-SCSI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 65 block: SCSI disk devices (16-31)

```
65 block      SCSI disk devices (16-31)
                0 = /dev/sdq          17th SCSI disk whole disk
               16 = /dev/sdr          18th SCSI disk whole disk
               32 = /dev/sds          19th SCSI disk whole disk
                  ...
              240 = /dev/sdaf         32nd SCSI disk whole disk

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the limit on
              partitions is 15.
```
