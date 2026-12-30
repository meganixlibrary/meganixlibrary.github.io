---
title: "The kernel's command-line parameters: amd_iommu_intr="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=amd_iommu_intr%3D,-%5BHW%2CX86%2D64%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: amd_iommu_intr=

```
amd_iommu_intr= [HW,X86-64]
                Specifies one of the following AMD IOMMU interrupt
                remapping modes:
                legacy     - Use legacy interrupt remapping mode.
                vapic      - Use virtual APIC mode, which allows IOMMU
                             to inject interrupts directly into guest.
                             This mode requires kvm-amd.avic=1.
                             (Default when IOMMU HW support is present.)
```
