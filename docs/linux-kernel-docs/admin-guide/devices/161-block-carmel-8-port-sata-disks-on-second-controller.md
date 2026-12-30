---
title: "Linux allocated devices (4.x+ version): 161 block: Carmel 8-port SATA Disks on Second Controller"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=161%20block,-Carmel"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 161 block: Carmel 8-port SATA Disks on Second Controller

```
161 block       Carmel 8-port SATA Disks on Second Controller
                 0 = /dev/carmel/8     SATA disk 8 whole disk
                 1 = /dev/carmel/8p1   SATA disk 8 partition 1
                   ...
                31 = /dev/carmel/8p31  SATA disk 8 partition 31

                32 = /dev/carmel/9     SATA disk 9 whole disk
                64 = /dev/carmel/10    SATA disk 10 whole disk
                   ...
               224 = /dev/carmel/15    SATA disk 15 whole disk

               Partitions are handled in the same way as for IDE
               disks (see major number 3) except that the limit on
               partitions is 31.
```
