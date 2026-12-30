---
title: "Linux allocated devices (4.x+ version): 221 char: VME bus"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=221%20char,-VME"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 221 char: VME bus

```
221 char       VME bus
                 0 = /dev/bus/vme/m0           First master image
                 1 = /dev/bus/vme/m1           Second master image
                 2 = /dev/bus/vme/m2           Third master image
                 3 = /dev/bus/vme/m3           Fourth master image
                 4 = /dev/bus/vme/s0           First slave image
                 5 = /dev/bus/vme/s1           Second slave image
                 6 = /dev/bus/vme/s2           Third slave image
                 7 = /dev/bus/vme/s3           Fourth slave image
                 8 = /dev/bus/vme/ctl          Control

               It is expected that all VME bus drivers will use the
               same interface.  For interface documentation see
               http://www.vmelinux.org/.
```
