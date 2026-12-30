---
title: "The kernel's command-line parameters: rcupdate.rcu_task_ipi_delay="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcupdate.rcu_task_ipi_delay%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcupdate.rcu_task_ipi_delay=

```
rcupdate.rcu_task_ipi_delay= [KNL]
                Set time in jiffies during which RCU tasks will
                avoid sending IPIs, starting with the beginning
                of a given grace period.  Setting a large
                number avoids disturbing real-time workloads,
                but lengthens grace periods.
```
