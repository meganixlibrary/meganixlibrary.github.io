---
title: "Linux allocated devices (4.x+ version): 59 block: Generic PDA filesystem device"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=59%20block,-Generic"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 59 block: Generic PDA filesystem device

```
59 block      Generic PDA filesystem device
                0 = /dev/pda0         First PDA device
                1 = /dev/pda1         Second PDA device
                  ...

              The pda devices are used to mount filesystems on
              remote pda's (basically slow handheld machines with
              proprietary OS's and limited memory and storage
              running small fs translation drivers) through serial /
              IRDA / parallel links.

              NAMING CONFLICT -- PROPOSED REVISED NAME /dev/rpda0 etc
```
