---
title: "The kernel's command-line parameters: grcan.txsize="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=grcan.txsize%3D,-%5BHW%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: grcan.txsize=

```
grcan.txsize=   [HW] Sets the size of the tx buffer.
                Format: <unsigned int> such that (txsize & ~0x1fffc0) == 0.
                Default: 1024
```
