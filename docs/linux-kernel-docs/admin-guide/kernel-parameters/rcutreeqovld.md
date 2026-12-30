---
title: "The kernel's command-line parameters: rcutree.qovld="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.qovld%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.qovld=

```
rcutree.qovld= [KNL]
                Set threshold of queued RCU callbacks beyond which
                RCU's force-quiescent-state scan will aggressively
                enlist help from cond_resched() and sched IPIs to
                help CPUs more quickly reach quiescent states.
                Set to less than zero to make this be set based
                on rcutree.qhimark at boot time and to zero to
                disable more aggressive help enlistment.
```
