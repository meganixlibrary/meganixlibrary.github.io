---
title: "Linux allocated devices (4.x+ version): 68 char: CAPI 2.0 interface"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=68%20char,-CAPI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 68 char: CAPI 2.0 interface

```
68 char       CAPI 2.0 interface
                0 = /dev/capi20       Control device
                1 = /dev/capi20.00    First CAPI 2.0 application
                2 = /dev/capi20.01    Second CAPI 2.0 application
                  ...
               20 = /dev/capi20.19    19th CAPI 2.0 application

              ISDN CAPI 2.0 driver for use with CAPI 2.0
              applications; currently supports the AVM B1 card.
```
