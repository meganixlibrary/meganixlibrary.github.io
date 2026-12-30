---
title: "Linux allocated devices (4.x+ version): 8 block: SCSI disk devices (0-15)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=8%20block,-SCSI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 8 block: SCSI disk devices (0-15)

```
8 block      SCSI disk devices (0-15)
               0 = /dev/sda          First SCSI disk whole disk
              16 = /dev/sdb          Second SCSI disk whole disk
              32 = /dev/sdc          Third SCSI disk whole disk
                 ...
             240 = /dev/sdp          Sixteenth SCSI disk whole disk

             Partitions are handled in the same way as for IDE
             disks (see major number 3) except that the limit on
             partitions is 15.
```
