---
title: "The kernel's command-line parameters: rcutorture.reader_flavor="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.reader_flavor%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.reader_flavor=

```
rcutorture.reader_flavor= [KNL]
                A bit mask indicating which readers to use.
                If there is more than one bit set, the readers
                are entered from low-order bit up, and are
                exited in the opposite order.  For SRCU, the
                0x1 bit is normal readers, 0x2 NMI-safe readers,
                and 0x4 light-weight readers.
```
