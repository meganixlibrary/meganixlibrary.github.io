---
title: "Linux allocated devices (4.x+ version): 98 block: User-mode virtual block device"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=98%20block,-User%2Dmode"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 98 block: User-mode virtual block device

```
98 block      User-mode virtual block device
                0 = /dev/ubda         First user-mode block device
               16 = /dev/ubdb         Second user-mode block device
                  ...

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the limit on
              partitions is 15.

              This device is used by the user-mode virtual kernel port.
```
