---
title: "The kernel's command-line parameters: edac_report="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=edac_report%3D,-%5BHW%2CEDAC%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: edac_report=

```
edac_report=    [HW,EDAC] Control how to report EDAC event
                Format: {"on" | "off" | "force"}
                on: enable EDAC to report H/W event. May be overridden
                by other higher priority error reporting module.
                off: disable H/W event reporting through EDAC.
                force: enforce the use of EDAC to report H/W event.
                default: on.
```
