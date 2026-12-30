---
title: "The kernel's command-line parameters: rcutree.rcu_nocb_gp_stride="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.rcu_nocb_gp_stride%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.rcu_nocb_gp_stride=

```
rcutree.rcu_nocb_gp_stride= [KNL]
                Set the number of NOCB callback kthreads in
                each group, which defaults to the square root
                of the number of CPUs.  Larger numbers reduce
                the wakeup overhead on the global grace-period
                kthread, but increases that same overhead on
                each group's NOCB grace-period kthread.
```
