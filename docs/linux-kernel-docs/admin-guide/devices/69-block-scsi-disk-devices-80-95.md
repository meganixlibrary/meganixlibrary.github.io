---
title: "Linux allocated devices (4.x+ version): 69 block: SCSI disk devices (80-95)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=69%20block,-SCSI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 69 block: SCSI disk devices (80-95)

```
69 block      SCSI disk devices (80-95)
                0 = /dev/sdcc         81st SCSI disk whole disk
               16 = /dev/sdcd         82nd SCSI disk whole disk
               32 = /dev/sdce         83th SCSI disk whole disk
                  ...
              240 = /dev/sdcr         96th SCSI disk whole disk

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the limit on
              partitions is 15.
```
