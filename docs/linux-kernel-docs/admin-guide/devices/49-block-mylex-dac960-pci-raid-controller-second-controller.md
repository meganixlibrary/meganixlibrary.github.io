---
title: "Linux allocated devices (4.x+ version): 49 block: Mylex DAC960 PCI RAID controller; second controller"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=49%20block,-Mylex"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 49 block: Mylex DAC960 PCI RAID controller; second controller

```
49 block      Mylex DAC960 PCI RAID controller; second controller
                0 = /dev/rd/c1d0      First disk, whole disk
                8 = /dev/rd/c1d1      Second disk, whole disk
                  ...
              248 = /dev/rd/c1d31     32nd disk, whole disk

              Partitions are handled as for major 48.
```
