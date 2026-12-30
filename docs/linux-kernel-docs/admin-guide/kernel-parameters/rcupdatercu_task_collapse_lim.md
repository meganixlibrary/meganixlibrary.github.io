---
title: "The kernel's command-line parameters: rcupdate.rcu_task_collapse_lim="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcupdate.rcu_task_collapse_lim%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcupdate.rcu_task_collapse_lim=

```
rcupdate.rcu_task_collapse_lim= [KNL]
                Set the maximum number of callbacks present
                at the beginning of a grace period that allows
                the RCU Tasks flavors to collapse back to using
                a single callback queue.  This switching only
                occurs when rcupdate.rcu_task_enqueue_lim is
                set to the default value of -1.
```
