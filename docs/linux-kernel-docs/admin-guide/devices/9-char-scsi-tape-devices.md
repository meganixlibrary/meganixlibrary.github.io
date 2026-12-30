---
title: "Linux allocated devices (4.x+ version): 9 char: SCSI tape devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=9%20char,-SCSI"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 9 char: SCSI tape devices

```
9 char       SCSI tape devices
               0 = /dev/st0          First SCSI tape, mode 0
               1 = /dev/st1          Second SCSI tape, mode 0
                 ...
              32 = /dev/st0l         First SCSI tape, mode 1
              33 = /dev/st1l         Second SCSI tape, mode 1
                 ...
              64 = /dev/st0m         First SCSI tape, mode 2
              65 = /dev/st1m         Second SCSI tape, mode 2
                 ...
              96 = /dev/st0a         First SCSI tape, mode 3
              97 = /dev/st1a         Second SCSI tape, mode 3
                   ...
             128 = /dev/nst0         First SCSI tape, mode 0, no rewind
             129 = /dev/nst1         Second SCSI tape, mode 0, no rewind
                 ...
             160 = /dev/nst0l        First SCSI tape, mode 1, no rewind
             161 = /dev/nst1l        Second SCSI tape, mode 1, no rewind
                 ...
             192 = /dev/nst0m        First SCSI tape, mode 2, no rewind
             193 = /dev/nst1m        Second SCSI tape, mode 2, no rewind
                 ...
             224 = /dev/nst0a        First SCSI tape, mode 3, no rewind
             225 = /dev/nst1a        Second SCSI tape, mode 3, no rewind
                 ...

             "No rewind" refers to the omission of the default
             automatic rewind on device close.  The MTREW or MTOFFL
             ioctl()'s can be used to rewind the tape regardless of
             the device used to access it.
```
