---
title: "The kernel's command-line parameters: ftrace_graph_max_depth="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=ftrace_graph_max_depth%3D%3Cuint%3E,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: ftrace_graph_max_depth=

```
ftrace_graph_max_depth=<uint>
                [FTRACE] Used with the function graph tracer. This is
                the max depth it will trace into a function. This value
                can be changed at run time by the max_graph_depth file
                in the tracefs tracing directory. default: 0 (no limit)
```
