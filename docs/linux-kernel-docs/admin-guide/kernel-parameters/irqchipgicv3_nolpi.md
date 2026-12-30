---
title: "The kernel's command-line parameters: irqchip.gicv3_nolpi="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=irqchip.gicv3_nolpi%3D,-%5BARM%2CARM64%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: irqchip.gicv3_nolpi=

```
irqchip.gicv3_nolpi=
                [ARM,ARM64,EARLY]
                Force the kernel to ignore the availability of
                LPIs (and by consequence ITSs). Intended for system
                that use the kernel as a bootloader, and thus want
                to let secondary kernels in charge of setting up
                LPIs.
```
