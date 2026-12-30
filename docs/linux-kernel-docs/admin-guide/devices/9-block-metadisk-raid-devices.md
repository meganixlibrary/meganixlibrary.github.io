---
title: "Linux allocated devices (4.x+ version): 9 block: Metadisk (RAID) devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=9%20block,-Metadisk"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 9 block: Metadisk (RAID) devices

```
9 block      Metadisk (RAID) devices
               0 = /dev/md0          First metadisk group
               1 = /dev/md1          Second metadisk group
                 ...

             The metadisk driver is used to span a
             filesystem across multiple physical disks.
```
