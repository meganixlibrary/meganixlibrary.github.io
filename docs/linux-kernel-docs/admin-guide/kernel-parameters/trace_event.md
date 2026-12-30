---
title: "The kernel's command-line parameters: trace_event="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=trace_event%3D%5Bevent%2Dlist%5D,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: trace_event=

```
trace_event=[event-list]
                [FTRACE] Set and start specified trace events in order
                to facilitate early boot debugging. The event-list is a
                comma-separated list of trace events to enable. See
                also Documentation/trace/events.rst

                To enable modules, use :mod: keyword:

                trace_event=:mod:<module>

                The value before :mod: will only enable specific events
                that are part of the module. See the above mentioned
                document for more information.
```
