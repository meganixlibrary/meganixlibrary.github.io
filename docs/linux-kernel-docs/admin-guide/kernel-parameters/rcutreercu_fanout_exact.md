---
title: "The kernel's command-line parameters: rcutree.rcu_fanout_exact="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.rcu_fanout_exact%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.rcu_fanout_exact=

```
rcutree.rcu_fanout_exact= [KNL]
                Disable autobalancing of the rcu_node combining
                tree.  This is used by rcutorture, and might
                possibly be useful for architectures having high
                cache-to-cache transfer latencies.
```
