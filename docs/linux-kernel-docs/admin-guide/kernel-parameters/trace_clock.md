---
title: "The kernel's command-line parameters: trace_clock="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=trace_clock%3D,-%5BFTRACE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: trace_clock=

```
trace_clock=    [FTRACE] Set the clock used for tracing events
                at boot up.
                local - Use the per CPU time stamp counter
                        (converted into nanoseconds). Fast, but
                        depending on the architecture, may not be
                        in sync between CPUs.
                global - Event time stamps are synchronized across
                        CPUs. May be slower than the local clock,
                        but better for some race conditions.
                counter - Simple counting of events (1, 2, ..)
                        note, some counts may be skipped due to the
                        infrastructure grabbing the clock more than
                        once per event.
                uptime - Use jiffies as the time stamp.
                perf - Use the same clock that perf uses.
                mono - Use ktime_get_mono_fast_ns() for time stamps.
                mono_raw - Use ktime_get_raw_fast_ns() for time
                        stamps.
                boot - Use ktime_get_boot_fast_ns() for time stamps.
                Architectures may add more clocks. See
                Documentation/trace/ftrace.rst for more details.
```
