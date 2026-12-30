---
title: "Linux allocated devices (4.x+ version): 112 char: ISI serial card"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=112%20char,-ISI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 112 char: ISI serial card

```
112 char       ISI serial card
                 0 = /dev/ttyM0        First ISI port
                 1 = /dev/ttyM1        Second ISI port
                   ...

               There is currently a device-naming conflict between
               these and PAM multimodems (major 78).
```
