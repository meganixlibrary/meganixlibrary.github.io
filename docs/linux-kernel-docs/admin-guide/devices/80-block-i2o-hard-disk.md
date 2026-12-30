---
title: "Linux allocated devices (4.x+ version): 80 block: I2O hard disk"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=80%20block,-I2O"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 80 block: I2O hard disk

```
80 block      I2O hard disk
                0 = /dev/i2o/hda      First I2O hard disk, whole disk
               16 = /dev/i2o/hdb      Second I2O hard disk, whole disk
                  ...
              240 = /dev/i2o/hdp      16th I2O hard disk, whole disk

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the limit on
              partitions is 15.
```
