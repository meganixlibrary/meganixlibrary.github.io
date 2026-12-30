---
title: "Linux allocated devices (4.x+ version): 31 block: ROM/flash memory card"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=31%20block,-ROM%2Fflash"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 31 block: ROM/flash memory card

```
31 block      ROM/flash memory card
                0 = /dev/rom0         First ROM card (rw)
                    ...
                7 = /dev/rom7         Eighth ROM card (rw)
                8 = /dev/rrom0        First ROM card (ro)
                  ...
               15 = /dev/rrom7        Eighth ROM card (ro)
               16 = /dev/flash0       First flash memory card (rw)
                  ...
               23 = /dev/flash7       Eighth flash memory card (rw)
               24 = /dev/rflash0      First flash memory card (ro)
                  ...
               31 = /dev/rflash7      Eighth flash memory card (ro)

              The read-write (rw) devices support back-caching
              written data in RAM, as well as writing to flash RAM
              devices.  The read-only devices (ro) support reading
              only.
```
