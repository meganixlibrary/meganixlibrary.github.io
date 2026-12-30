---
title: "The kernel's command-line parameters: trace_options="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=trace_options%3D%5Boption%2Dlist%5D,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: trace_options=

```
trace_options=[option-list]
                [FTRACE] Enable or disable tracer options at boot.
                The option-list is a comma delimited list of options
                that can be enabled or disabled just as if you were
                to echo the option name into

                    /sys/kernel/tracing/trace_options

                For example, to enable stacktrace option (to dump the
                stack trace of each event), add to the command line:

                      trace_options=stacktrace

                See also Documentation/trace/ftrace.rst "trace options"
                section.
```
