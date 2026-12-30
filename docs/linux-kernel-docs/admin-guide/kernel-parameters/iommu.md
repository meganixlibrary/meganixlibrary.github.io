---
title: "The kernel's command-line parameters: iommu="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=iommu%3D,-%5BX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: iommu=

```
iommu=          [X86,EARLY]

        off
                Don't initialize and use any kind of IOMMU.

        force
                Force the use of the hardware IOMMU even when
                it is not actually needed (e.g. because < 3 GB
                memory).

        noforce
                Don't force hardware IOMMU usage when it is not
                needed. (default).

        biomerge
        panic
        nopanic
        merge
        nomerge

        soft
                Use software bounce buffering (SWIOTLB) (default for
                Intel machines). This can be used to prevent the usage
                of an available hardware IOMMU.

                [X86]
        pt
                [X86]
        nopt
                [PPC/POWERNV]
        nobypass
                Disable IOMMU bypass, using IOMMU for PCI devices.

        [X86]
        AMD Gart HW IOMMU-specific options:

        <size>
                Set the size of the remapping area in bytes.

        allowed
                Overwrite iommu off workarounds for specific chipsets

        fullflush
                Flush IOMMU on each allocation (default).

        nofullflush
                Don't use IOMMU fullflush.

        memaper[=<order>]
                Allocate an own aperture over RAM with size
                32MB<<order.  (default: order=1, i.e. 64MB)

        merge
                Do scatter-gather (SG) merging. Implies "force"
                (experimental).

        nomerge
                Don't do scatter-gather (SG) merging.

        noaperture
                Ask the IOMMU not to touch the aperture for AGP.

        noagp
                Don't initialize the AGP driver and use full aperture.

        panic
                Always panic when IOMMU overflows.
```
