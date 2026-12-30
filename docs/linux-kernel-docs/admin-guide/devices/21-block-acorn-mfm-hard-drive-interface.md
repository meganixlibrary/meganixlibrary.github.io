---
title: "Linux allocated devices (4.x+ version): 21 block: Acorn MFM hard drive interface"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=21%20block,-Acorn"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 21 block: Acorn MFM hard drive interface

```
21 block      Acorn MFM hard drive interface
                0 = /dev/mfma         First MFM drive whole disk
               64 = /dev/mfmb         Second MFM drive whole disk

              This device is used on the ARM-based Acorn RiscPC.
              Partitions are handled the same way as for IDE disks
              (see major number 3).
```
