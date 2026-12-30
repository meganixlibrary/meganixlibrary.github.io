---
title: "Linux allocated devices (4.x+ version): 33 block: Third IDE hard disk/CD-ROM interface"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=33%20block,-Third"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 33 block: Third IDE hard disk/CD-ROM interface

```
33 block      Third IDE hard disk/CD-ROM interface
                0 = /dev/hde          Master: whole disk (or CD-ROM)
               64 = /dev/hdf          Slave: whole disk (or CD-ROM)

              Partitions are handled the same way as for the first
              interface (see major number 3).
```
