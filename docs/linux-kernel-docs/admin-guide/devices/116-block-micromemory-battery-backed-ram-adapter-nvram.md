---
title: "Linux allocated devices (4.x+ version): 116 block: MicroMemory battery backed RAM adapter (NVRAM)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=116%20block,-MicroMemory"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 116 block: MicroMemory battery backed RAM adapter (NVRAM)

```
116 block       MicroMemory battery backed RAM adapter (NVRAM)
               Supports 16 boards, 15 partitions each.
               Requested by neilb at cse.unsw.edu.au.

                0 = /dev/umem/d0      Whole of first board
                1 = /dev/umem/d0p1    First partition of first board
                2 = /dev/umem/d0p2    Second partition of first board
               15 = /dev/umem/d0p15   15th partition of first board

               16 = /dev/umem/d1      Whole of second board
               17 = /dev/umem/d1p1    First partition of second board
                   ...
               255= /dev/umem/d15p15  15th partition of 16th board.
```
