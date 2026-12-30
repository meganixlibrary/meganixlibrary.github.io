---
title: "The kernel's command-line parameters: pata_legacy.winbond="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=pata_legacy.winbond%3D,-%5BHW%2CLIBATA%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: pata_legacy.winbond=

```
pata_legacy.winbond=    [HW,LIBATA]
                Format: <int>
                Set to non-zero to probe Winbond controllers.  Use
                the standard I/O port (0x130) if 1, otherwise the
                value given is the I/O port to use (typically 0x1b0).
                By default set to 1 if CONFIG_PATA_WINBOND_VLB_MODULE,
                0 otherwise.
```
