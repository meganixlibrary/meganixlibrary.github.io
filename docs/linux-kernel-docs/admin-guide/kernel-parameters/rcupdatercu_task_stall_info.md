---
title: "The kernel's command-line parameters: rcupdate.rcu_task_stall_info="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcupdate.rcu_task_stall_info%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcupdate.rcu_task_stall_info=

```
rcupdate.rcu_task_stall_info= [KNL]
                Set initial timeout in jiffies for RCU task stall
                informational messages, which give some indication
                of the problem for those not patient enough to
                wait for ten minutes.  Informational messages are
                only printed prior to the stall-warning message
                for a given grace period. Disable with a value
                less than or equal to zero.  Defaults to ten
                seconds.  A change in value does not take effect
                until the beginning of the next grace period.
```
