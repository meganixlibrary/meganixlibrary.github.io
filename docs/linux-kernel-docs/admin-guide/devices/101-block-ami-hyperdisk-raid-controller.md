---
title: "Linux allocated devices (4.x+ version): 101 block: AMI HyperDisk RAID controller"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=101%20block,-AMI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 101 block: AMI HyperDisk RAID controller

```
101 block      AMI HyperDisk RAID controller
                 0 = /dev/amiraid/ar0  First array whole disk
                16 = /dev/amiraid/ar1  Second array whole disk
                   ...
               240 = /dev/amiraid/ar15 16th array whole disk

               For each device, partitions are added as:
                 0 = /dev/amiraid/ar?    Whole disk
                 1 = /dev/amiraid/ar?p1  First partition
                 2 = /dev/amiraid/ar?p2  Second partition
                   ...
                15 = /dev/amiraid/ar?p15 15th partition
```
