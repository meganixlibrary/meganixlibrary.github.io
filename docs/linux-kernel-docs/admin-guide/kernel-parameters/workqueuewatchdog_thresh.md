---
title: "The kernel's command-line parameters: workqueue.watchdog_thresh="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=workqueue.watchdog_thresh%3D,-If"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: workqueue.watchdog_thresh=

```
workqueue.watchdog_thresh=
                If CONFIG_WQ_WATCHDOG is configured, workqueue can
                warn stall conditions and dump internal state to
                help debugging.  0 disables workqueue stall
                detection; otherwise, it's the stall threshold
                duration in seconds.  The default value is 30 and
                it can be updated at runtime by writing to the
                corresponding sysfs file.
```
