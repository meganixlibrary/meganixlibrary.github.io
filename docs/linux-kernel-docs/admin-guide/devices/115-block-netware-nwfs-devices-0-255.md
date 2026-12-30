---
title: "Linux allocated devices (4.x+ version): 115 block: NetWare (NWFS) Devices (0-255)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=115%20block,-NetWare"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 115 block: NetWare (NWFS) Devices (0-255)

```
115 block       NetWare (NWFS) Devices (0-255)

               The NWFS (NetWare) devices are used to present a
               collection of NetWare Mirror Groups or NetWare
               Partitions as a logical storage segment for
               use in mounting NetWare volumes.  A maximum of
                256 NetWare volumes can be supported in a single
               machine.

               http://cgfa.telepac.pt/ftp2/kernel.org/linux/kernel/people/jmerkey/nwfs/

                0 = /dev/nwfs/v0    First NetWare (NWFS) Logical Volume
                1 = /dev/nwfs/v1    Second NetWare (NWFS) Logical Volume
                2 = /dev/nwfs/v2    Third NetWare (NWFS) Logical Volume
                     ...
                255 = /dev/nwfs/v255    Last NetWare (NWFS) Logical Volume
```
