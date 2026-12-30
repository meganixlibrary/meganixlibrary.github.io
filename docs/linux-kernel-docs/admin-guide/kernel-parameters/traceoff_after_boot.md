---
title: "The kernel's command-line parameters: traceoff_after_boot"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=traceoff_after_boot,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: traceoff_after_boot

```
traceoff_after_boot
                [FTRACE] Sometimes tracing is used to debug issues
                during the boot process. Since the trace buffer has a
                limited amount of storage, it may be prudent to
                disable tracing after the boot is finished, otherwise
                the critical information may be overwritten.  With this
                option, the main tracing buffer will be turned off at
                the end of the boot process.
```
