---
title: "Linux allocated devices (4.x+ version): 202 block: Xen Virtual Block Device"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=202%20block,-Xen"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 202 block: Xen Virtual Block Device

```
202 block      Xen Virtual Block Device
                 0 = /dev/xvda       First Xen VBD whole disk
                 16 = /dev/xvdb      Second Xen VBD whole disk
                 32 = /dev/xvdc      Third Xen VBD whole disk
                   ...
                 240 = /dev/xvdp     Sixteenth Xen VBD whole disk

               Partitions are handled in the same way as for IDE
               disks (see major number 3) except that the limit on
               partitions is 15.
```
