---
title: "Linux allocated devices (4.x+ version): 19 block: \"Double\" compressed disk"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=19%20block,-%22Double%22"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 19 block: "Double" compressed disk

```
19 block      "Double" compressed disk
                0 = /dev/double0      First compressed disk
                  ...
                7 = /dev/double7      Eighth compressed disk
              128 = /dev/cdouble0     Mirror of first compressed disk
                  ...
              135 = /dev/cdouble7     Mirror of eighth compressed disk

              See the Double documentation for the meaning of the
              mirror devices.
```
