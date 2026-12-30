---
title: "The kernel's command-line parameters: trace_instance="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=trace_instance%3D%5Binstance%2Dinfo%5D,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: trace_instance=

```
trace_instance=[instance-info]
                [FTRACE] Create a ring buffer instance early in boot up.
                This will be listed in:

                        /sys/kernel/tracing/instances

                Events can be enabled at the time the instance is created
                via:

                        trace_instance=<name>,<system1>:<event1>,<system2>:<event2>

                Note, the "<system*>:" portion is optional if the event is
                unique.

                        trace_instance=foo,sched:sched_switch,irq_handler_entry,initcall

                will enable the "sched_switch" event (note, the "sched:" is optional, and
                the same thing would happen if it was left off). The irq_handler_entry
                event, and all events under the "initcall" system.

                Flags can be added to the instance to modify its behavior when it is
                created. The flags are separated by '^'.

                The available flags are:

                    traceoff    - Have the tracing instance tracing disabled after it is created.
                    traceprintk - Have trace_printk() write into this trace instance
                                  (note, "printk" and "trace_printk" can also be used)

                        trace_instance=foo^traceoff^traceprintk,sched,irq

                The flags must come before the defined events.

                If memory has been reserved (see memmap for x86), the instance
                can use that memory:

                        memmap=12M$0x284500000 trace_instance=boot_map@0x284500000:12M

                The above will create a "boot_map" instance that uses the physical
                memory at 0x284500000 that is 12Megs. The per CPU buffers of that
                instance will be split up accordingly.

                Alternatively, the memory can be reserved by the reserve_mem option:

                        reserve_mem=12M:4096:trace trace_instance=boot_map@trace

                This will reserve 12 megabytes at boot up with a 4096 byte alignment
                and place the ring buffer in this memory. Note that due to KASLR, the
                memory may not be the same location each time, which will not preserve
                the buffer content.

                Also note that the layout of the ring buffer data may change between
                kernel versions where the validator will fail and reset the ring buffer
                if the layout is not the same as the previous kernel.

                If the ring buffer is used for persistent bootups and has events enabled,
                it is recommend to disable tracing so that events from a previous boot do not
                mix with events of the current boot (unless you are debugging a random crash
                at boot up).

                        reserve_mem=12M:4096:trace trace_instance=boot_map^traceoff^traceprintk@trace,sched,irq

                Note, saving the trace buffer across reboots does require that the system
                is set up to not wipe memory. For instance, CONFIG_RESET_ATTACK_MITIGATION
                can force a memory reset on boot which will clear any trace that was stored.
                This is just one of many ways that can clear memory. Make sure your system
                keeps the content of memory across reboots before relying on this option.

                NB: Both the mapped address and size must be page aligned for the architecture.

                See also Documentation/trace/debugging.rst
```
