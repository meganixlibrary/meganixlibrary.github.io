---
title: "Linux allocated devices (4.x+ version): 92 block: PPDD encrypted disk driver"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=92%20block,-PPDD"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 92 block: PPDD encrypted disk driver

```
92 block      PPDD encrypted disk driver
                0 = /dev/ppdd0        First encrypted disk
                1 = /dev/ppdd1        Second encrypted disk
                  ...

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the limit on
              partitions is 15.
```
