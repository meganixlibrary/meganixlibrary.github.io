---
title: "Linux allocated devices (4.x+ version): 3 block: First MFM, RLL and IDE hard disk/CD-ROM interface"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=3%20block,-First"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 3 block: First MFM, RLL and IDE hard disk/CD-ROM interface

```
3 block      First MFM, RLL and IDE hard disk/CD-ROM interface
               0 = /dev/hda          Master: whole disk (or CD-ROM)
              64 = /dev/hdb          Slave: whole disk (or CD-ROM)

             For partitions, add to the whole disk device number:
               0 = /dev/hd?          Whole disk
               1 = /dev/hd?1         First partition
               2 = /dev/hd?2         Second partition
                 ...
              63 = /dev/hd?63        63rd partition

             For Linux/i386, partitions 1-4 are the primary
             partitions, and 5 and above are logical partitions.
             Other versions of Linux use partitioning schemes
             appropriate to their respective architectures.
```
