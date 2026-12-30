---
title: "The kernel's command-line parameters: intel_iommu="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=intel_iommu%3D,-%5BDMAR%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: intel_iommu=

```
intel_iommu=    [DMAR] Intel IOMMU driver (DMAR) option
        on
                Enable intel iommu driver.
        off
                Disable intel iommu driver.
        igfx_off [Default Off]
                By default, gfx is mapped as normal device. If a gfx
                device has a dedicated DMAR unit, the DMAR unit is
                bypassed by not enabling DMAR with this option. In
                this case, gfx device will use physical address for
                DMA.
        strict [Default Off]
                Deprecated, equivalent to iommu.strict=1.
        sp_off [Default Off]
                By default, super page will be supported if Intel IOMMU
                has the capability. With this option, super page will
                not be supported.
        sm_on
                Enable the Intel IOMMU scalable mode if the hardware
                advertises that it has support for the scalable mode
                translation.
        sm_off
                Disallow use of the Intel IOMMU scalable mode.
        tboot_noforce [Default Off]
                Do not force the Intel IOMMU enabled under tboot.
                By default, tboot will force Intel IOMMU on, which
                could harm performance of some high-throughput
                devices like 40GBit network cards, even if identity
                mapping is enabled.
                Note that using this option lowers the security
                provided by tboot because it makes the system
                vulnerable to DMA attacks.
```
