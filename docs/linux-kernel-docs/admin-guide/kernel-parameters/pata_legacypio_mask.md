---
title: "The kernel's command-line parameters: pata_legacy.pio_mask="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=pata_legacy.pio_mask%3D,-%5BHW%2CLIBATA%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: pata_legacy.pio_mask=

```
pata_legacy.pio_mask=   [HW,LIBATA]
                Format: <int>
                PIO mode mask for autospeed devices.  Set individual
                bits to allow the use of the respective PIO modes.
                Bit 0 is for mode 0, bit 1 is for mode 1, and so on.
                All modes allowed by default.
```
