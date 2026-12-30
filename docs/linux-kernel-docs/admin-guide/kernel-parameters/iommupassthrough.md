---
title: "The kernel's command-line parameters: iommu.passthrough="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=iommu.passthrough%3D,-%5BARM64%2CX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: iommu.passthrough=

```
iommu.passthrough=
                [ARM64,X86,EARLY] Configure DMA to bypass the IOMMU by default.
                Format: { "0" | "1" }
                0 - Use IOMMU translation for DMA.
                1 - Bypass the IOMMU for DMA.
                unset - Use value of CONFIG_IOMMU_DEFAULT_PASSTHROUGH.
```
