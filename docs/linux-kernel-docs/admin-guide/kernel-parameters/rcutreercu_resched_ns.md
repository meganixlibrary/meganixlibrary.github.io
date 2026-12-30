---
title: "The kernel's command-line parameters: rcutree.rcu_resched_ns="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.rcu_resched_ns%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.rcu_resched_ns=

```
rcutree.rcu_resched_ns= [KNL]
                Limit the time spend invoking a batch of RCU
                callbacks to the specified number of nanoseconds.
                By default, this limit is checked only once
                every 32 callbacks in order to limit the pain
                inflicted by local_clock() overhead.
```
