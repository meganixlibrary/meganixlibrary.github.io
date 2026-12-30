---
title: "The kernel's command-line parameters: rcupdate.rcu_task_lazy_lim="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcupdate.rcu_task_lazy_lim%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcupdate.rcu_task_lazy_lim=

```
rcupdate.rcu_task_lazy_lim= [KNL]
                Number of callbacks on a given CPU that will
                cancel laziness on that CPU.  Use -1 to disable
                cancellation of laziness, but be advised that
                doing so increases the danger of OOM due to
                callback flooding.
```
