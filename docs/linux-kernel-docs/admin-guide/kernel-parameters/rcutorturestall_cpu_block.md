---
title: "The kernel's command-line parameters: rcutorture.stall_cpu_block="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutorture.stall_cpu_block%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutorture.stall_cpu_block=

```
rcutorture.stall_cpu_block= [KNL]
                Sleep while stalling if set.  This will result
                in warnings from preemptible RCU in addition to
                any other stall-related activity.  Note that
                in kernels built with CONFIG_PREEMPTION=n and
                CONFIG_PREEMPT_COUNT=y, this parameter will
                cause the CPU to pass through a quiescent state.
                Given CONFIG_PREEMPTION=n, this will suppress
                RCU CPU stall warnings, but will instead result
                in scheduling-while-atomic splats.

                Use of this module parameter results in splats.
```
