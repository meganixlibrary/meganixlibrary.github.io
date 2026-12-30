---
title: "The kernel's command-line parameters: onenand.bdry="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=onenand.bdry%3D,-%5BHW%2CMTD%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: onenand.bdry=

```
onenand.bdry=   [HW,MTD] Flex-OneNAND Boundary Configuration

                Format: [die0_boundary][,die0_lock][,die1_boundary][,die1_lock]

                boundary - index of last SLC block on Flex-OneNAND.
                           The remaining blocks are configured as MLC blocks.
                lock     - Configure if Flex-OneNAND boundary should be locked.
                           Once locked, the boundary cannot be changed.
                           1 indicates lock status, 0 indicates unlock status.
```
