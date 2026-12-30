---
title: "Linux allocated devices (4.x+ version): 201 block: Veritas VxVM dynamic multipathing driver"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=201%20block,-Veritas"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 201 block: Veritas VxVM dynamic multipathing driver

```
201 block      Veritas VxVM dynamic multipathing driver
                 0 = /dev/vx/dmp/*             First multipath device
                 1 = /dev/vx/dmp/*             Second multipath device
                   ...

               The namespace in these directories is maintained by
               the user space VxVM software.
```
