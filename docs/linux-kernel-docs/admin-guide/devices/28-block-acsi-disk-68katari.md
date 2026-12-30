---
title: "Linux allocated devices (4.x+ version): 28 block: ACSI disk (68k/Atari)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=28%20block,-ACSI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 28 block: ACSI disk (68k/Atari)

```
28 block      ACSI disk (68k/Atari)
                0 = /dev/ada          First ACSI disk whole disk
               16 = /dev/adb          Second ACSI disk whole disk
               32 = /dev/adc          Third ACSI disk whole disk
                  ...
              240 = /dev/adp          16th ACSI disk whole disk

              Partitions are handled in the same way as for IDE
              disks (see major number 3) except that the limit on
              partitions is 15, like SCSI.
```
