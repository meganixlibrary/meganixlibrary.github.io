---
title: "The kernel's command-line parameters: rcutree.rcu_normal_wake_from_gp="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.rcu_normal_wake_from_gp%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.rcu_normal_wake_from_gp=

```
rcutree.rcu_normal_wake_from_gp= [KNL]
                Reduces a latency of synchronize_rcu() call. This approach
                maintains its own track of synchronize_rcu() callers, so it
                does not interact with regular callbacks because it does not
                use a call_rcu[_hurry]() path. Please note, this is for a
                normal grace period.

                How to enable it:

                echo 1 > /sys/module/rcutree/parameters/rcu_normal_wake_from_gp
                or pass a boot parameter "rcutree.rcu_normal_wake_from_gp=1"

                Default is 1 if num_possible_cpus() <= 16 and it is not explicitly
                disabled by the boot parameter passing 0.
```
