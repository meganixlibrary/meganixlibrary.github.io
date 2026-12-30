---
title: "Linux allocated devices (4.x+ version): 106 block: Compaq Next Generation Drive Array, third controller"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=106%20block,-Compaq"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 106 block: Compaq Next Generation Drive Array, third controller

```
106 block      Compaq Next Generation Drive Array, third controller
                 0 = /dev/cciss/c2d0   First logical drive, whole disk
                16 = /dev/cciss/c2d1   Second logical drive, whole disk
                   ...
               240 = /dev/cciss/c2d15  16th logical drive, whole disk

               Partitions are handled the same way as for Mylex
               DAC960 (see major number 48) except that the limit on
               partitions is 15.
```
