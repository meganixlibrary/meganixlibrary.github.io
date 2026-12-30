---
title: "The kernel's command-line parameters: rcutree.rcu_divisor="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.rcu_divisor%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.rcu_divisor=

```
rcutree.rcu_divisor= [KNL]
                Set the shift-right count to use to compute
                the callback-invocation batch limit bl from
                the number of callbacks queued on this CPU.
                The result will be bounded below by the value of
                the rcutree.blimit kernel parameter.  Every bl
                callbacks, the softirq handler will exit in
                order to allow the CPU to do other work.

                Please note that this callback-invocation batch
                limit applies only to non-offloaded callback
                invocation.  Offloaded callbacks are instead
                invoked in the context of an rcuoc kthread, which
                scheduler will preempt as it does any other task.
```
