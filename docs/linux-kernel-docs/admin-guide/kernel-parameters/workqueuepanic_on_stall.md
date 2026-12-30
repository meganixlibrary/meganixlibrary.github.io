---
title: "The kernel's command-line parameters: workqueue.panic_on_stall="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=workqueue.panic_on_stall%3D%3Cuint%3E,-Panic"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: workqueue.panic_on_stall=

```
workqueue.panic_on_stall=<uint>
                Panic when workqueue stall is detected by
                CONFIG_WQ_WATCHDOG. It sets the number times of the
                stall to trigger panic.

                The default is 0, which disables the panic on stall.
```
