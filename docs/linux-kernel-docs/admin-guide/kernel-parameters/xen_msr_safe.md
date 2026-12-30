---
title: "The kernel's command-line parameters: xen_msr_safe="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=xen_msr_safe%3D,-%5BX86%2CXEN%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: xen_msr_safe=

```
xen_msr_safe=   [X86,XEN,EARLY]
                Format: <bool>
                Select whether to always use non-faulting (safe) MSR
                access functions when running as Xen PV guest. The
                default value is controlled by CONFIG_XEN_PV_MSR_SAFE.
```
