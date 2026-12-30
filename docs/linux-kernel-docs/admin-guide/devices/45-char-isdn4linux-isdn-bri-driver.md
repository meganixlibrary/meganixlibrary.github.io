---
title: "Linux allocated devices (4.x+ version): 45 char: isdn4linux ISDN BRI driver"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=45%20char,-isdn4linux"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 45 char: isdn4linux ISDN BRI driver

```
45 char       isdn4linux ISDN BRI driver
                0 = /dev/isdn0        First virtual B channel raw data
                  ...
               63 = /dev/isdn63       64th virtual B channel raw data
               64 = /dev/isdnctrl0    First channel control/debug
                  ...
              127 = /dev/isdnctrl63   64th channel control/debug

              128 = /dev/ippp0        First SyncPPP device
                  ...
              191 = /dev/ippp63       64th SyncPPP device

              255 = /dev/isdninfo     ISDN monitor interface
```
