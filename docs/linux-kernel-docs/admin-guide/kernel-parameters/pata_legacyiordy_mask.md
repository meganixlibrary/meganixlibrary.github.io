---
title: "The kernel's command-line parameters: pata_legacy.iordy_mask="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=pata_legacy.iordy_mask%3D,-%5BHW%2CLIBATA%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: pata_legacy.iordy_mask=

```
pata_legacy.iordy_mask= [HW,LIBATA]
                Format: <int>
                IORDY enable mask.  Set individual bits to allow IORDY
                for the respective channel.  Bit 0 is for the first
                legacy channel handled by this driver, bit 1 is for
                the second channel, and so on.  The sequence will often
                correspond to the primary legacy channel, the secondary
                legacy channel, and so on, but the handling of a PCI
                bus and the use of other driver options may interfere
                with the sequence.  By default IORDY is allowed across
                all channels.
```
