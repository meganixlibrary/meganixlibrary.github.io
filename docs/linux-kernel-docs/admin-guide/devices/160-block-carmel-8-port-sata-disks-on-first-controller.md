---
title: "Linux allocated devices (4.x+ version): 160 block: Carmel 8-port SATA Disks on First Controller"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=160%20block,-Carmel"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 160 block: Carmel 8-port SATA Disks on First Controller

```
160 block       Carmel 8-port SATA Disks on First Controller
                 0 = /dev/carmel/0     SATA disk 0 whole disk
                 1 = /dev/carmel/0p1   SATA disk 0 partition 1
                   ...
                31 = /dev/carmel/0p31  SATA disk 0 partition 31

                32 = /dev/carmel/1     SATA disk 1 whole disk
                64 = /dev/carmel/2     SATA disk 2 whole disk
                   ...
               224 = /dev/carmel/7     SATA disk 7 whole disk

               Partitions are handled in the same way as for IDE
               disks (see major number 3) except that the limit on
               partitions is 31.
```
