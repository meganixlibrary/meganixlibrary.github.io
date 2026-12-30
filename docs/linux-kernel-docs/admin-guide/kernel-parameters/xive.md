---
title: "The kernel's command-line parameters: xive="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=xive%3D,-%5BPPC%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: xive=

```
xive=           [PPC]
                By default on POWER9 and above, the kernel will
                natively use the XIVE interrupt controller. This option
                allows the fallback firmware mode to be used:

                off       Fallback to firmware control of XIVE interrupt
                          controller on both pseries and powernv
                          platforms. Only useful on POWER9 and above.
```
