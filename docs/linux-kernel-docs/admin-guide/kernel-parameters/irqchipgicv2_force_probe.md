---
title: "The kernel's command-line parameters: irqchip.gicv2_force_probe="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=irqchip.gicv2_force_probe%3D,-%5BARM%2CARM64%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: irqchip.gicv2_force_probe=

```
irqchip.gicv2_force_probe=
                [ARM,ARM64,EARLY]
                Format: <bool>
                Force the kernel to look for the second 4kB page
                of a GICv2 controller even if the memory range
                exposed by the device tree is too small.
```
