---
title: "Linux allocated devices (4.x+ version): 230 char: IBM iSeries virtual tape"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=230%20char,-IBM"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 230 char: IBM iSeries virtual tape

```
230 char       IBM iSeries virtual tape
                 0 = /dev/iseries/vt0          First virtual tape, mode 0
                 1 = /dev/iseries/vt1          Second virtual tape, mode 0
                   ...
                32 = /dev/iseries/vt0l         First virtual tape, mode 1
                33 = /dev/iseries/vt1l         Second virtual tape, mode 1
                   ...
                64 = /dev/iseries/vt0m         First virtual tape, mode 2
                65 = /dev/iseries/vt1m         Second virtual tape, mode 2
                   ...
                96 = /dev/iseries/vt0a         First virtual tape, mode 3
                97 = /dev/iseries/vt1a         Second virtual tape, mode 3
                     ...
               128 = /dev/iseries/nvt0         First virtual tape, mode 0, no rewind
               129 = /dev/iseries/nvt1         Second virtual tape, mode 0, no rewind
                   ...
               160 = /dev/iseries/nvt0l        First virtual tape, mode 1, no rewind
               161 = /dev/iseries/nvt1l        Second virtual tape, mode 1, no rewind
                   ...
               192 = /dev/iseries/nvt0m        First virtual tape, mode 2, no rewind
               193 = /dev/iseries/nvt1m        Second virtual tape, mode 2, no rewind
                   ...
               224 = /dev/iseries/nvt0a        First virtual tape, mode 3, no rewind
               225 = /dev/iseries/nvt1a        Second virtual tape, mode 3, no rewind
                   ...

               "No rewind" refers to the omission of the default
               automatic rewind on device close.  The MTREW or MTOFFL
               ioctl()'s can be used to rewind the tape regardless of
               the device used to access it.
```
