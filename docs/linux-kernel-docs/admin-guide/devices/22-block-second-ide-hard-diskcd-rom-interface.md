---
title: "Linux allocated devices (4.x+ version): 22 block: Second IDE hard disk/CD-ROM interface"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=22%20block,-Second"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 22 block: Second IDE hard disk/CD-ROM interface

```
22 block      Second IDE hard disk/CD-ROM interface
                0 = /dev/hdc          Master: whole disk (or CD-ROM)
               64 = /dev/hdd          Slave: whole disk (or CD-ROM)

              Partitions are handled the same way as for the first
              interface (see major number 3).
```
