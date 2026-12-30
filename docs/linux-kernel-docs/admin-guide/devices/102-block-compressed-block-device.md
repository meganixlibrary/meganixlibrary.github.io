---
title: "Linux allocated devices (4.x+ version): 102 block: Compressed block device"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=102%20block,-Compressed"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 102 block: Compressed block device

```
102 block      Compressed block device
                 0 = /dev/cbd/a        First compressed block device, whole device
                16 = /dev/cbd/b        Second compressed block device, whole device
                   ...
               240 = /dev/cbd/p        16th compressed block device, whole device

               Partitions are handled in the same way as for IDE
               disks (see major number 3) except that the limit on
               partitions is 15.
```
