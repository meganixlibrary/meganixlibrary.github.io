---
title: "The kernel's command-line parameters: s390_iommu_aperture="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=s390_iommu_aperture%3D,-%5BKNL%2CS390%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: s390_iommu_aperture=

```
s390_iommu_aperture=    [KNL,S390]
                Specifies the size of the per device DMA address space
                accessible through the DMA and IOMMU APIs as a decimal
                factor of the size of main memory.
                The default is 1 meaning that one can concurrently use
                as many DMA addresses as physical memory is installed,
                if supported by hardware, and thus map all of memory
                once. With a value of 2 one can map all of memory twice
                and so on. As a special case a factor of 0 imposes no
                restrictions other than those given by hardware at the
                cost of significant additional memory use for tables.
```
