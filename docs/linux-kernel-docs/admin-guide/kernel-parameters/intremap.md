---
title: "The kernel's command-line parameters: intremap="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=intremap%3D,-%5BX86%2D64%2CIntel%2DIOMMU%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: intremap=

```
intremap=       [X86-64,Intel-IOMMU,EARLY]
                on      enable Interrupt Remapping (default)
                off     disable Interrupt Remapping
                nosid   disable Source ID checking
                no_x2apic_optout
                        BIOS x2APIC opt-out request will be ignored
                nopost  disable Interrupt Posting
                posted_msi
                        enable MSIs delivered as posted interrupts
```
