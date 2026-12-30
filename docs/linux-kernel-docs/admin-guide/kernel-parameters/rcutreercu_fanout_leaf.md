---
title: "The kernel's command-line parameters: rcutree.rcu_fanout_leaf="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.rcu_fanout_leaf%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.rcu_fanout_leaf=

```
rcutree.rcu_fanout_leaf= [KNL]
                Change the number of CPUs assigned to each
                leaf rcu_node structure.  Useful for very
                large systems, which will choose the value 64,
                and for NUMA systems with large remote-access
                latencies, which will choose a value aligned
                with the appropriate hardware boundaries.
```
