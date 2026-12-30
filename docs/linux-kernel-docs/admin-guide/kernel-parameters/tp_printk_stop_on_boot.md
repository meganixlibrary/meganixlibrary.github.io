---
title: "The kernel's command-line parameters: tp_printk_stop_on_boot"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=tp_printk_stop_on_boot,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: tp_printk_stop_on_boot

```
tp_printk_stop_on_boot [FTRACE]
                When tp_printk (above) is set, it can cause a lot of noise
                on the console. It may be useful to only include the
                printing of events during boot up, as user space may
                make the system inoperable.

                This command line option will stop the printing of events
                to console at the late_initcall_sync() time frame.
```
