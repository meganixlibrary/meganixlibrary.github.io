---
title: "The kernel's command-line parameters: rcutree.rcu_unlock_delay="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.rcu_unlock_delay%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.rcu_unlock_delay=

```
rcutree.rcu_unlock_delay= [KNL]
                In CONFIG_RCU_STRICT_GRACE_PERIOD=y kernels,
                this specifies an rcu_read_unlock()-time delay
                in microseconds.  This defaults to zero.
                Larger delays increase the probability of
                catching RCU pointer leaks, that is, buggy use
                of RCU-protected pointers after the relevant
                rcu_read_unlock() has completed.
```
