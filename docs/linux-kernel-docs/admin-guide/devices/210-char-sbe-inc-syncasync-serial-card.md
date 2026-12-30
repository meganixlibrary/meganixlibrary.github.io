---
title: "Linux allocated devices (4.x+ version): 210 char: SBE, Inc. sync/async serial card"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=210%20char,-SBE%2C"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 210 char: SBE, Inc. sync/async serial card

```
210 char       SBE, Inc. sync/async serial card
                 0 = /dev/sbei/wxcfg0          Configuration device for board 0
                 1 = /dev/sbei/dld0            Download device for board 0
                 2 = /dev/sbei/wan00           WAN device, port 0, board 0
                 3 = /dev/sbei/wan01           WAN device, port 1, board 0
                 4 = /dev/sbei/wan02           WAN device, port 2, board 0
                 5 = /dev/sbei/wan03           WAN device, port 3, board 0
                 6 = /dev/sbei/wanc00          WAN clone device, port 0, board 0
                 7 = /dev/sbei/wanc01          WAN clone device, port 1, board 0
                 8 = /dev/sbei/wanc02          WAN clone device, port 2, board 0
                 9 = /dev/sbei/wanc03          WAN clone device, port 3, board 0
                10 = /dev/sbei/wxcfg1          Configuration device for board 1
                11 = /dev/sbei/dld1            Download device for board 1
                12 = /dev/sbei/wan10           WAN device, port 0, board 1
                13 = /dev/sbei/wan11           WAN device, port 1, board 1
                14 = /dev/sbei/wan12           WAN device, port 2, board 1
                15 = /dev/sbei/wan13           WAN device, port 3, board 1
                16 = /dev/sbei/wanc10          WAN clone device, port 0, board 1
                17 = /dev/sbei/wanc11          WAN clone device, port 1, board 1
                18 = /dev/sbei/wanc12          WAN clone device, port 2, board 1
                19 = /dev/sbei/wanc13          WAN clone device, port 3, board 1
                   ...

               Yes, each board is really spaced 10 (decimal) apart.
```
