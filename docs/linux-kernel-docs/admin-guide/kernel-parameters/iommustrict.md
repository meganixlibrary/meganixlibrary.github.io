---
title: "The kernel's command-line parameters: iommu.strict="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=iommu.strict%3D,-%5BARM64%2CX86%2CS390%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: iommu.strict=

```
iommu.strict=   [ARM64,X86,S390,EARLY] Configure TLB invalidation behaviour
                Format: { "0" | "1" }
                0 - Lazy mode.
                  Request that DMA unmap operations use deferred
                  invalidation of hardware TLBs, for increased
                  throughput at the cost of reduced device isolation.
                  Will fall back to strict mode if not supported by
                  the relevant IOMMU driver.
                1 - Strict mode.
                  DMA unmap operations invalidate IOMMU hardware TLBs
                  synchronously.
                unset - Use value of CONFIG_IOMMU_DEFAULT_DMA_{LAZY,STRICT}.
                Note: on x86, strict mode specified via one of the
                legacy driver-specific options takes precedence.
```
