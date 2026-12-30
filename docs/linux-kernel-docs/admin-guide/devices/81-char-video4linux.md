---
title: "Linux allocated devices (4.x+ version): 81 char: video4linux"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=81%20char,-video4linux"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 81 char: video4linux

```
81 char       video4linux
                0 = /dev/video0       Video capture/overlay device
                  ...
               63 = /dev/video63      Video capture/overlay device
               64 = /dev/radio0       Radio device
                  ...
              127 = /dev/radio63      Radio device
              128 = /dev/swradio0     Software Defined Radio device
                  ...
              191 = /dev/swradio63    Software Defined Radio device
              224 = /dev/vbi0         Vertical blank interrupt
                  ...
              255 = /dev/vbi31        Vertical blank interrupt

              Minor numbers are allocated dynamically unless
              CONFIG_VIDEO_FIXED_MINOR_RANGES (default n)
              configuration option is set.
```
