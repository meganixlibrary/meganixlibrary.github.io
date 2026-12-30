---
title: "Linux allocated devices (4.x+ version): 6 char: Parallel printer devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=6%20char,-Parallel"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 6 char: Parallel printer devices

```
6 char       Parallel printer devices
               0 = /dev/lp0          Parallel printer on parport0
               1 = /dev/lp1          Parallel printer on parport1
                 ...

             Current Linux kernels no longer have a fixed mapping
             between parallel ports and I/O addresses.  Instead,
             they are redirected through the parport multiplex layer.
```
