---
title: "The kernel's command-line parameters: stacktrace_filter="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=stacktrace_filter%3D%5Bfunction%2Dlist%5D,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: stacktrace_filter=

```
stacktrace_filter=[function-list]
                [FTRACE] Limit the functions that the stack tracer
                will trace at boot up. function-list is a comma-separated
                list of functions. This list can be changed at run
                time by the stack_trace_filter file in the debugfs
                tracing directory. Note, this enables stack tracing
                and the stacktrace above is not needed.
```
