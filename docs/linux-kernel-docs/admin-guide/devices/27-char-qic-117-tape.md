---
title: "Linux allocated devices (4.x+ version): 27 char: QIC-117 tape"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=27%20char,-QIC%2D117"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 27 char: QIC-117 tape

```
27 char       QIC-117 tape
                0 = /dev/qft0         Unit 0, rewind-on-close
                1 = /dev/qft1         Unit 1, rewind-on-close
                2 = /dev/qft2         Unit 2, rewind-on-close
                3 = /dev/qft3         Unit 3, rewind-on-close
                4 = /dev/nqft0        Unit 0, no rewind-on-close
                5 = /dev/nqft1        Unit 1, no rewind-on-close
                6 = /dev/nqft2        Unit 2, no rewind-on-close
                7 = /dev/nqft3        Unit 3, no rewind-on-close
               16 = /dev/zqft0        Unit 0, rewind-on-close, compression
               17 = /dev/zqft1        Unit 1, rewind-on-close, compression
               18 = /dev/zqft2        Unit 2, rewind-on-close, compression
               19 = /dev/zqft3        Unit 3, rewind-on-close, compression
               20 = /dev/nzqft0       Unit 0, no rewind-on-close, compression
               21 = /dev/nzqft1       Unit 1, no rewind-on-close, compression
               22 = /dev/nzqft2       Unit 2, no rewind-on-close, compression
               23 = /dev/nzqft3       Unit 3, no rewind-on-close, compression
               32 = /dev/rawqft0      Unit 0, rewind-on-close, no file marks
               33 = /dev/rawqft1      Unit 1, rewind-on-close, no file marks
               34 = /dev/rawqft2      Unit 2, rewind-on-close, no file marks
               35 = /dev/rawqft3      Unit 3, rewind-on-close, no file marks
               36 = /dev/nrawqft0     Unit 0, no rewind-on-close, no file marks
               37 = /dev/nrawqft1     Unit 1, no rewind-on-close, no file marks
               38 = /dev/nrawqft2     Unit 2, no rewind-on-close, no file marks
               39 = /dev/nrawqft3     Unit 3, no rewind-on-close, no file marks
```
