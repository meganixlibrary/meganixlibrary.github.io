---
title: "Linux allocated devices (4.x+ version): 71 block: SCSI disk devices (112-127)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=71%20block,-SCSI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 71 block: SCSI disk devices (112-127)

```
71 block      SCSI disk devices (112-127)
                0 = /dev/sddi         113th SCSI disk whole disk
               16 = /dev/sddj         114th SCSI disk whole disk
               32 = /dev/sddk         115th SCSI disk whole disk
                  ...
              240 = /dev/sddx         128th SCSI disk whole disk

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the limit on
              partitions is 15.
```
