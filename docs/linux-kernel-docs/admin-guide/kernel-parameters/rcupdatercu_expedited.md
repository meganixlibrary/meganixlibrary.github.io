---
title: "The kernel's command-line parameters: rcupdate.rcu_expedited="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcupdate.rcu_expedited%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcupdate.rcu_expedited=

```
rcupdate.rcu_expedited= [KNL]
                Use expedited grace-period primitives, for
                example, synchronize_rcu_expedited() instead
                of synchronize_rcu().  This reduces latency,
                but can increase CPU utilization, degrade
                real-time latency, and degrade energy efficiency.
                No effect on CONFIG_TINY_RCU kernels.
```
