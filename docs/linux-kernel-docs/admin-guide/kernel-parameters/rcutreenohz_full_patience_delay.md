---
title: "The kernel's command-line parameters: rcutree.nohz_full_patience_delay="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rcutree.nohz_full_patience_delay%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rcutree.nohz_full_patience_delay=

```
rcutree.nohz_full_patience_delay= [KNL]
                On callback-offloaded (rcu_nocbs) CPUs, avoid
                disturbing RCU unless the grace period has
                reached the specified age in milliseconds.
                Defaults to zero.  Large values will be capped
                at five seconds.  All values will be rounded down
                to the nearest value representable by jiffies.
```
