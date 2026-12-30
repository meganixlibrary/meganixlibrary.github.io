---
title: "The kernel's command-line parameters: pata_legacy.all="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=pata_legacy.all%3D,-%5BHW%2CLIBATA%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: pata_legacy.all=

```
pata_legacy.all=        [HW,LIBATA]
                Format: <int>
                Set to non-zero to probe primary and secondary ISA
                port ranges on PCI systems where no PCI PATA device
                has been found at either range.  Disabled by default.
```
