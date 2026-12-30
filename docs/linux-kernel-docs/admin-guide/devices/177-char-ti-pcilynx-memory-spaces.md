---
title: "Linux allocated devices (4.x+ version): 177 char: TI PCILynx memory spaces"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=177%20char,-TI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 177 char: TI PCILynx memory spaces

```
177 char       TI PCILynx memory spaces
                 0 = /dev/pcilynx/aux0  AUX space of first PCILynx card
                   ...
                15 = /dev/pcilynx/aux15 AUX space of 16th PCILynx card
                16 = /dev/pcilynx/rom0  ROM space of first PCILynx card
                   ...
                31 = /dev/pcilynx/rom15 ROM space of 16th PCILynx card
                32 = /dev/pcilynx/ram0  RAM space of first PCILynx card
                   ...
                47 = /dev/pcilynx/ram15 RAM space of 16th PCILynx card
```
