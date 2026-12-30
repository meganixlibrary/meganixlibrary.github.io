---
title: "Linux allocated devices (4.x+ version): 84 block: I2O hard disk"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=84%20block,-I2O"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 84 block: I2O hard disk

```
84 block      I2O hard disk
                0 = /dev/i2o/hdbm     65th I2O hard disk, whole disk
               16 = /dev/i2o/hdbn     66th I2O hard disk, whole disk
                  ...
              240 = /dev/i2o/hdcb     80th I2O hard disk, whole disk

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the limit on
              partitions is 15.
```
