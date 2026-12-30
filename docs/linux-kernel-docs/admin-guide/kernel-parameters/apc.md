---
title: "The kernel's command-line parameters: apc="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=apc%3D,-%5BHW%2CSPARC%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: apc=

```
apc=            [HW,SPARC]
                Power management functions (SPARCstation-4/5 + deriv.)
                Format: noidle
                Disable APC CPU standby support. SPARCstation-Fox does
                not play well with APC CPU idle - disable it if you have
                APC and your system crashes randomly.
```
