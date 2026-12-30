---
title: "Linux allocated devices (4.x+ version): 7 block: Loopback devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=7%20block,-Loopback"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 7 block: Loopback devices

```
7 block      Loopback devices
               0 = /dev/loop0        First loop device
               1 = /dev/loop1        Second loop device
                 ...

             The loop devices are used to mount filesystems not
             associated with block devices.  The binding to the
             loop devices is handled by mount(8) or losetup(8).
```
