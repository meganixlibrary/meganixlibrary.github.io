---
title: "The kernel's command-line parameters: xen_timer_slop="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=xen_timer_slop%3D,-%5BX86%2D64%2CXEN%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: xen_timer_slop=

```
xen_timer_slop= [X86-64,XEN,EARLY]
                Set the timer slop (in nanoseconds) for the virtual Xen
                timers (default is 100000). This adjusts the minimum
                delta of virtualized Xen timers, where lower values
                improve timer resolution at the expense of processing
                more timer interrupts.
```
