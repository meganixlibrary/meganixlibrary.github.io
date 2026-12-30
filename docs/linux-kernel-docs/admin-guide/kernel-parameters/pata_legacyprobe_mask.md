---
title: "The kernel's command-line parameters: pata_legacy.probe_mask="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=pata_legacy.probe_mask%3D,-%5BHW%2CLIBATA%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: pata_legacy.probe_mask=

```
pata_legacy.probe_mask= [HW,LIBATA]
                Format: <int>
                Probe mask for legacy ISA PATA ports.  Depending on
                platform configuration and the use of other driver
                options up to 6 legacy ports are supported: 0x1f0,
                0x170, 0x1e8, 0x168, 0x1e0, 0x160, however probing
                of individual ports can be disabled by setting the
                corresponding bits in the mask to 1.  Bit 0 is for
                the first port in the list above (0x1f0), and so on.
                By default all supported ports are probed.
```
