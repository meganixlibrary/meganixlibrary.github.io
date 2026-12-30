---
title: "The kernel's command-line parameters: rcupdate.rcu_normal="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcupdate.rcu_normal%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcupdate.rcu_normal=

```
rcupdate.rcu_normal= [KNL]
                Use only normal grace-period primitives,
                for example, synchronize_rcu() instead of
                synchronize_rcu_expedited().  This improves
                real-time latency, CPU utilization, and
                energy efficiency, but can expose users to
                increased grace-period latency.  This parameter
                overrides rcupdate.rcu_expedited.  No effect on
                CONFIG_TINY_RCU kernels.
```
