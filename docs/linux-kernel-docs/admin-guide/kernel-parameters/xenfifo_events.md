---
title: "The kernel's command-line parameters: xen.fifo_events="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=xen.fifo_events%3D,-%5BXEN%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: xen.fifo_events=

```
xen.fifo_events=        [XEN]
                Boolean parameter to disable using fifo event handling
                even if available. Normally fifo event handling is
                preferred over the 2-level event handling, as it is
                fairer and the number of possible event channels is
                much higher. Default is on (use fifo events).
```
