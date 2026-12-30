---
title: "Linux allocated devices (4.x+ version): 112 block: IBM iSeries virtual disk"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=112%20block,-IBM"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 112 block: IBM iSeries virtual disk

```
112 block      IBM iSeries virtual disk
                 0 = /dev/iseries/vda  First virtual disk, whole disk
                 8 = /dev/iseries/vdb  Second virtual disk, whole disk
                   ...
               200 = /dev/iseries/vdz  26th virtual disk, whole disk
               208 = /dev/iseries/vdaa 27th virtual disk, whole disk
                   ...
               248 = /dev/iseries/vdaf 32nd virtual disk, whole disk

               Partitions are handled in the same way as for IDE
               disks (see major number 3) except that the limit on
               partitions is 7.
```
