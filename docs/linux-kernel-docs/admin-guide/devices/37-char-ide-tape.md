---
title: "Linux allocated devices (4.x+ version): 37 char: IDE tape"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=37%20char,-IDE"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 37 char: IDE tape

```
37 char       IDE tape
                0 = /dev/ht0          First IDE tape
                1 = /dev/ht1          Second IDE tape
                  ...
              128 = /dev/nht0         First IDE tape, no rewind-on-close
              129 = /dev/nht1         Second IDE tape, no rewind-on-close
                  ...

              Currently, only one IDE tape drive is supported.
```
