---
title: "Linux allocated devices (4.x+ version): 144 char: Encapsulated PPP"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=144%20char,-Encapsulated"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 144 char: Encapsulated PPP

```
144 char       Encapsulated PPP
                 0 = /dev/pppox0       First PPP over Ethernet
                   ...
                63 = /dev/pppox63      64th PPP over Ethernet

               This is primarily used for ADSL.

               The SST 5136-DN DeviceNet interface driver has been
               relocated to major 183 due to an unfortunate conflict.
```
