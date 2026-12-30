---
title: "The kernel's command-line parameters: xen.balloon_boot_timeout="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=xen.balloon_boot_timeout%3D,-%5BXEN%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: xen.balloon_boot_timeout=

```
xen.balloon_boot_timeout= [XEN]
                The time (in seconds) to wait before giving up to boot
                in case initial ballooning fails to free enough memory.
                Applies only when running as HVM or PVH guest and
                started with less memory configured than allowed at
                max. Default is 180.
```
