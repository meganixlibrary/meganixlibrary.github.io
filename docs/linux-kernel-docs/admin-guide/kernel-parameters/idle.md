---
title: "The kernel's command-line parameters: idle="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=idle%3D,-%5BX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: idle=

```
idle=           [X86,EARLY]
                Format: idle=poll, idle=halt, idle=nomwait

                idle=poll:  Don't do power saving in the idle loop
                using HLT, but poll for rescheduling event. This will
                make the CPUs eat a lot more power, but may be useful
                to get slightly better performance in multiprocessor
                benchmarks. It also makes some profiling using
                performance counters more accurate.  Please note that
                on systems with MONITOR/MWAIT support (like Intel
                EM64T CPUs) this option has no performance advantage
                over the normal idle loop.  It may also interact badly
                with hyperthreading.

                idle=halt: Halt is forced to be used for CPU idle.
                In such case C2/C3 won't be used again.

                idle=nomwait: Disable mwait for CPU C-states
```
