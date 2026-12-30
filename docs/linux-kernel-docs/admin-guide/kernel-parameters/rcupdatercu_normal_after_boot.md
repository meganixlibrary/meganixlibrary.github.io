---
title: "The kernel's command-line parameters: rcupdate.rcu_normal_after_boot="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcupdate.rcu_normal_after_boot%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcupdate.rcu_normal_after_boot=

```
rcupdate.rcu_normal_after_boot= [KNL]
                Once boot has completed (that is, after
                rcu_end_inkernel_boot() has been invoked), use
                only normal grace-period primitives.  No effect
                on CONFIG_TINY_RCU kernels.

                But note that CONFIG_PREEMPT_RT=y kernels enables
                this kernel boot parameter, forcibly setting
                it to the value one, that is, converting any
                post-boot attempt at an expedited RCU grace
                period to instead use normal non-expedited
                grace-period processing.
```
