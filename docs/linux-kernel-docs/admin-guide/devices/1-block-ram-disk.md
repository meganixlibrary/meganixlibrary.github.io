---
title: "Linux allocated devices (4.x+ version): 1 block: RAM disk"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=1%20block,-RAM"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 1 block: RAM disk

```
1 block      RAM disk
               0 = /dev/ram0         First RAM disk
               1 = /dev/ram1         Second RAM disk
                 ...
             250 = /dev/initrd       Initial RAM disk

             Older kernels had /dev/ramdisk (1, 1) here.
             /dev/initrd refers to a RAM disk which was preloaded
             by the boot loader; newer kernels use /dev/ram0 for
             the initrd.
```
