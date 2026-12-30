---
title: "The kernel's command-line parameters: srcutree.convert_to_big"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=srcutree.convert_to_big,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: srcutree.convert_to_big

```
srcutree.convert_to_big [KNL]
                Specifies under what conditions an SRCU tree
                srcu_struct structure will be converted to big
                form, that is, with an rcu_node tree:

                           0:  Never.
                           1:  At init_srcu_struct() time.
                           2:  When rcutorture decides to.
                           3:  Decide at boot time (default).
                        0x1X:  Above plus if high contention.

                Either way, the srcu_node tree will be sized based
                on the actual runtime number of CPUs (nr_cpu_ids)
                instead of the compile-time CONFIG_NR_CPUS.
```
