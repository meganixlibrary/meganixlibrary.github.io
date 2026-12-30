---
title: "The kernel's command-line parameters: dt_cpu_ftrs="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=dt_cpu_ftrs%3D,-%5BPPC%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: dt_cpu_ftrs=

```
dt_cpu_ftrs=    [PPC,EARLY]
                Format: {"off" | "known"}
                Control how the dt_cpu_ftrs device-tree binding is
                used for CPU feature discovery and setup (if it
                exists).
                off: Do not use it, fall back to legacy cpu table.
                known: Do not pass through unknown features to guests
                or userspace, only those that the kernel is aware of.
```
