---
title: "Linux allocated devices (4.x+ version): 48 block: Mylex DAC960 PCI RAID controller; first controller"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=48%20block,-Mylex"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 48 block: Mylex DAC960 PCI RAID controller; first controller

```
48 block      Mylex DAC960 PCI RAID controller; first controller
                0 = /dev/rd/c0d0      First disk, whole disk
                8 = /dev/rd/c0d1      Second disk, whole disk
                  ...
              248 = /dev/rd/c0d31     32nd disk, whole disk

              For partitions add:
                0 = /dev/rd/c?d?      Whole disk
                1 = /dev/rd/c?d?p1    First partition
                  ...
                7 = /dev/rd/c?d?p7    Seventh partition
```
