---
title: "The kernel's command-line parameters: iommu.forcedac="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=iommu.forcedac%3D,-%5BARM64%2CX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: iommu.forcedac=

```
iommu.forcedac= [ARM64,X86,EARLY] Control IOVA allocation for PCI devices.
                Format: { "0" | "1" }
                0 - Try to allocate a 32-bit DMA address first, before
                  falling back to the full range if needed.
                1 - Allocate directly from the full usable range,
                  forcing Dual Address Cycle for PCI cards supporting
                  greater than 32-bit addressing.
```
