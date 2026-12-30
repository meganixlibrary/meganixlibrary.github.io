---
title: "The kernel's command-line parameters: tp_printk"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=tp_printk,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: tp_printk

```
tp_printk       [FTRACE]
                Have the tracepoints sent to printk as well as the
                tracing ring buffer. This is useful for early boot up
                where the system hangs or reboots and does not give the
                option for reading the tracing buffer or performing a
                ftrace_dump_on_oops.

                To turn off having tracepoints sent to printk,
                 echo 0 > /proc/sys/kernel/tracepoint_printk
                Note, echoing 1 into this file without the
                tp_printk kernel cmdline option has no effect.

                The tp_printk_stop_on_boot (see below) can also be used
                to stop the printing of events to console at
                late_initcall_sync.

                ** CAUTION **

                Having tracepoints sent to printk() and activating high
                frequency tracepoints such as irq or sched, can cause
                the system to live lock.
```
