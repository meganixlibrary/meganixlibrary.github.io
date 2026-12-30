---
title: "Linux allocated devices (4.x+ version): 194 char: linVideoStreams (LINVS)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=194%20char,-linVideoStreams"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 194 char: linVideoStreams (LINVS)

```
194 char       linVideoStreams (LINVS)
                 0 = /dev/mvideo/status0       Video compression status
                 1 = /dev/mvideo/stream0       Video stream
                 2 = /dev/mvideo/frame0        Single compressed frame
                 3 = /dev/mvideo/rawframe0     Raw uncompressed frame
                 4 = /dev/mvideo/codec0        Direct codec access
                 5 = /dev/mvideo/video4linux0  Video4Linux compatibility

                16 = /dev/mvideo/status1       Second device
                   ...
                32 = /dev/mvideo/status2       Third device
                   ...
                   ...
               240 = /dev/mvideo/status15      16th device
                   ...
```
