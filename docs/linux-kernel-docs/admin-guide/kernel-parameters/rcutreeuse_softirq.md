---
title: "The kernel's command-line parameters: rcutree.use_softirq="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.use_softirq%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.use_softirq=

```
rcutree.use_softirq=    [KNL]
                If set to zero, move all RCU_SOFTIRQ processing to
                per-CPU rcuc kthreads.  Defaults to a non-zero
                value, meaning that RCU_SOFTIRQ is used by default.
                Specify rcutree.use_softirq=0 to use rcuc kthreads.

                But note that CONFIG_PREEMPT_RT=y kernels disable
                this kernel boot parameter, forcibly setting it
                to zero.
```
