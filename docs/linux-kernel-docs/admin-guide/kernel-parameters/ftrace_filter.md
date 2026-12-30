---
title: "The kernel's command-line parameters: ftrace_filter="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=ftrace_filter%3D%5Bfunction%2Dlist%5D,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: ftrace_filter=

```
ftrace_filter=[function-list]
                [FTRACE] Limit the functions traced by the function
                tracer at boot up. function-list is a comma-separated
                list of functions. This list can be changed at run
                time by the set_ftrace_filter file in the debugfs
                tracing directory.
```
