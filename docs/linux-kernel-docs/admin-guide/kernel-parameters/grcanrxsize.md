---
title: "The kernel's command-line parameters: grcan.rxsize="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=grcan.rxsize%3D,-%5BHW%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: grcan.rxsize=

```
grcan.rxsize=   [HW] Sets the size of the rx buffer.
                Format: <unsigned int> such that (rxsize & ~0x1fffc0) == 0.
                Default: 1024
```
