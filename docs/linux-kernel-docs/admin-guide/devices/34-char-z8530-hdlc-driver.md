---
title: "Linux allocated devices (4.x+ version): 34 char: Z8530 HDLC driver"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=34%20char,-Z8530"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 34 char: Z8530 HDLC driver

```
34 char       Z8530 HDLC driver
                0 = /dev/scc0         First Z8530, first port
                1 = /dev/scc1         First Z8530, second port
                2 = /dev/scc2         Second Z8530, first port
                3 = /dev/scc3         Second Z8530, second port
                  ...

              In a previous version these devices were named
              /dev/sc1 for /dev/scc0, /dev/sc2 for /dev/scc1, and so
              on.
```
