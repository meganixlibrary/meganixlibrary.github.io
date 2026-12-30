---
title: "The kernel's command-line parameters: s390_iommu="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=s390_iommu%3D,-%5BHW%2CS390%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: s390_iommu=

```
s390_iommu=     [HW,S390]
                Set s390 IOTLB flushing mode
        strict
                With strict flushing every unmap operation will result
                in an IOTLB flush. Default is lazy flushing before
                reuse, which is faster. Deprecated, equivalent to
                iommu.strict=1.
```
