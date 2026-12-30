---
title: "The kernel's command-line parameters: traceoff_on_warning"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=traceoff_on_warning,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: traceoff_on_warning

```
traceoff_on_warning
                [FTRACE] enable this option to disable tracing when a
                warning is hit. This turns off "tracing_on". Tracing can
                be enabled again by echoing '1' into the "tracing_on"
                file located in /sys/kernel/tracing/

                This option is useful, as it disables the trace before
                the WARNING dump is called, which prevents the trace to
                be filled with content caused by the warning output.

                This option can also be set at run time via the sysctl
                option:  kernel/traceoff_on_warning
```
