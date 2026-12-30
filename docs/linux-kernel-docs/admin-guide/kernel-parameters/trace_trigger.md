---
title: "The kernel's command-line parameters: trace_trigger="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=trace_trigger%3D%5Btrigger%2Dlist%5D,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: trace_trigger=

```
trace_trigger=[trigger-list]
                [FTRACE] Add an event trigger on specific events.
                Set a trigger on top of a specific event, with an optional
                filter.

                The format is "trace_trigger=<event>.<trigger>[ if <filter>],..."
                Where more than one trigger may be specified that are comma delimited.

                For example:

                  trace_trigger="sched_switch.stacktrace if prev_state == 2"

                The above will enable the "stacktrace" trigger on the "sched_switch"
                event but only trigger it if the "prev_state" of the "sched_switch"
                event is "2" (TASK_UNINTERRUPTIBLE).

                See also "Event triggers" in Documentation/trace/events.rst
```
