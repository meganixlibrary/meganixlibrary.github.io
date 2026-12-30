---
title: "The kernel's command-line parameters: reserve="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=reserve%3D,-%5BKNL%2CBUGS%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: reserve=

```
reserve=        [KNL,BUGS] Force kernel to ignore I/O ports or memory
                Format: <base1>,<size1>[,<base2>,<size2>,...]
                Reserve I/O ports or memory so the kernel won't use
                them.  If <base> is less than 0x10000, the region
                is assumed to be I/O ports; otherwise it is memory.
```
