---
title: "The kernel's command-line parameters: rcupdate.rcu_task_stall_timeout="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcupdate.rcu_task_stall_timeout%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcupdate.rcu_task_stall_timeout=

```
rcupdate.rcu_task_stall_timeout= [KNL]
                Set timeout in jiffies for RCU task stall
                warning messages.  Disable with a value less
                than or equal to zero.  Defaults to ten minutes.
                A change in value does not take effect until
                the beginning of the next grace period.
```
