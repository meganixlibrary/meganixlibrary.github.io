---
title: "Linux allocated devices (4.x+ version): 86 block: I2O hard disk"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=86%20block,-I2O"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 86 block: I2O hard disk

```
86 block      I2O hard disk
                0 = /dev/i2o/hdcs     97th I2O hard disk, whole disk
               16 = /dev/i2o/hdct     98th I2O hard disk, whole disk
                  ...
              240 = /dev/i2o/hddh     112th I2O hard disk, whole disk

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the limit on
              partitions is 15.
```
