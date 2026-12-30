---
title: "The kernel's command-line parameters: ftrace_graph_filter="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=ftrace_graph_filter%3D%5Bfunction%2Dlist%5D,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: ftrace_graph_filter=

```
ftrace_graph_filter=[function-list]
                [FTRACE] Limit the top level callers functions traced
                by the function graph tracer at boot up.
                function-list is a comma-separated list of functions
                that can be changed at run time by the
                set_graph_function file in the debugfs tracing directory.
```
